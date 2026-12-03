"""Validated turn transitions, shared by the graph and focused contract fixtures."""

import copy
import re
from uuid import uuid4

from catalog import catalog, exact_model
from contracts import INTERPRET_PROMPT, PLAN_PROMPT, Interpretation, Plan
from storage import opening_text

MESSAGES = {
    "invite": (
        "How can I help? Please describe your question or device issue.",
        "ต้องการให้ช่วยเรื่องอะไรคะ? กรุณาแจ้งคำถามหรืออาการของอุปกรณ์ค่ะ",
    ),
    "greeting": ("Hello!", "สวัสดีค่ะ"),
    "thanks": ("You're welcome.", "ยินดีค่ะ"),
    "resume": (
        "We can continue with the current issue.",
        "เราสามารถตรวจสอบปัญหาเดิมต่อได้ค่ะ",
    ),
    "category": (
        "Which device category needs help?",
        "อุปกรณ์ที่ต้องการความช่วยเหลือเป็นประเภทใดคะ",
    ),
    "feature": (
        "Which characteristic matches your device? You can also type its exact model.",
        "กรุณาเลือกลักษณะของอุปกรณ์ หรือพิมพ์ชื่อรุ่นที่แน่นอนค่ะ",
    ),
    "model": (
        "Select the matching model, or choose None of these.",
        "กรุณาเลือกรุ่นที่ตรงกับอุปกรณ์ หรือเลือกไม่ตรงกับรุ่นใดค่ะ",
    ),
    "working": (
        "Thank you. You confirmed that the original issue is resolved.",
        "ขอบคุณค่ะ บันทึกแล้วว่าปัญหาเดิมได้รับการแก้ไขแล้ว",
    ),
    "issue_outcome_question": (
        "Please indicate whether the original issue is resolved or still present after this check.",
        "กรุณาระบุว่าหลังตรวจสอบแล้ว ปัญหาเดิมหายแล้วหรือยังเป็นอยู่ค่ะ",
    ),
    "stop": (
        "Assistance stopped. This does not confirm that the issue is resolved.",
        "หยุดการช่วยเหลือแล้วค่ะ โดยยังไม่ถือว่าปัญหาได้รับการแก้ไข",
    ),
    "boundary": (
        "Please start a new chat for a different device, a distinct issue, or a recurrence after resolution. This chat keeps the original case.",
        "กรุณาเริ่มแชตใหม่สำหรับอุปกรณ์อื่น ปัญหาอื่น หรือปัญหาที่เกิดซ้ำหลังแก้ไขแล้วค่ะ แชตนี้จะเก็บเคสเดิม",
    ),
    "correction": (
        "Corrections to earlier facts are not supported in this prototype. Please start a new chat with the correct details.",
        "ต้นแบบนี้ยังไม่รองรับการแก้ไขข้อมูลย้อนหลังค่ะ กรุณาเริ่มแชตใหม่พร้อมข้อมูลที่ถูกต้อง",
    ),
    "uncertain": (
        "Is this additional information about the original issue, or a different issue?",
        "ข้อมูลนี้เกี่ยวกับปัญหาเดิม หรือเป็นปัญหาอื่นคะ",
    ),
    "issue": ("What issue are you experiencing with this device?", "อุปกรณ์นี้มีปัญหาอะไรคะ"),
    "support_requested": (
        "Of course. Your request for help from our support team has been noted.",
        "รับเรื่องขอความช่วยเหลือจากเจ้าหน้าที่แล้วค่ะ",
    ),
    "summary": (
        "Please contact our support team for further help with this issue.",
        "กรุณาติดต่อเจ้าหน้าที่เพื่อช่วยดูแลปัญหานี้ต่อค่ะ",
    ),
}


def localized(state, key):
    return MESSAGES[key][0 if state["selected_language"] == "en" else 1]


