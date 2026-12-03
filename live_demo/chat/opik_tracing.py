"""Best-effort, redacted Opik tracing for the LangGraph runtime."""

import os
import re
from datetime import UTC

_SENSITIVE_KEYS = {
    "address",
    "api_key",
    "apikey",
    "authorization",
    "access_token",
    "bearer_token",
    "customer_name",
    "email",
    "first_name",
    "full_name",
    "last_name",
    "password",
    "phone",
    "phone_number",
    "person_name",
    "secret",
    "token",
    "username",
}
_EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
_THAI_PHONE = re.compile(r"(?<!\w)(?:\+?66[\s().-]*|0)(?:\d[\s().-]*){8,9}(?!\w)")
_THAI_NATIONAL_ID = re.compile(r"(?<!\d)\d-?\d{4}-?\d{5}-?\d{2}-?\d(?!\d)")
_BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+")
_TOKEN = re.compile(
    r"\b(?:sk-[A-Za-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9_]{8,}|github_pat_[A-Za-z0-9_]{8,})\b"
)
_SECRET_ASSIGNMENT = re.compile(
    r"""(?i)(["']?(?:api[_-]?key|access[_-]?token|auth(?:orization)?|password|secret|token)"""
    r"""["']?\s*[:=]\s*)(["']?)([^"'\s,;}\]]+)(["']?)"""
)


def redact_text(value: str) -> str:
    """Mask common contact details and credential patterns in arbitrary text.

    This pattern-based pass cannot reliably identify personal names or every
    unstructured personal detail. Sensitive values under recognized dictionary
    keys are masked separately by :func:`redact_sensitive_data`.
    """
    value = _EMAIL.sub("[REDACTED_EMAIL]", value)
    value = _THAI_PHONE.sub("[REDACTED_PHONE]", value)
    value = _THAI_NATIONAL_ID.sub("[REDACTED_ID]", value)
    value = _BEARER.sub("Bearer [REDACTED]", value)
    value = _TOKEN.sub("[REDACTED_TOKEN]", value)
    return _SECRET_ASSIGNMENT.sub(r"\1\2[REDACTED]\4", value)


def redact_sensitive_data(value):
    """Return a recursively redacted copy of a JSON-like value."""
    if isinstance(value, dict):
        safe = {}
        for key, item in value.items():
            normalized_key = (
                re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", key)
                .casefold()
                .replace("-", "_")
                .replace(" ", "_")
                if isinstance(key, str)
                else None
            )
            if normalized_key in _SENSITIVE_KEYS:
                safe[key] = "[REDACTED]"
            else:
                safe[key] = redact_sensitive_data(item)
        return safe
    if isinstance(value, list):
        return [redact_sensitive_data(item) for item in value]
    if isinstance(value, tuple):
        return tuple(redact_sensitive_data(item) for item in value)
    if isinstance(value, str):
        return redact_text(value)
    return value


def opik_is_enabled(environ=None) -> bool:
    """Opik export is opt-in so an unconfigured local run sends no trace data."""
    environ = os.environ if environ is None else environ
    enabled = environ.get("MULTITURN_OPIK_ENABLED", "").strip().casefold() in {
        "1",
        "true",
        "yes",
    }
    disabled_by_sdk = environ.get("OPIK_TRACK_DISABLE", "").strip().casefold() in {
        "1",
        "true",
        "yes",
    }
    return enabled and not disabled_by_sdk


def _turn_input(incoming):
    if incoming.get("choice"):
        choice = incoming["choice"]
        return choice.get("label") or choice.get("option_id", "Widget selection")
    if incoming.get("language"):
        return f"Change response language to {incoming['language']}"
    return incoming.get("text", "")


def project_graph_payload(payload, *, root, output=False):
    """Present one turn without copying cumulative graph state into every span."""
    if (
        not isinstance(payload, dict)
        or "work" not in payload
        and "result" not in payload
    ):
        return payload
    work = payload.get("work") or {}
    result = payload.get("result") or {}
    if root:
        content = (
            result.get("response", work.get("response"))
            if output
            else _turn_input(work.get("input") or {})
        )
        if content is None:
            return None
        return {
            "messages": [
                {"role": "assistant" if output else "user", "content": content}
            ]
        }
    state = result.get("after") or work.get("state") or {}
    return {
        "input": _turn_input(work.get("input") or {}),
        "response": result.get("response", work.get("response")),
        "state": {
            key: state.get(key)
            for key in (
                "phase",
                "confirmed_model_id",
                "working_issue",
                "current_stage",
                "pending_question",
                "issue_outcome",
            )
        },
    }


