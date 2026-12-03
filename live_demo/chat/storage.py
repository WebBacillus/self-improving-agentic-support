"""SQLite is the authority for whole-turn acceptance, not graph checkpoints."""

import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4


ORIGINS = ("ui", "evaluation")


def opening_text(language):
    return (
        "Hello! I'm Mamuang, the TrueX AI assistant. "
        "Please describe the issue and your device model."
        if language == "en"
        else "สวัสดีค่ะ มะม่วงเป็นผู้ช่วย AI ของ TrueX "
        "กรุณาแจ้งอาการและรุ่นอุปกรณ์ที่ต้องการให้ช่วยตรวจสอบค่ะ"
    )


def initial_state(conversation_id, language):
    return {
        "conversation_id": conversation_id,
        "selected_language": language,
        "history": [
            {
                "role": "assistant",
                "input_ref": None,
                "kind": "opening",
                "text": opening_text(language),
            }
        ],
        "phase": "identifying",
        "identification_step": "issue",
        "device_category": None,
        "selected_characteristics": [],
        "candidate_model_ids": [],
        "confirmed_model_id": None,
        "confirmation_input_ref": None,
        "pending_widget": None,
        "reported_symptoms": [],
        "working_issue": None,
        "observations": [],
        "check_history": [],
        "current_stage": None,
        "pending_question": None,
        "pending_observation_keys": [],
        "assistance_status": "active",
        "issue_outcome": "unknown",
        "outcome_input_ref": None,
        "support_summary": None,
        "support_requested_input_ref": None,
    }