def widget(state, purpose, rows):
    options = []
    if purpose == "category":
        options = sorted({r["category"] for r in rows})
    elif purpose == "feature":
        options = sorted(
            {
                f
                for r in rows
                if r["category"] == state["device_category"]
                for f in r["features"]
            }
        )
        if not options:
            purpose = "model"
    if purpose == "model":
        candidates = [
            r
            for r in rows
            if r["category"] == state["device_category"]
            and all(f in r["features"] for f in state["selected_characteristics"])
        ]
        state["candidate_model_ids"] = [r["id"] for r in candidates]
        options = state["candidate_model_ids"][:]
    options += ["unknown"]
    if purpose != "category":
        options += ["back", "menu"]
    state["identification_step"] = purpose
    state["pending_widget"] = {
        "widget_id": str(uuid4()),
        "purpose": purpose,
        "allowed_option_ids": options,
    }
    return localized(state, purpose)


def check_for(state):
    return next(
        (c for c in state["check_history"] if c["id"] == state["current_stage"]), None
    )


def unavailable_keys(state):
    latest = {obs["key"]: obs for obs in state["observations"]}
    return {
        key for key, obs in latest.items() if obs.get("availability") == "unavailable"
    }


def summary(state):
    # Only accepted customer observations/results; no generated diagnosis.
    return {
        "model": state["confirmed_model_id"],
        "category": state["device_category"],
        "symptoms": state["reported_symptoms"],
        "issue": state["working_issue"],
        "observations": state["observations"],
        "checks": state["check_history"],
        "issue_outcome": state["issue_outcome"],
        "external_handoff": False,
    }


def changes(before, after, working, responsibilities):
    """Leaf changes retain mixed ownership within check records and observations."""
    result = []

    def walk(old, new, path):
        if old == new:
            return
        if isinstance(new, dict) and (old is None or isinstance(old, dict)):
            old = old or {}
            for key in sorted(set(old) | set(new)):
                walk(old.get(key), new.get(key), path + [key])
            return
        if isinstance(new, list) and (old is None or isinstance(old, list)):
            old = old or []
            for i in range(max(len(old), len(new))):
                walk(
                    old[i] if i < len(old) else None,
                    new[i] if i < len(new) else None,
                    path + [str(i)],
                )
            return
        name = ".".join(path)

        def at(value, parts):
            try:
                for part in parts:
                    value = value[int(part)] if isinstance(value, list) else value[part]
                return value
            except (KeyError, IndexError, TypeError, ValueError):
                return None

        role = "code"
        root = path[0] if path else ""
        protected = {
            "id",
            "input_ref",
            "suggested_input_ref",
            "confirmation_input_ref",
            "answer_input_ref",
            "originating_turn",
            "widget_id",
        }
        if root in responsibilities and path[-1] not in protected:
            role = responsibilities[root]
        if root == "check_history":
            if (
                path[-1] in {"instruction", "expected_observation", "key"}
                and at(working, path) != new
            ):
                role = "response_planning"
            elif (
                path[-1] in {"progress", "result", "quote"}
                and at(before, path) != at(working, path)
                or any(
                    p in {"observation_refs", "answer_status", "missing_information"}
                    for p in path
                )
                and at(before, path) != at(working, path)
            ):
                role = "interpretation"
            else:
                role = "code"
        if path[-1] in protected or root in {
            "history",
            "phase",
            "confirmed_model_id",
            "pending_widget",
            "assistance_status",
        }:
            role = "code"
        result.append(
            {
                "field": name,
                "before": old,
                "after": new,
                "proposal_source": role,
                "accepted_by": "code",
            }
        )

    walk(before, after, [])
    return result