def make_opik_tracer(conversation_id: str, project_name: str | None = None):
    """Create a per-turn LangGraph tracer that sanitizes every recorded run."""
    os.environ.setdefault("OPIK_ANALYTICS_ENABLE", "false")
    # Probe only explicitly enabled exports; unit inspection needs no service.
    from urllib.request import urlopen

    import opik
    from opik.integrations.langchain import OpikTracer

    endpoint = opik.config.OpikConfig().url_override
    if endpoint and opik_is_enabled():
        with urlopen(endpoint.removesuffix("/api").rstrip("/"), timeout=1):
            pass

    class RedactingOpikTracer(OpikTracer):
        def export_error_count(self):
            """Read local sender diagnostics only; never flush or wait on HTTP."""
            return self._opik_client.get_errors_report().total_dropped_messages

        @staticmethod
        def _safe_run(run):
            payload = redact_sensitive_data(run.model_dump())
            # Project graph envelopes only; actual provider/retrieval spans retain
            # their detailed requests and evidence. Never mutate runtime state.
            root = run.parent_run_id is None
            for field in ("inputs", "outputs"):
                payload[field] = project_graph_payload(
                    payload.get(field), root=root, output=field == "outputs"
                )
            return run.model_copy(update=payload)

        def _process_start_span_unsafe(self, run, allow_duplicating_root_span):
            return super()._process_start_span_unsafe(
                self._safe_run(run), allow_duplicating_root_span
            )

        def _process_end_span(self, run):
            return super()._process_end_span(self._safe_run(run))

        def _process_end_span_with_error(self, run):
            return super()._process_end_span_with_error(self._safe_run(run))

        def _persist_run(self, run):
            return super()._persist_run(self._safe_run(run))

    return RedactingOpikTracer(
        project_name=project_name
        or os.environ.get("OPIK_PROJECT_NAME")
        or "customer-support-agent",
        thread_id=conversation_id,
        metadata={
            "application": "customer-support-agent",
            "trace_schema": "2",
            "conversation_id": conversation_id,
        },
        tags=["phase-1", "support-conversation"],
    )


def trace_url(trace_id: str) -> str | None:
    """Return the SDK-supported trace redirect URL when available."""
    try:
        os.environ.setdefault("OPIK_ANALYTICS_ENABLE", "false")
        import opik
        from opik.url_helpers import get_project_url_by_trace_id

        base_url = opik.config.OpikConfig().url_override
        return get_project_url_by_trace_id(trace_id, base_url)
    except Exception:  # noqa: BLE001 - trace URLs are best-effort presentation data
        return None


def record_provider_span(attempt):
    """Export a completed provider attempt under the currently executing node.

    The local attempt recorder owns request execution and validation. Reuse its
    timing and payload so tracing never issues or counts another provider call.
    """
    if attempt.get("status") == "context_capacity_error":
        return
    try:
        from datetime import datetime, timedelta

        import opik
        from opik import opik_context

        parent = opik_context.get_current_span_data()
        if parent is None:
            return
        usage = attempt.get("usage") or {}
        usage = dict(usage)
        if "input_tokens" in usage:
            usage["prompt_tokens"] = usage["input_tokens"]
        if "output_tokens" in usage:
            usage["completion_tokens"] = usage["output_tokens"]
        if "total_tokens" not in usage and "completion_tokens" in usage:
            usage["total_tokens"] = (
                usage.get("prompt_tokens", 0) + usage["completion_tokens"]
            )
        ended = datetime.now(UTC)
        opik.Opik().span(
            trace_id=parent.trace_id,
            parent_span_id=parent.id,
            name=attempt.get("role", "provider"),
            type="llm",
            start_time=ended - timedelta(seconds=attempt.get("latency_seconds", 0)),
            end_time=ended,
            input=redact_sensitive_data(attempt.get("request")),
            output=redact_sensitive_data(
                {
                    "result": attempt.get("output", attempt.get("output_text")),
                    "status": attempt.get("status"),
                    "validation_error": attempt.get("validation_error"),
                }
            ),
            metadata=redact_sensitive_data(
                {
                    "status": attempt.get("status"),
                    "error_type": attempt.get("error_type"),
                    "regeneration": attempt.get("regeneration"),
                }
            ),
            model=attempt.get("model"),
            provider="openai",
            usage=usage or None,
        )
    except Exception as error:  # noqa: BLE001 - diagnostics cannot fail support
        import logging

        logging.getLogger(__name__).warning(
            "Provider span export failed (%s)", type(error).__name__
        )


def record_retrieval_input(payload):
    """Attach redacted search input to the active retrieval span, best effort."""
    if not opik_is_enabled():
        return
    try:
        from opik import opik_context

        span = opik_context.get_current_span_data()
        if span is not None and span.name == "retrieve_evidence":
            opik_context.update_current_span(input=redact_sensitive_data(payload))
    except Exception:  # noqa: BLE001 - diagnostics cannot fail support
        import logging

        logging.getLogger(__name__).warning("Retrieval input export failed")


def trace_retrieval(function):
    """Trace admitted evidence loading only inside an enabled graph trace."""
    from functools import wraps

    @wraps(function)
    def wrapped(*args, **kwargs):
        # Do not import or initialize the SDK for ordinary untraced runs.
        if not opik_is_enabled():
            return function(*args, **kwargs)
        try:
            import opik
            from opik import opik_context

            if opik_context.get_current_span_data() is None:
                return function(*args, **kwargs)
            manager = opik.start_as_current_span(name="retrieve_evidence", type="tool")
            span = manager.__enter__()
        except Exception:  # noqa: BLE001 - initialization is best effort
            return function(*args, **kwargs)
        try:
            result = function(*args, **kwargs)
            span.output = redact_sensitive_data(result)
            return result
        finally:
            import sys

            try:
                manager.__exit__(*sys.exc_info())
            except Exception:  # noqa: BLE001 - retain original operation outcome
                import logging

                logging.getLogger(__name__).warning(
                    "Retrieval span finalization failed"
                )

    return wrapped