class ConversationStore:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.executescript("""
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY, state TEXT NOT NULL, version INTEGER NOT NULL,
                    updated TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
                );
                CREATE TABLE IF NOT EXISTS turns (
                    conversation_id TEXT NOT NULL, request_id TEXT NOT NULL,
                    input TEXT NOT NULL, predecessor INTEGER NOT NULL,
                    status TEXT NOT NULL, error TEXT, result TEXT,
                    PRIMARY KEY(conversation_id, request_id)
                );
                CREATE TABLE IF NOT EXISTS conversation_origin (
                    id TEXT PRIMARY KEY, origin TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS attempts (
                    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id TEXT NOT NULL, request_id TEXT NOT NULL,
                    record TEXT NOT NULL
                );
            """)

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    def create(self, language="th", origin="ui"):
        if language not in ("th", "en"):
            raise ValueError("Language must be th or en")
        # "evaluation" chats are driven by the assisted driver; the UI shows them read-only.
        if origin not in ORIGINS:
            raise ValueError("Origin must be ui or evaluation")
        cid = str(uuid4())
        with self.connect() as db:
            db.execute(
                "INSERT INTO conversations(id,state,version) VALUES(?,?,0)",
                (cid, json.dumps(initial_state(cid, language))),
            )
            db.execute(
                "INSERT INTO conversation_origin(id,origin) VALUES(?,?)", (cid, origin)
            )
        return self.get(cid)

    def get(self, cid):
        with self.connect() as db:
            db.execute("BEGIN")  # One consistent state/turn/attempt snapshot.
            row = db.execute(
                "SELECT * FROM conversations WHERE id=?", (cid,)
            ).fetchone()
            if row is None:
                raise KeyError("Unknown conversation")
            rows = db.execute(
                "SELECT * FROM turns WHERE conversation_id=? ORDER BY rowid", (cid,)
            ).fetchall()
            attempts = db.execute(
                "SELECT request_id,record FROM attempts WHERE conversation_id=? ORDER BY sequence",
                (cid,),
            ).fetchall()
            origin = db.execute(
                "SELECT origin FROM conversation_origin WHERE id=?", (cid,)
            ).fetchone()
        pending = next((dict(r) for r in rows if r["status"] != "completed"), None)
        if pending:
            pending["input"] = json.loads(pending["input"])
        return {
            "conversation_id": cid,
            # Chats created before origins were recorded count as UI chats.
            "origin": origin["origin"] if origin else "ui",
            "state": json.loads(row["state"]),
            "version": row["version"],
            "updated": row["updated"],
            "pending": pending,
            "turns": [
                json.loads(r["result"]) for r in rows if r["status"] == "completed"
            ],
            "attempts": [
                dict(request_id=a["request_id"], **json.loads(a["record"]))
                for a in attempts
            ],
        }

    def list(self):
        with self.connect() as db:
            ids = db.execute(
                "SELECT id FROM conversations ORDER BY updated DESC, rowid DESC"
            ).fetchall()
        return [self.get(r["id"]) for r in ids]

    def update_opik_status(self, cid, rid, trace_id, update):
        """Update diagnostics only, preserving accepted state and turn identity."""
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT result FROM turns WHERE conversation_id=? AND request_id=? AND status='completed'",
                (cid, rid),
            ).fetchone()
            if not row:
                return
            result = json.loads(row["result"])
            tracing = result.get("opik", {})
            if tracing.get("trace_id") != trace_id or tracing.get("status") != "queued":
                return
            tracing.update(update)
            db.execute(
                "UPDATE turns SET result=? WHERE conversation_id=? AND request_id=?",
                (json.dumps(result), cid, rid),
            )

    def recover(self):
        """Call once at server startup, never when opening another browser view."""
        with self.connect() as db:
            db.execute(
                "UPDATE turns SET status='interrupted',error='Interrupted; retry explicitly' WHERE status='processing'"
            )

    def begin(self, cid, incoming, *, retry=False):
        rid = incoming.get("request_id")
        if not isinstance(rid, str) or not 1 <= len(rid) <= 100:
            raise ValueError("A stable request_id is required")
        encoded = json.dumps(incoming, sort_keys=True)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            conversation = db.execute(
                "SELECT version FROM conversations WHERE id=?", (cid,)
            ).fetchone()
            if conversation is None:
                raise KeyError("Unknown conversation")
            row = db.execute(
                "SELECT * FROM turns WHERE conversation_id=? AND request_id=?",
                (cid, rid),
            ).fetchone()
            if row:
                if row["input"] != encoded:
                    raise ValueError(
                        "Request identity already belongs to different input"
                    )
                if row["status"] == "completed":
                    return json.loads(row["result"])
                if not retry or row["status"] == "processing":
                    raise ValueError(
                        "This turn requires explicit Retry or is already processing"
                    )
                if row["predecessor"] != conversation["version"]:
                    raise ValueError("Accepted predecessor changed")
                db.execute(
                    "UPDATE turns SET status='processing',error=NULL WHERE conversation_id=? AND request_id=?",
                    (cid, rid),
                )
                return None
            if retry:
                raise ValueError("Unknown request to retry")
            active = db.execute(
                "SELECT 1 FROM turns WHERE conversation_id=? AND status!='completed'",
                (cid,),
            ).fetchone()
            if active:
                raise ValueError("Finish or retry the pending turn first")
            db.execute(
                "INSERT INTO turns VALUES(?,?,?,?,'processing',NULL,NULL)",
                (cid, rid, encoded, conversation["version"]),
            )
        return None

    def record_attempt(self, cid, rid, record):
        with self.connect() as db:
            db.execute(
                "INSERT INTO attempts(conversation_id,request_id,record) VALUES(?,?,?)",
                (cid, rid, json.dumps(record)),
            )

    def fail(self, cid, rid, error):
        with self.connect() as db:
            db.execute(
                "UPDATE turns SET status='error',error=? WHERE conversation_id=? AND request_id=? AND status='processing'",
                (error, cid, rid),
            )

    def accept(self, cid, rid, state, result):
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            turn = db.execute(
                "SELECT * FROM turns WHERE conversation_id=? AND request_id=?",
                (cid, rid),
            ).fetchone()
            if turn is None or turn["status"] != "processing":
                raise ValueError("No processing turn to accept")
            changed = db.execute(
                "UPDATE conversations SET state=?,version=version+1,updated=strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id=? AND version=?",
                (json.dumps(state), cid, turn["predecessor"]),
            ).rowcount
            if changed != 1:
                raise ValueError("Accepted predecessor changed")
            db.execute(
                "UPDATE turns SET status='completed',result=?,error=NULL WHERE conversation_id=? AND request_id=?",
                (json.dumps(result), cid, rid),
            )