def validate_input(state, incoming):
    if not isinstance(incoming, dict):
        raise ValueError("Invalid turn")  # noqa: TRY004 - preserve the turn-validation API
    text = incoming.get("text", "")
    if not isinstance(text, str) or len(text) > 2000:
        raise ValueError("Text must be at most 2,000 characters")
    action = incoming.get("action")
    if action is not None and action != "request_support":
        raise ValueError("Invalid conversation action")
    if action and (text.strip() or incoming.get("choice") or incoming.get("language")):
        raise ValueError("Conversation actions cannot be combined with other input")
    if (
        not text.strip()
        and not incoming.get("choice")
        and not incoming.get("language")
        and not action
    ):
        raise ValueError("Enter a message or choose a current option")
    if incoming.get("language") is not None and incoming["language"] not in (
        "th",
        "en",
    ):
        raise ValueError("Invalid language")
    if incoming.get("choice"):
        choice, pending = incoming["choice"], state["pending_widget"]
        if (
            not isinstance(choice, dict)
            or not pending
            or choice.get("widget_id") != pending["widget_id"]
            or choice.get("option_id") not in pending["allowed_option_ids"]
            or choice.get("option_id") in {"done", "support", "stop"}
        ):
            raise ValueError("Superseded or invalid widget event")
        if "label" in choice and (
            not isinstance(choice["label"], str) or len(choice["label"]) > 200
        ):
            raise ValueError("Invalid choice display label")


