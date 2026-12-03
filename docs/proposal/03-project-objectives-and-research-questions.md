# Project Objectives and Research Questions

## Project Objectives

1. Build an automated update that turns confirmed retrieval misses into validated query anchors linked to existing official KB passages.
2. Compare Static RAG and Self-Improving RAG on the same 30 frozen Tuya smart-camera cases in three batches: eight Batch 1 source cases, eight linked and four control Batch 2 cases, and eight linked and two control Batch 3 cases.
3. Demonstrate how the researcher prepares reference evidence, how the agent generates and validates memory after Batch 1, and whether Batch 2 retrieves the expected evidence and diagnoses cases correctly.

## Research Questions

> **RQ1:** Can an automated feedback loop turn confirmed retrieval misses into evidence-linked retrieval memory using references prepared by a human before the run?

> **RQ2:** On unseen later-batch cases, does access to that memory help the expected official evidence reach the diagnostic model, without harming unrelated cases?

## Experimental Variables

| Role | Variable |
| :--- | :--- |
| Intervention | Availability of cumulative validated retrieval memory in Self-Improving RAG during Batches 2 and 3 |
| Outcomes | Primary: paired Evidence Hit@2 on linked later-batch cases. Secondary: Hit@5, best expected-passage rank, and mean reciprocal rank. Harm: any control case that gets worse with memory |
| Controls | Same official KB, frozen transcripts, case order, diagnosis model, prompt, embedding model, retrieval budget, and output schema |
| Audit evidence | Source case, expected and retrieved passage IDs, generated query anchor, validation result, and memory use in later retrieval |

The working hypothesis is that retrieval memory increases evidence hits on linked Batch 2 cases without degrading control cases. The diagnosis label is recorded but not used as an outcome, because a label chosen from a closed set can be guessed and does not show whether the problem is fixed. Flat and negative results are valid outcomes.
