"""LangGraph orchestration with explicit SQLite acceptance after graph completion."""

import logging
import threading
import time
from typing import Any, TypedDict

from evidence import EvidenceAdapter
from opik_tracing import record_provider_span, redact_sensitive_data, trace_url
from providers import ContextCapacityError, OpenAIModel, pricing_from_environment
from storage import ConversationStore
from turns import TurnProcessor, validate_input

LOGGER = logging.getLogger(__name__)


class GraphState(TypedDict):
    work: dict[str, Any]
    result: dict[str, Any]


class Runtime:
    def __init__(
        self,
        path,
        client,
        *,
        context_limit=None,
        model="gpt-6-luna",
        tracer_factory=None,
    ):
        # No substitute executor: an absent LangGraph is an explicit setup error.
        from langgraph.graph import END, START, StateGraph

        self.store = ConversationStore(path)
        self.store.recover()
        self.client, self.context_limit, self.model = client, context_limit, model
        self.tracer_factory = tracer_factory
        self._active_trace_context = None
        self.prices = pricing_from_environment()
        self.lock = threading.Lock()
        self._export_watches = {}
        self._export_watch_lock = threading.Lock()
        builder = StateGraph(GraphState)
        builder.add_node("interpret_and_validate", self.interpret)
        builder.add_node("evidence_and_plan", self.plan)
        builder.add_node("validate_completion", self.finish)
        builder.add_edge(START, "interpret_and_validate")
        builder.add_edge("interpret_and_validate", "evidence_and_plan")
        builder.add_edge("evidence_and_plan", "validate_completion")
        builder.add_edge("validate_completion", END)
        # Deliberately no intermediate checkpointer: retry starts at the accepted
        # SQLite predecessor. A graph checkpoint is not a completed customer turn.
        self.graph = builder.compile()

    def interpret(self, state):
        return {"work": self.processor.interpret(state["work"])}

    def plan(self, state):
        return {"work": self.processor.plan(state["work"])}

    def finish(self, state):
        result = self.processor.finish(state["work"])
        self._record_opik_metadata(result)
        return {"result": result}

    def _record_opik_metadata(self, result):
        context = self._active_trace_context
        if not context or not context["tracer"]:
            return
        attempts = context["attempts"]
        usage = {}
        for output_key, source_key in (
            ("input_tokens", "input_tokens"),
            ("output_tokens", "output_tokens"),
        ):
            values = []
            for attempt in attempts:
                value = attempt.get(source_key)
                if not isinstance(value, int):
                    value = (attempt.get("usage") or {}).get(source_key)
                if isinstance(value, int):
                    values.append(value)
            if values:
                usage[output_key] = sum(values)
        metadata = {
            "conversation_id": context["conversation_id"],
            "request_id": context["request_id"],
            "response_language": result["after"]["selected_language"],
            "turn_latency_seconds": time.monotonic() - context["started"],
            "token_usage": usage or None,
            "state_changes": {
                key: {"before": result["before"].get(key), "after": value}
                for key, value in result["after"].items()
                if key
                in {
                    "phase",
                    "confirmed_model_id",
                    "device_category",
                    "observations",
                    "check_history",
                    "current_stage",
                    "pending_widget",
                    "working_issue",
                    "issue_outcome",
                }
                and result["before"].get(key) != value
            },
        }
        try:
            update_trace = getattr(context["tracer"], "update_current_trace", None)
            if update_trace:
                update_trace(metadata=redact_sensitive_data(metadata))
            else:
                from opik import opik_context

                opik_context.update_current_trace(
                    metadata=redact_sensitive_data(metadata)
                )
        except Exception as error:  # noqa: BLE001 - tracing must not fail support
            # Trace metadata is diagnostic. Its failure must not fail the turn.
            context["metadata_error_type"] = type(error).__name__
            LOGGER.warning(
                "Opik trace metadata update failed (%s)", type(error).__name__
            )

    @staticmethod
    def _trace_result(tracer):
        try:
            traces = tracer.created_traces()
            if not traces:
                return {"status": "unavailable", "error_type": "TraceNotCreated"}
            trace_id = str(traces[-1].id)
            return {
                "status": "queued",
                "trace_id": trace_id,
                "trace_url": trace_url(trace_id),
            }
        except Exception as error:  # noqa: BLE001 - report trace errors non-blockingly
            return {"status": "unavailable", "error_type": type(error).__name__}

    def conversation(self, cid):
        """Refresh asynchronous sender errors without network I/O or flushing."""
        with self._export_watch_lock:
            for (chat, rid), (tracer, baseline, trace_id) in list(
                self._export_watches.items()
            ):
                if chat != cid:
                    continue
                try:
                    if tracer.export_error_count() <= baseline:
                        continue
                    self.store.update_opik_status(
                        chat,
                        rid,
                        trace_id,
                        {
                            "status": "export_error",
                            "error_type": "SDKExportError",
                            "error_scope": "shared_sender",
                            "delivery_verified": False,
                        },
                    )
                    del self._export_watches[(chat, rid)]
                except Exception:  # noqa: BLE001 - diagnostic failure must not fail a read
                    LOGGER.warning("Opik export status refresh failed")
        return self.store.get(cid)

    def submit(self, cid, incoming, *, retry=False):
        # Single local process. Serialize the shared adapters; no queue in the UI.
        if not self.lock.acquire(blocking=False):
            raise ValueError("A turn is processing; try again when it finishes")
        try:
            accepted = self.store.get(cid)
            # Completed requests are deduplicated before checking an obsolete widget.
            completed = isinstance(incoming, dict) and any(
                t["request_id"] == incoming.get("request_id") for t in accepted["turns"]
            )
            if not completed:
                validate_input(accepted["state"], incoming)
            saved = self.store.begin(cid, incoming, retry=retry)
            if saved is not None:
                return saved
            rid = incoming["request_id"]
            tracer = None
            export_baseline = None
            trace_status = None
            if self.tracer_factory:
                try:
                    tracer = self.tracer_factory(cid)
                    if hasattr(tracer, "export_error_count"):
                        export_baseline = tracer.export_error_count()
                    if hasattr(tracer, "set_graph"):
                        tracer.set_graph(self.graph.get_graph(xray=True))
                except Exception as error:  # noqa: BLE001 - continue without Opik
                    trace_status = {
                        "status": "unavailable",
                        "error_type": type(error).__name__,
                    }
                    LOGGER.warning(
                        "Opik tracer initialization failed (%s)", type(error).__name__
                    )

            trace_context = {
                "tracer": tracer,
                "conversation_id": cid,
                "request_id": rid,
                "started": time.monotonic(),
                "attempts": [],
            }
            self._active_trace_context = trace_context if tracer else None

            def record(attempt):
                self.store.record_attempt(cid, rid, attempt)
                if tracer:
                    trace_context["attempts"].append(attempt)
                    record_provider_span(attempt)

            try:
                self.processor = TurnProcessor(
                    OpenAIModel(
                        self.client,
                        record,
                        model=self.model,
                        context_limit=self.context_limit,
                        prices=self.prices,
                    ),
                    EvidenceAdapter(self.client, record),
                )
                work = self.processor.start(self.store.get(cid)["state"], incoming)
                graph_config: dict[str, Any] = {
                    "configurable": {"thread_id": cid},
                    "metadata": {
                        "conversation_id": cid,
                        "request_id": rid,
                        "turn_number": len(accepted["turns"]) + 1,
                        "input_kind": "widget"
                        if incoming.get("choice")
                        else "language"
                        if incoming.get("language")
                        else "text",
                    },
                }
                if tracer:
                    graph_config["callbacks"] = [tracer]
                result = self.graph.invoke({"work": work}, config=graph_config)[
                    "result"
                ]
                if tracer:
                    result["opik"] = self._trace_result(tracer)
                    if trace_context.get("metadata_error_type"):
                        result["opik"]["metadata_error_type"] = trace_context[
                            "metadata_error_type"
                        ]
                    if result["opik"]["status"] not in {"recorded", "queued"}:
                        LOGGER.warning(
                            "Opik trace unavailable for conversation %s (%s)",
                            cid,
                            result["opik"].get("error_type", "unknown"),
                        )
                elif trace_status:
                    result["opik"] = trace_status
                self.store.accept(cid, rid, result["after"], result)
                if (
                    export_baseline is not None
                    and result.get("opik", {}).get("status") == "queued"
                ):
                    with self._export_watch_lock:
                        self._export_watches[(cid, rid)] = (
                            tracer,
                            export_baseline,
                            result["opik"]["trace_id"],
                        )
                        # Bound retained SDK references in this local prototype.
                        while len(self._export_watches) > 256:
                            del self._export_watches[next(iter(self._export_watches))]
                return result
            except Exception as error:  # noqa: BLE001 - persist any failed turn before reporting
                # If the transaction committed before a response failure, read the
                # durable result before marking anything failed or permitting a rerun.
                conversation = self.store.get(cid)
                complete = next(
                    (t for t in conversation["turns"] if t["request_id"] == rid), None
                )
                if complete:
                    return complete
                message = (
                    str(error)
                    if isinstance(error, (ValueError, ContextCapacityError))
                    else "Provider or source service unavailable; check local configuration and Retry"
                )
                self.store.fail(cid, rid, message)
                raise RuntimeError(message) from None
        finally:
            self._active_trace_context = None
            self.lock.release()