class TurnProcessor:
    def __init__(self, model, evidence):
        self.model = model
        self.evidence = evidence
        self.catalog = catalog()

    def start(self, before, incoming):
        validate_input(before, incoming)
        state = copy.deepcopy(before)
        state.setdefault("pending_observation_keys", [])
        # Upgrade legacy observations in working state only; failed turns never migrate storage.
        for index, observation in enumerate(state["observations"]):
            observation.setdefault("id", f"legacy-observation-{index}")
        return {
            "before": copy.deepcopy(before),
            "state": state,
            "input": copy.deepcopy(incoming),
            "trace": {
                "calls": [],
                "retrieval": {"status": "skipped", "reason": "Fixed response"},
                "responsibilities": {},
            },
            "fixed": None,
            "refresh": True,
            "evidence": None,
            "response": None,
        }

    def interpret(self, work):
        state, incoming = work["state"], work["input"]
        ref = incoming["request_id"]
        if incoming.get("language"):
            state["selected_language"] = incoming["language"]
        if (
            incoming.get("language")
            and not incoming.get("text")
            and not incoming.get("choice")
        ):
            for message in state["history"]:
                if message.get("kind") == "opening":
                    message["text"] = opening_text(state["selected_language"])
            work["fixed"] = ""
            return work
        if incoming.get("action") == "request_support":
            self.request_support(work)
            return work
        if (
            state["phase"] == "ended"
            and not state.get("support_requested_input_ref")
            and incoming.get("text")
        ):
            self.interpret_text(work)
            return work
        if state["phase"] == "ended":
            work["fixed"] = (
                localized(
                    state,
                    "support_requested"
                    if state.get("support_requested_input_ref")
                    else "summary",
                )
                if state["assistance_status"] == "human_support_needed"
                else localized(state, "boundary")
            )
            return work
        choice = incoming.get("choice")
        if choice:
            pending = state["pending_widget"]
            if (
                not isinstance(choice, dict)
                or not pending
                or choice.get("widget_id") != pending["widget_id"]
                or choice.get("option_id") not in pending["allowed_option_ids"]
            ):
                raise ValueError("Superseded or invalid widget event")
            value = choice["option_id"]
            if state["phase"] == "identifying":
                self.identify_choice(work, value, pending["purpose"])
                return work
            state["pending_widget"] = None
            if value == "working":
                self.resolve(work, ref)
            elif value == "still":
                state.update(
                    issue_outcome="reported_still_present", outcome_input_ref=ref
                )
                work["refresh"] = False
            return work
        self.interpret_text(work)
        return work

    def request_support(self, work):
        s = work["state"]
        if not s.get("support_requested_input_ref"):
            s.update(
                phase="ended",
                assistance_status="human_support_needed",
                support_requested_input_ref=work["input"]["request_id"],
                pending_widget=None,
                pending_question=None,
                pending_observation_keys=[],
            )
            s["support_summary"] = summary(s)
        work["fixed"] = localized(s, "support_requested")

    def resolve(self, work, ref):
        work["state"].update(
            phase="ended",
            assistance_status="concluded",
            issue_outcome="confirmed_resolved",
            outcome_input_ref=ref,
            pending_widget=None,
        )
        work["fixed"] = localized(work["state"], "working")

    def identify_choice(self, work, value, purpose):
        s = work["state"]
        s["pending_widget"] = None
        if value in ("menu", "back"):
            s.update(
                selected_characteristics=[],
                candidate_model_ids=[],
                confirmed_model_id=None,
                confirmation_input_ref=None,
            )
            if value == "menu" or purpose == "feature":
                s["device_category"] = None
                target = "category"
            else:
                target = "feature"
            work["fixed"] = widget(s, target, self.catalog)
        elif value == "unknown":
            s.update(
                phase="troubleshooting",
                identification_step="complete",
                candidate_model_ids=[],
            )
        elif purpose == "category":
            s["device_category"] = value
            work["fixed"] = widget(s, "feature", self.catalog)
        elif purpose == "feature":
            s["selected_characteristics"] = [value]
            work["fixed"] = widget(s, "model", self.catalog)
        elif purpose == "model":
            model = next(r for r in self.catalog if r["id"] == value)
            s.update(
                confirmed_model_id=model["id"],
                confirmation_input_ref=work["input"]["request_id"],
                phase="troubleshooting",
                identification_step="complete",
            )

    def interpret_text(self, work):
        s, incoming, trace = work["state"], work["input"], work["trace"]
        text, ref = incoming["text"], incoming["request_id"]
        aliases = {f"obs-{i + 1}": obs["id"] for i, obs in enumerate(s["observations"])}
        by_id = {oid: alias for alias, oid in aliases.items()}

        def aliased(value):
            if isinstance(value, dict):
                return {key: aliased(item) for key, item in value.items()}
            if isinstance(value, list):
                return [aliased(item) for item in value]
            return by_id.get(value, value) if isinstance(value, str) else value

        payload = {
            "new_input": incoming,
            "state": aliased(s),
            "history": aliased(s["history"]),
            "catalog": [
                {"id": r["id"], "category": r["category"]} for r in self.catalog
            ],
        }

        def validate(p):
            if p.message_intent != "support" and (
                p.human_support_requested
                or p.human_support_quote
                or p.category
                or p.model_mention
                or p.model_quote
                or p.symptoms
                or p.working_issue
                or p.observations
                or p.progress != "none"
                or p.check_answer
                or p.explicit_resolution
                or p.resolution_quote
                or p.symptom_persists
                or p.boundary not in ("not_applicable", "same_case", "uncertain")
            ):
                raise ValueError("Support content requires message_intent=support")
            if p.human_support_requested and (
                not p.human_support_quote
                or p.human_support_quote.casefold() not in text.casefold()
            ):
                raise ValueError("Human-support request requires a current input quote")
            if p.model_mention and (
                not p.model_quote or p.model_quote.casefold() not in text.casefold()
            ):
                raise ValueError(
                    "Model identity quote must come from the current input; otherwise return null"
                )
            for observation in p.observations:
                if observation.availability == "unavailable" and re.fullmatch(
                    r"\s*(done|completed|checked|ok|okay|understood|ทำแล้ว|เสร็จแล้ว|เรียบร้อย(?:แล้ว)?|ตรวจแล้ว|เช็กแล้ว|เช็คแล้ว|โอเค|รับทราบ)(?:\s*(?:ครับ|ค่ะ|คะ))?\s*[.!]?\s*",
                    text,
                    re.IGNORECASE,
                ):
                    raise ValueError(
                        "Completion acknowledgment leaves results missing; it does not report unavailable information"
                    )
                if (
                    not observation.quote
                    or observation.quote.casefold() not in text.casefold()
                ):
                    raise ValueError("Observation lacks a customer input quote")
            for value, quote in [(p.explicit_resolution, p.resolution_quote)]:
                if value and (not quote or quote.casefold() not in text.casefold()):
                    raise ValueError("Report lacks a customer input quote")
            if p.explicit_resolution and re.fullmatch(
                r"\s*(done|ok|okay|completed|เสร็จแล้ว|เรียบร้อย)\s*[.!]?\s*",
                text,
                re.IGNORECASE,
            ):
                raise ValueError("Completion acknowledgment is not resolution")
            if p.category and p.category not in {r["category"] for r in self.catalog}:
                raise ValueError("Category not in catalog")
            answer = p.check_answer
            if answer is not None:
                if check_for(s) is None:
                    raise ValueError("Check answer requires a current check")
                known = {obs["id"] for obs in s["observations"]}
                existing_ids = [
                    aliases.get(oid, oid) for oid in answer.existing_observation_ids
                ]
                if any(oid not in known for oid in existing_ids):
                    raise ValueError("Check answer references an unknown observation")
                if any(
                    i < 0 or i >= len(p.observations)
                    for i in answer.new_observation_indexes
                ):
                    raise ValueError(
                        "Check answer references an invalid new observation index"
                    )
                if answer.answer_status == "sufficient":
                    proposed_state = dict(
                        s,
                        observations=s["observations"]
                        + [obs.model_dump() for obs in p.observations],
                    )
                    if unavailable_keys(proposed_state).intersection(
                        check_for(s).get("requested_observation_keys", [])
                    ):
                        raise ValueError(
                            "Unavailable required information cannot supply a sufficient check result"
                        )
                    if answer.missing_information or not (
                        answer.existing_observation_ids
                        or answer.new_observation_indexes
                    ):
                        raise ValueError(
                            "Sufficient check answer needs linked observations and no missing information"
                        )
                    linked = [
                        obs for obs in s["observations"] if obs["id"] in existing_ids
                    ] + [
                        p.observations[i].model_dump()
                        for i in answer.new_observation_indexes
                    ]
                    if any(obs.get("availability") == "unavailable" for obs in linked):
                        raise ValueError(
                            "Unavailable information cannot supply a sufficient check result"
                        )
                    if p.progress == "blocked":
                        raise ValueError(
                            "Blocked action cannot have a sufficient check answer"
                        )
                elif not any(item.strip() for item in answer.missing_information):
                    raise ValueError(
                        "Insufficient check answer must identify missing information"
                    )

        proposal = self.model.generate(
            "interpretation", INTERPRET_PROMPT, payload, Interpretation, validate
        )
        trace["observation_aliases"] = aliases
        proposal = proposal.model_copy(deep=True)
        if proposal.check_answer:
            proposal.check_answer.existing_observation_ids = [
                aliases.get(oid, oid)
                for oid in proposal.check_answer.existing_observation_ids
            ]
        trace["interpretation"] = proposal.model_dump()
        if proposal.human_support_requested:
            self.request_support(work)
            return
        if s["phase"] == "ended":
            work["fixed"] = localized(
                s,
                "summary"
                if s["assistance_status"] == "human_support_needed"
                else "boundary",
            )
            return
        if proposal.message_intent != "support":
            self.respond_social(work, proposal.message_intent)
            return
        has_issue = bool(
            s["working_issue"] or s["reported_symptoms"] or s["current_stage"]
        )
        boundary = proposal.boundary
        if not has_issue and boundary in (
            "uncertain",
            "distinct_issue",
            "different_device",
        ):
            boundary = "not_applicable"
            trace["boundary_override"] = "No established issue to compare"
        if boundary in (
            "different_device",
            "distinct_issue",
            "fact_correction",
            "uncertain",
            "stop",
        ):
            key = {
                "different_device": "boundary",
                "distinct_issue": "boundary",
                "fact_correction": "correction",
                "uncertain": "uncertain",
                "stop": "stop",
            }[boundary]
            if boundary == "stop":
                s.update(phase="ended", assistance_status="stopped")
            work["fixed"] = localized(s, key)
            return
        named = exact_model(
            proposal.model_mention, proposal.model_quote, text, self.catalog
        )
        if (
            s["phase"] == "troubleshooting"
            and named
            and named["id"] != s["confirmed_model_id"]
        ):
            work["fixed"] = localized(s, "boundary")
            return
        new_observations = []
        for obs in proposal.observations:
            observation_id = str(uuid4())
            new_observations.append(observation_id)
            s["observations"].append(
                {
                    "id": observation_id,
                    "key": obs.key,
                    "value": obs.value,
                    "quote": obs.quote,
                    "availability": obs.availability,
                    "input_ref": ref,
                }
            )
        trace["responsibilities"]["observations"] = "interpretation"
        if s["phase"] == "identifying":
            s["reported_symptoms"] += [
                v for v in proposal.symptoms if v not in s["reported_symptoms"]
            ]
            if proposal.working_issue and not s["working_issue"]:
                s["working_issue"] = proposal.working_issue
            if named:
                s.update(
                    confirmed_model_id=named["id"],
                    confirmation_input_ref=ref,
                    device_category=named["category"],
                    phase="troubleshooting",
                    identification_step="complete",
                    pending_widget=None,
                    selected_characteristics=[],
                )
            else:
                if proposal.category:
                    s["device_category"] = proposal.category
                if not (
                    s["working_issue"] or s["reported_symptoms"] or s["device_category"]
                ):
                    work["fixed"] = localized(s, "invite")
                    return
                # Preserve current valid navigation if the customer supplies only more issue details.
                purpose = "feature" if s["device_category"] else "category"
                work["fixed"] = widget(s, purpose, self.catalog)
            trace["responsibilities"].update(
                reported_symptoms="interpretation", working_issue="interpretation"
            )
        if work["fixed"] is not None:
            return
        if not s["working_issue"] and proposal.working_issue:
            s["working_issue"] = proposal.working_issue
            trace["responsibilities"]["working_issue"] = "interpretation"
        if proposal.symptoms:
            s["reported_symptoms"] += [
                value
                for value in proposal.symptoms
                if value not in s["reported_symptoms"]
            ]
            trace["responsibilities"]["reported_symptoms"] = "interpretation"
        if proposal.symptom_persists:
            s.update(issue_outcome="reported_still_present", outcome_input_ref=ref)
        check = check_for(s)
        if check:
            if proposal.progress != "none":
                check["progress"] = proposal.progress
            answer = proposal.check_answer
            if answer is not None:
                check["observation_refs"] = list(
                    dict.fromkeys(
                        check.get("observation_refs", [])
                        + answer.existing_observation_ids
                        + [new_observations[i] for i in answer.new_observation_indexes]
                    )
                )
                check["answer_status"] = answer.answer_status
                check["missing_information"] = answer.missing_information
                check["answer_input_ref"] = ref
            work["refresh"] = (
                check.get("answer_status") == "sufficient"
                and check["progress"] != "blocked"
            ) or bool(
                unavailable_keys(s).intersection(
                    s["pending_observation_keys"]
                    + check.get("requested_observation_keys", [])
                )
            )
            trace["responsibilities"]["check_history"] = "interpretation"
        if proposal.explicit_resolution:
            self.resolve(work, ref)
            return
        work["trace"]["interpreted_working_state"] = copy.deepcopy(s)

    def respond_social(self, work, intent):
        """A social turn records history without consuming the pending interaction."""
        s = work["state"]
        prefix = localized(s, intent) if intent in ("greeting", "thanks") else ""
        if s["pending_question"]:
            follow_up = localized(s, "resume")
        elif s["pending_widget"] and s["pending_widget"]["purpose"] in (
            "category",
            "feature",
            "model",
        ):
            follow_up = localized(s, s["pending_widget"]["purpose"])
        elif s["working_issue"] or s["reported_symptoms"] or s["current_stage"]:
            follow_up = localized(s, "resume")
        else:
            follow_up = localized(s, "invite")
        work["fixed"] = " ".join(part for part in (prefix, follow_up) if part)

    def plan(self, work):
        s, trace = work["state"], work["trace"]
        trace["interpreted_working_state"] = copy.deepcopy(s)
        if work["fixed"] is not None:
            work["response"] = work["fixed"]
            return work
        if not s["working_issue"] and not s["reported_symptoms"]:
            work["response"] = localized(s, "issue")
            return work
        evidence = self.evidence.prepare(s, work["refresh"], trace)
        work["evidence"] = evidence
        trace["evidence"] = evidence
        working = copy.deepcopy(s)
        payload = {
            "new_input": work["input"],
            "selected_language": s["selected_language"],
            "state": working,
            "history": s["history"],
            "evidence": evidence,
            "route": "next_supported_stage"
            if work["refresh"]
            else "current_action_help_or_missing_result",
        }

        def validate(plan):
            if not plan.answer.strip():
                raise ValueError("Empty response")
            for use in plan.sources:
                if (
                    use.source_id not in evidence["sources"]
                    or not use.applicability_reason.strip()
                ):
                    raise ValueError("Invalid evidence reference")
            if plan.kind != "limitation" and plan.limitation_reason != "none":
                raise ValueError(
                    "Only a limitation may declare an evidence limitation reason"
                )
            if plan.kind == "limitation":
                if plan.interaction != "none":
                    raise ValueError("Limitation cannot request a customer response")
                if plan.limitation_reason == "none":
                    raise ValueError("Limitation needs a specific evidence reason")
                if (
                    plan.limitation_reason == "evidence_exhausted"
                    and check_for(s)
                    and (
                        check_for(s).get("answer_status") != "sufficient"
                        or check_for(s).get("progress") == "blocked"
                    )
                ):
                    raise ValueError(
                        "Missing results or blocked action do not establish exhausted evidence; clarify or state missing applicable evidence"
                    )
            if plan.kind == "guidance":
                if not work["refresh"]:
                    raise ValueError(
                        "Missing result or obstacle must not advance guidance"
                    )
                if not plan.sources or not plan.check_key:
                    raise ValueError("Guidance needs sources, key and expected result")
                if plan.check_key in {c["key"] for c in s["check_history"]}:
                    raise ValueError("Repeated check requires clarification")
            elif plan.check_key:
                raise ValueError("Clarification/limitation must not create a check")
            if plan.kind != "limitation" and plan.interaction == "none":
                raise ValueError("Guidance/clarification needs a response interaction")
            needs_observation = plan.interaction in (
                "observation",
                "observation_and_issue_outcome",
            )
            if needs_observation and not plan.expected_observation.strip():
                raise ValueError(
                    "Clarification must record the missing observation being requested"
                )
            if needs_observation and (
                not plan.requested_observation_keys
                or any(not key.strip() for key in plan.requested_observation_keys)
            ):
                raise ValueError("Observation requests need stable observation keys")
            if not needs_observation and plan.requested_observation_keys:
                raise ValueError(
                    "Only observation requests may declare observation keys"
                )
            if unavailable_keys(s).intersection(plan.requested_observation_keys):
                raise ValueError(
                    "Cannot request information already reported unavailable"
                )
            if not needs_observation and plan.expected_observation.strip():
                raise ValueError("Outcome-only and limitation questions are code-owned")

        plan = self.model.generate(
            "response_planning",
            PLAN_PROMPT
            + "\nFor this request, write the entire customer-facing answer and expected_observation in "
            + ("English" if s["selected_language"] == "en" else "Thai")
            + ". This overrides source language and prior response language. Do not promise instructions before applicable evidence is available.",
            payload,
            Plan,
            validate,
        )
        trace["plan"] = plan.model_dump()
        trace["planning_working_state"] = working
        questions = []
        if plan.interaction in ("observation", "observation_and_issue_outcome"):
            questions.append(plan.expected_observation.strip())
        if plan.asks_issue_outcome:
            questions.append(localized(s, "issue_outcome_question"))
        pending_question = "\n\n".join(questions)
        work["response"] = plan.answer.strip()
        s["pending_question"] = pending_question or None
        s["pending_observation_keys"] = list(plan.requested_observation_keys)
        trace["interaction"] = {
            "kind": plan.interaction,
            "question": pending_question,
            "requests_issue_outcome": plan.asks_issue_outcome,
        }
        s["pending_widget"] = None
        if plan.kind == "guidance":
            check = {
                "id": str(uuid4()),
                "key": plan.check_key,
                "instruction": work["response"],
                "expected_observation": pending_question,
                "requested_observation_keys": list(plan.requested_observation_keys),
                "progress": "suggested",
                "observation_refs": [],
                "answer_status": "insufficient",
                "missing_information": [pending_question],
                "answer_input_ref": None,
                "suggested_input_ref": work["input"]["request_id"],
                "source_ids": [u.source_id for u in plan.sources],
                "source_references": {
                    u.source_id: copy.deepcopy(
                        evidence["sources"][u.source_id]["reference"]
                    )
                    for u in plan.sources
                },
            }
            s["check_history"].append(check)
            s["current_stage"] = check["id"]
            trace["responsibilities"]["check_history"] = "response_planning"
        if plan.kind == "limitation":
            s.update(phase="ended", assistance_status="human_support_needed")
            s["support_summary"] = summary(s)
            work["response"] += "\n\n" + localized(s, "summary")
        elif plan.asks_issue_outcome:
            s["pending_widget"] = {
                "widget_id": str(uuid4()),
                "purpose": "outcome",
                "allowed_option_ids": ["working", "still"],
            }
        trace["responsibilities"]["pending_question"] = "response_planning"
        return work

    def finish(self, work):
        s, before, incoming, trace = (
            work["state"],
            work["before"],
            work["input"],
            work["trace"],
        )
        if (
            before["confirmed_model_id"]
            and s["confirmed_model_id"] != before["confirmed_model_id"]
        ):
            raise ValueError("Protected identity changed")
        if before["phase"] != "identifying" and s["phase"] == "identifying":
            raise ValueError("Cannot return to identification")
        ref = incoming["request_id"]
        if s["phase"] == "ended":
            s["pending_widget"] = None
            s["pending_question"] = None
            s["pending_observation_keys"] = []
        if s["pending_widget"] and s["pending_widget"] != before["pending_widget"]:
            s["pending_widget"]["originating_turn"] = ref
        if work["response"]:
            s["history"].append(
                {
                    "role": "customer",
                    "input_ref": ref,
                    "text": incoming.get("text", ""),
                    "choice": incoming.get("choice"),
                    "display_label": (incoming.get("choice") or {}).get("label"),
                    "language": incoming.get("language"),
                    "action": incoming.get("action"),
                    "message_intent": (trace.get("interpretation") or {}).get(
                        "message_intent"
                    ),
                }
            )
            s["history"].append(
                {"role": "assistant", "input_ref": ref, "text": work["response"]}
            )
        delta = changes(
            before,
            s,
            trace.get("interpreted_working_state", s),
            trace["responsibilities"],
        )
        return {
            "request_id": ref,
            "response": work["response"],
            "before": before,
            "after": s,
            "changes": delta,
            "trace": trace,
        }

    def process(self, before, incoming):
        work = self.start(before, incoming)
        work = self.interpret(work)
        work = self.plan(work)
        return self.finish(work)
