# Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

**Public project report**

This report summarizes one measured run on the frozen 30-case, three-batch benchmark. The evaluation bundle holds the detailed run records and the rendered report, deck, and demo.

## 1. Project Title and Selected Topic

This project studies how a diagnostic RAG system can learn to retrieve existing evidence from earlier support interactions. The experiment uses synthetic Tuya-compatible smart-camera support cases. It compares Static RAG with Self-Improving RAG that updates retrieval memory between batches.

## 2. Background and Problem Significance

Customers may describe the same camera issue in different words. For example, “live view works, but nobody shows up in the clips” could refer to event recording. If those words miss the relevant official passage, the model may receive weaker evidence and produce an incorrect diagnosis. The project tests whether earlier cases can supply alternative query phrases that connect later customer wording to the correct passage.

## 3. Objectives and Research Questions

1. Can an automated update turn a confirmed retrieval miss into a validated query anchor using technician-verified evidence?
2. On unseen later-batch cases, does access to those anchors help the expected official evidence reach the diagnostic model, without harming unrelated cases?

The first question is evaluated through the memory audit. The second is evaluated by comparing the same Batch 2 and 3 cases under both conditions.

## 4. Scope, Intended Users, and Stakeholders

The benchmark contains 30 synthetic smart-camera conversations in three batches. Batch 1 holds eight source cases. Batch 2 holds eight linked cases, each a new wording of one source pattern, and four controls with nearby problems that have no source. Batch 3 holds eight more linked cases, one per pattern, and two new controls. Static and Self-Improving RAG use the same fixed knowledge base and diagnosis settings. The intervention is the availability of retrieval memory in Batches 2 and 3. The offline experiment excludes live customers, production actions, and model fine-tuning.

The researcher prepares and verifies the cases in the role of a technician. The course reviewer can use the report and demo to inspect the comparison. Support practitioners may use the failure examples to identify questions for a larger evaluation.

## 5. Related Work

Retrieval-augmented generation uses external passages to inform model outputs. Document expansion with predicted queries addresses the mismatch between user wording and source text. Work on language-based feedback shows how lessons can carry forward without updating model weights. This project combines those ideas in a small support experiment where a missed case provides the context for generating a new query anchor. [Literature review](proposal/05-related-work-and-literature-review.md)

## 6. AI Approach and System Implementation

Both conditions start with the same frozen official KB. The Self-Improving RAG memory store starts empty. The diagnostic model receives the transcript and the two highest-ranked official passages, then returns a structured diagnosis. The evaluator compares the prediction with the gold diagnosis and the actual retrieved IDs with the expected evidence IDs.

After Batch 1, and again after Batch 2, a valid diagnosis whose two supplied passages miss every expected passage triggers a memory update, whether or not the label was correct, because the study is about retrieval. Memory is cumulative, and anchors are usable only from the next batch. The writer proposes three alternative customer phrasings for each expected passage, linked to that existing passage. The validator checks required fields, the reference ID, the exact evidence span, and duplicates. Accepted anchors are available only to Self-Improving RAG. An anchor matches when its cosine similarity to the transcript query is at least 0.49. A matching anchor can raise its linked official passage within the same two-passage budget as Static RAG. Only official passage text reaches the diagnostic model.

Two small pilot runs (artifacts kept with the private bundle) informed the choice of trigger, KB size and metrics; they are not reported as results. The protocol was extended to three batches before the final measured run.

| Component | Setting used in the measured run |
| :--- | :--- |
| Diagnosis model | `gpt-4.1-mini-2025-04-14`, temperature 0, strict JSON schema, eight-label catalog |
| Retrieval | `text-embedding-3-small` at 1,536 dimensions with exact cosine. Top two official passages, ties broken by passage ID. KB vectors embedded once and shared by both conditions |
| Memory writer | Same model, three anchors per expected passage, up to 2,000 output tokens, one automatic retry, every attempt logged |
| Match threshold | 0.49, from the development calibration on 8 match and 24 non-match pairs outside the benchmark |
| Reused code | Embedding checks and the strict Responses API request are adapted from Customer Support Agent revision `8b39f8ca106dfde627e55aba50454bde5373360c` |
| Run record | `run.json` in the private bundle records the input and runner hashes, the configuration, and the provider metadata for every call |

[Protocol](proposal/06-ai-application-approach-and-system-development-framework.md)

## 7. Data and Evidence Sources

The KB holds all 271 prepared Tuya FAQ rows from Customer Support Agent, unchanged and linked to their official Tuya Help Center URLs. Every expected passage is one of the 127 reviewed and approved rows. The 30 transcripts are synthetic and contain no real chat text. Before the run, the researcher, acting as technician, checked each gold diagnosis, expected passage ID, and exact supporting span, then froze the benchmark. Preflight verifies every reference against the KB. The diagnostic model receives only the transcript and the retrieved official passages. Later-batch references stay outside diagnosis. The writer may use Batch 2 references after that batch is scored. No benchmark case was sent to a model before the freeze.

The private benchmark manifest records the KB provenance, the pre-registered metrics, and the frozen file hashes. [Data schema and sources](proposal/07-required-data-and-data-sources.md)

