# Project Context

Last updated: 2026-12-03

## Project

**English title:** Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

**Thai title:** วงจรป้อนกลับอัตโนมัติและหน่วยความจำประสบการณ์ร่วมสำหรับ Diagnostic RAG ที่ปรับปรุงตนเอง

The research compares Static RAG with retrieval-only Self-Improving RAG on 30 frozen synthetic Tuya smart-camera cases in three batches. The research questions are whether an automatic update can turn confirmed misses into grounded retrieval memory and whether that memory changes retrieval and diagnosis on unseen cases.

## Confirmed Scope

- Submission deadline is November 29, 2026 at 11:00 ICT (Bangkok). The original six-week, approximately 30-hour plan is historical. The API cap remains USD 20.
- Batch 1 has 8 source cases. Batch 2 has 8 linked and 4 control cases. Batch 3 has 8 linked and 2 control cases. Both conditions use the same frozen transcripts, official KB, model, prompt, embeddings, and retrieval budget.
- Before running, the researcher acts as technician and verifies each case's gold diagnosis, expected official passage IDs, and exact evidence spans. Every reference must already exist in the frozen KB. The diagnostic model sees only the transcript and the passages retrieved for it.
- After Batch 1 and Batch 2, any valid diagnosis with no expected passage retrieved triggers query-anchor generation, whether or not it is correct. Memory is cumulative and anchors are usable only from the next batch, matching at a cosine threshold of 0.49 calibrated on development data. Validation checks the structure, expected ID, exact span, and duplicates, without per-item approval.
- Report paired Evidence Hit@2 (primary), Hit@5, expected rank, MRR, and control-case harm. The diagnosis label is recorded but not used as an outcome. Show source case, expected and retrieved evidence, candidate validation, and actual memory use in an offline back-office demo.
- Reuse selected code from Customer Support Agent and record its source revision. Corrective memory, RAGAS, fine-tuning, and live customer feedback are outside this submission.

## Authoritative Files

- [Proposal index](docs/proposal/README.md)
- [Agent skills configuration](AGENTS.md#agent-skills)
- [Final project report draft](docs/final-project.md)
- [Workflow and assumptions](docs/proposal/06-ai-application-approach-and-system-development-framework.md)
- [Data and references](docs/proposal/07-required-data-and-data-sources.md)
- [Metrics](docs/proposal/08-kpis-and-success-metrics.md)
- [Submission plan](docs/proposal/10-work-plan-expected-outcomes-and-references.md#revised-submission-scope)
- [Presentation outline](docs/presentation-outline.md), [generation prompt](docs/presentation-prompt.md), [visual prompts](docs/presentation-visual-prompts.md), and [Thai speaker notes](docs/presentation-speaker-notes-th.md)

## Current State

- The reported experiment used a frozen 30-case, three-batch benchmark. On linked Batch 2 and 3 cases, Hit@2 rose from 4/16 to 12/16 and MRR from 0.276 to 0.705. Hit@5 rose from 8/16 to 14/16, and harm was 0 of 6 controls.
- The public repository contains the implementation, proposal, and aggregate report. The frozen benchmark, run artifacts, and generated deliverables are held in the private evaluation bundle.

## Next Actions

1. Use the private evaluation bundle for any rerun or case-level audit.
2. Verify whether the deck PDF was exported and the deliverables were submitted. The documented November 29 deadline has passed.

## Cross-Device Handoff

Pull the branch and check Git status before editing. Review and commit or push only the intended files when authorized. Keep credentials, private data, and generated local caches outside Git.
