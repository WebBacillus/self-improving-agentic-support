"""Loopback-only chat runtime forked from Customer Support Agent poc/multi_turn.

Live-demo change: when the customer requests a human agent, the recorded support
summary and transcript are posted to the back-office app (BACK_OFFICE_URL).
"""

import argparse
import json
import os
import re
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from catalog import ROOT, catalog
from evidence import faq_retrieval
from openai import OpenAI
from opik_tracing import make_opik_tracer, opik_is_enabled

# Reuse the existing loopback Host/Origin validation and response headers.
from preview import Handler as LocalHandler
from runtime import Runtime

HERE = Path(__file__).resolve().parent
CHAT_LINK = re.compile(r"/c/[0-9a-f-]{36}")
BACK_OFFICE_URL = os.environ.get("BACK_OFFICE_URL", "http://127.0.0.1:8602")


def forward_support_case(conversation, request_id):
    """Send a newly requested human-support case to the back office without blocking the chat."""
    state = conversation["state"]
    if not state.get("support_summary") or state.get("support_requested_input_ref") != request_id:
        return
    case = {
        "conversation_id": conversation["conversation_id"],
        "request_id": request_id,
        "language": state.get("selected_language"),
        "summary": state["support_summary"],
        "transcript": [
            {"role": h["role"], "text": h.get("text") or h.get("display_label") or ""}
            for h in state.get("history", [])
            if h.get("role") in {"customer", "assistant"}
        ],
    }

    def post():
        try:
            request = urllib.request.Request(
                BACK_OFFICE_URL + "/api/cases",
                data=json.dumps(case, ensure_ascii=False).encode(),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(request, timeout=5).read()
            print(f"Support case forwarded to back office: {request_id}", flush=True)
        except Exception as error:  # noqa: BLE001 - the chat must not fail on the demo hand-off
            print(f"Back office unavailable: {type(error).__name__}", flush=True)

    threading.Thread(target=post, daemon=True).start()


class Handler(LocalHandler):
    runtime: Runtime

    def do_GET(self):
        if not self.local_request():
            return self.send(403, {"error": "Local requests only"})
        route = urlsplit(self.path).path
        try:
            # /c/<conversation_id> is a shareable link to one chat; the page
            # reads the ID from the address and loads it client-side.
            if route == "/" or CHAT_LINK.fullmatch(route):
                return self.send(
                    200, (HERE / "server.html").read_bytes(), "text/html; charset=utf-8"
                )
            if route == "/app.js":
                return self.send(
                    200,
                    (HERE / "app.js").read_bytes(),
                    "application/javascript; charset=utf-8",
                )
            if route == "/api/catalog":
                return self.send(200, catalog())
            if route == "/api/conversations":
                rows = self.runtime.store.list()
                return self.send(
                    200,
                    [
                        {
                            "conversation_id": c["conversation_id"],
                            "updated": c["updated"],
                            "model": c["state"]["confirmed_model_id"],
                            "title": next(
                                (
                                    h["text"][:70]
                                    for h in c["state"]["history"]
                                    if h["role"] == "customer" and h["text"]
                                ),
                                "New conversation",
                            ),
                            "pending": bool(c["pending"]),
                            "origin": c["origin"],
                        }
                        for c in rows
                    ],
                )
            if route.startswith("/api/conversations/"):
                return self.send(
                    200, self.runtime.conversation(route.rsplit("/", 1)[1])
                )
            if route.startswith("/images/"):
                name = route.rsplit("/", 1)[1]
                if name not in {r["image"] for r in catalog()}:
                    raise KeyError("Unknown image")
                return self.send(
                    200,
                    (ROOT / "demo/chat-choice-prototype/images" / name).read_bytes(),
                    "image/webp",
                )
            return self.send(404, {"error": "Not found"})
        except KeyError:
            return self.send(404, {"error": "Unknown conversation or asset"})

    def do_POST(self):
        if not self.local_request():
            return self.send(403, {"error": "Local requests only"})
        route = urlsplit(self.path).path
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 16384:
                raise ValueError("Invalid request size")
            body = json.loads(self.rfile.read(length))
            if not isinstance(body, dict):
                raise TypeError("Expected an object")
            if route == "/api/conversations":
                return self.send(
                    201,
                    self.runtime.store.create(
                        body.get("language", "th"), body.get("origin", "ui")
                    ),
                )
            if route == "/api/turn":
                result = self.runtime.submit(body["conversation_id"], body["input"])
                try:
                    forward_support_case(
                        self.runtime.store.get(body["conversation_id"]),
                        body["input"].get("request_id"),
                    )
                except Exception as error:  # noqa: BLE001 - hand-off is best effort
                    print(f"Support hand-off skipped: {type(error).__name__}", flush=True)
                return self.send(200, result)
            if route == "/api/retry":
                pending = self.runtime.store.get(body["conversation_id"])["pending"]
                if not pending:
                    raise ValueError("No pending turn")
                return self.send(
                    200,
                    self.runtime.submit(
                        body["conversation_id"], pending["input"], retry=True
                    ),
                )
            return self.send(404, {"error": "Not found"})
        except KeyError:
            return self.send(404, {"error": "Unknown conversation or missing input"})
        except (ValueError, TypeError) as error:
            return self.send(400, {"error": str(error)})
        except RuntimeError as error:
            return self.send(409, {"error": str(error)})
        except Exception:  # noqa: BLE001 - HTTP boundary must return a sanitized response
            return self.send(
                502, {"error": "Local runtime unavailable; inspect local setup"}
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8601)
    parser.add_argument(
        "--database", type=Path, default=HERE.parent / ".local/chat.sqlite3"
    )
    parser.add_argument(
        "--context-limit",
        type=int,
        default=None,
        help="Optional input-token cap with history trimming; off by default",
    )
    args = parser.parse_args()
    faq_retrieval.load_environment()
    Handler.runtime = Runtime(
        args.database,
        OpenAI(timeout=60, max_retries=0),
        context_limit=args.context_limit,
        tracer_factory=make_opik_tracer if opik_is_enabled() else None,
    )
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Multi-turn runtime: http://127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
