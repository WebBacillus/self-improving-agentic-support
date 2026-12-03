# AI Application Approach and System Development Framework

## 6.1 Diagnostic Task

The input is a frozen synthetic support transcript. The diagnostic model reads that transcript and the official KB passages retrieved for it. It returns a permitted `diagnosis_id`, cited `evidence_ids`, and a brief reason. The evaluator retains the actual retrieved passage IDs independently of citations reported by the model.

The stack is Python, structured JSON validation, in-process exact cosine retrieval, and OpenAI. The diagnosis model is `gpt-4.1-mini-2025-04-14` at temperature 0. Retrieval uses `text-embedding-3-small` at 1,536 dimensions and supplies the top two official passages. KB passages are embedded once per run, and both conditions share those vectors. Selected code is adapted from `WebBacillus/customer-support-agent`, and each run records the source revision and runner hashes.

## 6.2 Assumptions and Responsibilities

1. **Researcher acting as technician.** For each synthetic case, the researcher defines the gold diagnosis, verifies the applicable official Tuya passage IDs, and records an exact supporting span for each reference before the run.
2. **Complete benchmark KB.** All expected passages exist in the fixed official KB at the start. Preflight verifies the IDs and exact spans before Batch 1. A missing reference blocks the measured run and is recorded as a KB coverage gap.
3. **Isolated answer key.** The diagnostic model sees the transcript and retrieved official passages. The evaluator and memory writer can use Batch 1 references after scoring. The writer receives only the source case and its verified evidence. Batch 2 references are reserved for evaluation.
4. **Automatic update.** During the measured run, the feedback router, writer, and validator execute without per-item human approval. The researcher inspects the decisions and their evidence in the offline demo.

## 6.3 Sequential Comparison

Freeze 30 cases before any benchmark call. Batch 1 holds eight source cases, one per diagnostic pattern. Batch 2 holds eight linked cases, each a new wording of one Batch 1 pattern, and four control cases with nearby problems that have no source. Batch 3 holds eight more linked cases, one per pattern, and two new controls. The controls test whether memory pulls in the wrong evidence. No benchmark case is sent to a model before the freeze. Two small pilot runs informed the choice of trigger, KB size, and metrics, and the protocol was extended to three batches before the final measured run.

```text
Static RAG          Batch 1: official KB  ──────────────────► Batch 2: official KB
Self-Improving RAG  Batch 1: official KB  ─► Validate memory ─► Batch 2: official KB + retrieval memory
```

Both conditions start with the same KB, case order, diagnosis model, prompt, embeddings, official-passage budget, and output schema. Only Self-Improving RAG can use accepted memory. Memory is cumulative: anchors written after Batch 1 are usable from Batch 2, and anchors written after Batch 2 are usable from Batch 3. Keep each batch's results as originally scored.

## 6.4 Feedback Routing After Batches 1 and 2

| Observed outcome | Recorded decision |
| :--- | :--- |
| Valid diagnosis, correct or incorrect, and no expected passage in the supplied passages | Confirm a retrieval miss against the frozen references and generate query anchors |
| Valid incorrect diagnosis with expected evidence retrieved | Log for analysis of evidence use |
| Correct diagnosis with an evidence hit | Record both scores and skip memory generation |
| Invalid diagnosis or failed execution | Log the failure and skip memory generation |

The route keys on missed evidence alone, because the study measures retrieval: a label chosen from a closed set can be correct without the supporting passage. The logs also support investigating other contributing factors.

```text
Technician reference verified against the frozen KB
  ├─ Expected passage absent from the KB → Block preflight and record a KB gap
  └─ Reference present → Score the Batch 1 diagnosis and saved retrieval results
       ├─ All expected passages missed (any valid diagnosis) → Write and validate anchors
       │    ├─ Pass → Publish to retrieval memory for Batch 2
       │    └─ Fail → Quarantine with the reason
       └─ Other results → Log only
```

## 6.5 Memory Generation and Validation

Generate alternative phrasings from the Batch 1 customer's description. Each candidate stores its source case ID, query variation, expected evidence ID, and exact supporting span. A query anchor is a searchable pointer to the original passage. The writer requests three anchors per expected passage with up to 2,000 output tokens. It gets one automatic retry per source case, and every attempt is logged with its status and any incomplete-response details.

For example, an anchor about live view working but event clips being absent could link to a verified passage about motion detection and event recording. The validator checks required fields, confirms the evidence ID is among that case's expected IDs, matches the span to the frozen KB text, and checks for duplicates. Log rejected candidates and their reasons in quarantine.

## 6.6 Later Retrieval and Offline Demo

For each Batch 2 case, base retrieval searches the same fixed KB in both conditions. In Self-Improving RAG, an anchor matches when its cosine similarity to the transcript query is at least 0.49. The threshold is calibrated on separate development pairs before any benchmark call. A matching anchor's linked passage scores the higher of its own similarity and the anchor's. Passage IDs are deduplicated, ties break by passage ID, and the top two official passages go to the diagnostic model. Record whether each passage came from base retrieval, memory, or both.

The offline back-office view shows the researcher's reference evidence, the Batch 1 retrieval result, why the router chose the case, the generated anchor and validation decision, and the paired Batch 2 evidence and diagnoses. See [evaluation](08-kpis-and-success-metrics.md) for scoring.
