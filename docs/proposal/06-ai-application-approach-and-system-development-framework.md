# AI Application Approach and System Development Framework

## 6.1 AI Task and Selected Components

The AI task is structured diagnosis over synthetic multi-turn Tuya smart-camera support cases. Each frozen conversation contains two to four turns and a gold diagnosis supported by official Tuya evidence.

| Component | Selection | Purpose |
| :--- | :--- | :--- |
| Diagnostic and memory-writing model | `gpt-4.1-mini-2025-04-14` | Produce structured diagnoses, grounded query variations, and corrective instructions |
| Embedding model | `text-embedding-3-small` | Embed KB passages, experience memory, and case queries |
| Vector retrieval | ChromaDB | Maintain separate official-KB and collective-memory collections locally |
| Structured validation | JSON Schema/Pydantic | Reject malformed generated outputs |
| RAG evaluation | RAGAS | Measure Faithfulness and Response Relevancy |
| Deterministic evaluation | Python/pandas | Score diagnosis labels, evidence hits, repeated errors, and memory acceptance |
| Experiment interface | Python scripts or Jupyter notebook | Run and demonstrate the three-batch loop |

Both experimental conditions use the same pinned model, prompt, official KB, embedding model, retrieval settings, case order, and structured output. The only experimental difference is whether accepted collective memory is available and updated between batches.

The diagnostic response contains:

```json
{
  "diagnosis_id": "MOTION_DETECTION_DISABLED",
  "evidence_ids": ["kb-camera-04"],
  "brief_reason": "Event recording is selected, but motion detection is disabled."
}
```

## 6.2 End-to-End Architecture

```text
                         ┌──────────────── Static RAG ────────────────┐
[Frozen case batch] ────►│ Official KB retrieval → Diagnosis → Score │
                         └─────────────────────────────────────────────┘
                                   same cases and order
                         ┌──────────── Self-Improving RAG ────────────┐
[Frozen case batch] ────►│ KB + collective memory → Diagnosis → Score│
                         └──────────────────────┬──────────────────────┘
                                                ▼
                                    [Automatic Feedback Router]
                                      ├─ grounded success/retrieval gap
                                      │       → Q&A/query anchors
                                      ├─ evidence hit + wrong diagnosis
                                      │       → corrective instruction
                                      └─ unsupported/invalid
                                              → quarantine
                                                ▼
                                     [Automatic Memory Validator]
                                                ▼
                               [Collective Experience Memory Update]
                                                ▼
                                     available to next batch only
```

## 6.3 Synthetic Conversation Generation

Each case begins with a researcher-defined scenario card grounded in official Tuya documentation. The card contains a gold `diagnosis_id`, allowed facts, distractors, `expected_evidence_ids`, and an exact `gold_evidence_span`. Two isolated AI roles generate the dialogue:

1. **Customer Simulator:** knows the hidden scenario and reveals only allowed facts in natural customer language.
2. **Support Interviewer:** sees only the conversation and asks one neutral diagnostic question per turn; it cannot see the answer or propose a diagnosis.

The transcript is reviewed against the scenario card and frozen before any experiment begins. Neither simulator receives collective memory.

## 6.4 Experimental Conditions and Sequential Protocol

Twenty-four cases are frozen into three batches of eight. Later batches contain new wording and surface details but predefined links to selected diagnostic patterns from earlier batches.

### Condition A: Static RAG

- Processes Batch 1, Batch 2, and Batch 3 using only the fixed official KB.
- Never writes or retrieves experience memory.

### Condition B: Self-Improving RAG

- Starts Batch 1 with the same official KB and an empty experience-memory collection.
- After a batch is fully scored, routes each interaction and generates candidate memory automatically.
- Makes accepted items available only to the next batch; it never rescores the batch that created them.

This preserves temporal ordering:

```text
Batch 1 → Update 1 → Batch 2 → Update 2 → Batch 3 → Final analysis
```

## 6.5 Automated Evaluation and Feedback Routing

The router uses three signal groups:

1. **Task outcome:** exact match between predicted and gold `diagnosis_id`.
2. **Retrieval outcome:** whether the retrieved top-k passages include an `expected_evidence_id`.
3. **RAGAS quality:** Faithfulness and Response Relevancy for the final answer.

RAGAS is not the sole source of truth. Gold labels and evidence identifiers determine correctness and retrieval outcome; RAGAS supplies secondary quality information.

| Observed Outcome | Route | Improvement Action |
| :--- | :--- | :--- |
| Correct diagnosis, evidence hit, and Faithfulness ≥ 0.80 | Grounded success | Generate two or three query variations linked to the same official answer/evidence |
| Wrong diagnosis and expected evidence missing | Retrieval gap | Generate grounded query variations that bridge the case wording to the correct KB passage |
| Wrong diagnosis although expected evidence was retrieved | Reasoning failure | Generate a structured corrective instruction |
| Invalid output, unsupported evidence, or failed validation | Unsafe candidate | Quarantine; do not update memory |

## 6.6 Collective Experience Memory

### Retrieval-Memory Item

```json
{
  "memory_type": "retrieval_anchor",
  "query_variations": [
    "กล้องแจ้งเตือนแต่ไม่มีคลิปย้อนหลัง",
    "มี motion notification แต่ไม่พบ event recording"
  ],
  "diagnosis_id": "MOTION_DETECTION_DISABLED",
  "evidence_ids": ["kb-camera-04"],
  "evidence_span": "...exact text from the supplied KB passage..."
}
```

### Corrective-Memory Item

```json
{
  "memory_type": "corrective_instruction",
  "applicability_conditions": ["event recording is selected", "no event video exists"],
  "misleading_cue": "missing video may appear to indicate SD-card failure",
  "incorrect_diagnosis": "SD_CARD_FORMAT_OR_FAILURE",
  "preferred_diagnosis": "MOTION_DETECTION_DISABLED",
  "corrective_rule": "Check motion detection before attributing missing event video to the SD card.",
  "evidence_ids": ["kb-camera-04"],
  "evidence_span": "...exact text from the supplied KB passage..."
}
```

Synthetic answers are not allowed to become independent facts. Every retrieval anchor points to an existing official passage, and every corrective rule must use a supplied evidence span.

## 6.7 Automatic Memory Validation

A candidate is accepted only if all checks pass:

1. JSON schema and required fields are valid.
2. Diagnosis labels belong to the frozen label set.
3. Every `evidence_id` exists in the supplied official KB context.
4. `evidence_span` exactly occurs in that KB passage.
5. Query variations do not contain a conflicting diagnosis.
6. A similarity check does not flag the candidate as a near-duplicate of an existing item.

Rejected items and reasons are written to a quarantine log. No human approves individual items during the loop. The researcher may inspect logs after the complete experiment but may not edit memory and rerun selected batches.

## 6.8 Experimental Controls

- Freeze all scenarios, batches, prompts, thresholds, and labels before Batch 1.
- Use identical model and retrieval settings for both conditions.
- Update memory only between batches and only in the self-improving condition.
- Save raw outputs, retrieved IDs, RAGAS inputs and scores, generated candidates, validator decisions, token usage, and configuration values.
- Do not tune thresholds or prompts after viewing Batch 2 or Batch 3 results.

## 6.9 Development Process

The project follows a reduced CRISP-DM-style process: define the protocol, prepare the frozen KB and cases, implement static RAG, implement the autonomous memory loop, run the sequential comparison once, and report positive, negative, and neutral outcomes.