## 8. Evaluation and Experimental Results

Hit@2, the primary metric, means at least one expected passage is among the two passages supplied to the model. Hit@5, the best expected rank among all 271 passages, and MRR show retrieval movement below the cutoff. Harm means a control case gets worse with memory. [Evaluation rules](proposal/08-kpis-and-success-metrics.md)

All 60 case runs (30 cases × 2 conditions) returned a valid diagnosis, and there were no provider failures. The private run records retain the case-level scores.

### Results by batch

| Cases | Metric | Static RAG | Self-Improving RAG |
| :--- | :--- | :--- | :--- |
| Batch 1 (8, memory empty) | Hit@2 | 2/8 | 2/8 |
| Batch 2 linked (8) | Hit@2 / Hit@5 | 2/8 / 4/8 | 5/8 / 7/8 |
| Batch 2 linked | Median rank (mean) · MRR | 4.5 (11.4) · 0.249 | 2 (3.0) · 0.595 |
| Batch 2 control (4) | Hit@2 · Hit@5 | 4/4 · 4/4 | 4/4 · 4/4 |
| Batch 3 linked (8) | Hit@2 / Hit@5 | 2/8 / 4/8 | 7/8 / 7/8 |
| Batch 3 linked | Median rank (mean) · MRR | 7.5 (11.5) · 0.303 | 1 (6.6) · 0.815 |
| Batch 3 control (2) | Hit@2 · Hit@5 · MRR | 1/2 · 2/2 · 0.375 | 1/2 · 2/2 · 0.350 |
| Batch 2+3 linked (16) | **Hit@2 (primary)** | **4/16** | **12/16** |
| Batch 2+3 linked | Hit@5 · MRR | 8/16 · 0.276 | 14/16 · 0.705 |

Memory produced eight Hit@2 gains and no losses. No control case got worse, so harm is 0 of 6.

### Cumulative memory audit

| Update after | Usable from | Evidence misses | Generated | Accepted | Quarantined | Cumulative |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Batch 1 | Batch 2 | 6 | 18 | 18 | 0 | 18 |
| Batch 2 | Batch 3 | 3 | 9 | 9 | 0 | 27 |

After Batch 1, BAND, OPEN, APP, SAMS, EVENT, and NEWNET triggered the writer. After Batch 2, QR, APP, and EVENT triggered it. The B1-SAMS writer call failed once and succeeded on its automatic retry, and both attempts are logged. `memory.json` in the private bundle links every anchor to its source case, official passage, and first usable batch.

### Interpretation and limitations

- **RQ1:** the loop turned nine evidence misses into 27 validated anchors over two automatic updates. Anchors written after Batch 2 fixed B3-QR-03 and B3-EVENT-03, so memory accumulated usefully across batches.
- **RQ2:** on linked Batch 2 and 3 cases, Hit@2 rose from 4/16 to 12/16, Hit@5 from 8/16 to 14/16, and MRR from 0.276 to 0.705, with no harm to the six controls.
- **Side effect:** in B3-CTRL-HUAWEI-01, a Samsung anchor moved the expected passage from rank 4 to 5. Hit@2 was unchanged, so this does not count as harm, but anchors can cross patterns.
- **Limitations:** 16 linked later cases give case-level observations, not statistical effects. The runner also records a diagnosis label from an 8-label list for every case; because a closed-set label can be guessed and does not show whether the problem is fixed, the study does not use it as an outcome. The development threshold overlapped (30 of 32 correct). Writer output is nondeterministic, so the anchor set and the case that shows a side effect can shift between runs. The cases are synthetic and were verified by the researcher, and the results apply only to this KB, model, and configuration.

## 9. Ethics, Privacy, Security, and Responsible AI

Use synthetic text and public official references. Keep the official KB fixed and retain an audit trail from source case to accepted anchor. Exact-span checks verify provenance. Paired results help reveal situations where an anchor steers retrieval toward an unsuitable passage. This benchmark assumes the researcher can verify gold evidence in advance. Obtaining dependable feedback from real customer cases is a separate problem.

## 10. Delivery, Offline Demo, and References

### Offline demo

Show the following sequence from the saved measured artifacts.

1. Open a Batch 1 case, for example B1-NEWNET-01, and show its technician-verified evidence alongside the retrieved passages and predicted diagnosis.
2. Show the router decision and the audit of any generated anchor, including its passage ID and validation outcome.
3. Open its linked Batch 2 case, B2-NEWNET-02, and compare the retrieved evidence (rank 39 → 1) and diagnosis between the two conditions. Then show B3-QR-03, which uses an anchor written after Batch 2, B3-CTRL-HUAWEI-01 as the side effect, and the controls as the harm check.

If an illustrative example is used, label it as such. The final slides can use these same sections to introduce the problem, explain the experiment, and present the demo and results. Prepare the final report as HTML with a PDF export. The presentation can use the same verified results and demo evidence.

### References

See the proposal's [bibliography](proposal/10-work-plan-expected-outcomes-and-references.md#references-apa-7th-edition) for RAG, document expansion, experiential memory, and the official Tuya source list.
