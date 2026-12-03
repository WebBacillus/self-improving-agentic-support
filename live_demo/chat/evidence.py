"""Reuse the admitted sources and Flow C without manual-overflow fallback."""

import json
import sys
import time
from pathlib import Path

from opik_tracing import record_retrieval_input, trace_retrieval

from csa_root import ROOT
sys.path.insert(0, str(ROOT / "poc/single_turn"))
from agent import faq_retrieval, select_manual


def query_for(state):
    # Bound query projections only. Newest result gets space before older facts;
    # full evidence and accepted history are never truncated by this projection.
    results = [
        report
        for check in reversed(state["check_history"])
        for report in reversed(check.get("reports", []))
    ]
    reported = [
        obs for obs in state["observations"] if obs.get("availability") != "unavailable"
    ]
    by_id = {obs.get("id"): obs for obs in reported}
    current: dict = next(
        (
            c
            for c in state["check_history"]
            if state["current_stage"] and c.get("id") == state["current_stage"]
        ),
        {},
    )
    linked = [
        by_id[oid]["value"]
        for oid in current.get("observation_refs", [])
        if oid in by_id
    ]
    latest = (
        "; ".join(linked)
        if linked
        else (results[0]["result"] if results else "Not reported")
    )
    facts = [
        {"key": row["key"][:60], "value": str(row["value"])[:140]}
        for row in reversed(reported[-2:])
    ]
    return "\n".join(
        [
            "Device category: " + (state["device_category"] or "unknown")[:150],
            "Issue: " + str(state["working_issue"] or "")[:400],
            "Latest reported check result: " + latest[:400],
            "Latest customer observations: "
            + json.dumps(facts, ensure_ascii=False)[:450],
            "Symptoms: " + "; ".join(reversed(state["reported_symptoms"]))[:350],
        ]
    )[:2000]


class EvidenceAdapter:
    def __init__(self, client, record):
        self.client, self.record = client, record

    def embed(self, texts):
        started = time.monotonic()
        try:
            result = self.client.embeddings.create(
                model=faq_retrieval.MODEL,
                input=texts,
                dimensions=faq_retrieval.DIMENSIONS,
            )
            self.record(
                {
                    "role": "retrieval_embedding",
                    "model": faq_retrieval.MODEL,
                    "status": "completed",
                    "latency_seconds": time.monotonic() - started,
                    "request": {"input": texts, "dimensions": faq_retrieval.DIMENSIONS},
                    "usage": result.usage.model_dump() if result.usage else None,
                    "estimated_cost": None,
                    "currency": None,
                    "pricing_version": None,
                }
            )
            return [row.embedding for row in result.data]
        except Exception as error:
            self.record(
                {
                    "role": "retrieval_embedding",
                    "model": faq_retrieval.MODEL,
                    "status": "provider_error",
                    "latency_seconds": time.monotonic() - started,
                    "error_type": type(error).__name__,
                    "usage": None,
                    "estimated_cost": None,
                }
            )
            raise

    @trace_retrieval
    def prepare(self, state, refresh, trace):
        manual = select_manual(
            state["confirmed_model_id"],
            confirmed=bool(state["confirmed_model_id"]),
            available_tokens=10**9,
            count_tokens=lambda _: 0,
        )
        payload = json.loads(manual["context"]) if manual["context"] else None
        sources = {}
        if payload:
            for item in payload["evidence"]:
                sources["M"] = {
                    "kind": "manual",
                    "text": item["text"],
                    "reference": item["reference"],
                }
        query = query_for(state)
        skip_reason = (
            "Current-check clarification; revalidate and reuse supporting evidence"
        )
        faq_search = (
            {"status": "fresh", "query": query, "top_k": faq_retrieval.TOP_K}
            if refresh
            else {"status": "skipped", "query": None, "reason": skip_reason}
        )
        record_retrieval_input(
            {"confirmed_model": state["confirmed_model_id"], "faq_search": faq_search}
        )
        # Refresh source/admission hashes even for reuse. No stale cached knowledge.
        chunks, catalog, _current = faq_retrieval.preview.read_bundle()
        if refresh:
            found = faq_retrieval.search(query, expanded=True, embedder=self.embed)
            articles = found["articles"]
            trace["retrieval"] = {"status": "fresh", "query": query, "result": found}
        else:
            articles = []
            trace["retrieval"] = {
                "status": "skipped",
                "reason": skip_reason,
                "query": None,
            }
        required_ids = set()
        check = next(
            (c for c in state["check_history"] if c["id"] == state["current_stage"]),
            None,
        )
        if check:
            required_ids = {i for i in check["source_ids"] if not i.startswith("M")}
        by_id = {row["article_id"]: row for row in articles}
        if required_ids and check is not None:
            lookup = {row["article_id"]: row for row in chunks}
            references = check.get("source_references", {})
            for source_id in sorted(required_ids):
                reference = references.get(source_id)
                if not reference or source_id not in lookup:
                    raise ValueError("Current-check FAQ provenance is unavailable")
                via = reference.get("via", [])
                if any(
                    link not in catalog["links"] or link.get("decision") != "keep"
                    for link in via
                ):
                    raise ValueError("Current-check FAQ link conditions changed")
                reused = {
                    "article_id": source_id,
                    "kind": reference.get("retrieval_kind", "current_check"),
                    "chunk": lookup[source_id],
                    "via": via,
                }
                if source_id in by_id:
                    # A fresh hit cannot erase conditional provenance already used
                    # for the current action. Carry both sets of conditions.
                    reused["via"] = via + [
                        v for v in by_id[source_id].get("via", []) if v not in via
                    ]
                by_id[source_id] = reused
                for link in via:
                    parent = link["source_article_id"]
                    if parent not in lookup:
                        raise ValueError("Current-check parent FAQ unavailable")
                    by_id.setdefault(
                        parent,
                        {
                            "article_id": parent,
                            "kind": "current_check_parent",
                            "chunk": lookup[parent],
                            "via": [],
                        },
                    )
        for row in by_id.values():
            chunk = row["chunk"]
            sources[row["article_id"]] = {
                "kind": "faq",
                "text": chunk["text"],
                "reference": {
                    "article_id": row["article_id"],
                    "metadata": chunk.get("metadata", {}),
                    "via": row.get("via", []),
                    "retrieval_kind": row.get("kind"),
                },
                "applicability": "Candidate only; response planner must check general/category/model/protocol/app/platform and link conditions",
            }
        return {
            "sources": sources,
            "manual_metadata": {k: v for k, v in payload.items() if k != "evidence"}
            if payload
            else None,
            "manual_reason": manual["reason"],
            "limitations": manual["limitations"],
            "confirmed_model": state["confirmed_model_id"],
            "source_policy": "Flow C; manual precedence; FAQ inclusion is not applicability approval",
        }
