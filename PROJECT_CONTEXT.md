# Project Context

Last updated: 2026-10-14

## Purpose of This File

This is the portable handoff for continuing the project from another device or a new agent session. It records the current direction, non-negotiable constraints, authoritative files, and next actions without depending on local paths or previous chat history.

For full detail, read the numbered files in `docs/proposal/`. Keep this file concise and update it when the project state or major decisions change.

## Project Summary

**English title:** Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

**Thai title:** วงจรป้อนกลับอัตโนมัติและหน่วยความจำประสบการณ์ร่วมสำหรับ Diagnostic RAG ที่ปรับปรุงตนเอง

The project investigates whether an autonomous feedback loop can convert evaluated support interactions into evidence-grounded collective experience memory and whether that memory improves diagnosis on later unseen cases compared with static RAG. The language model is not fine-tuned; improvement occurs through external memory available during later retrieval.

Tuya-compatible smart-security-camera support is the bounded experimental domain. It belongs in the scope and limitations, not in the general project title.

## Research Questions

1. Can an autonomous feedback loop convert evaluated support interactions into grounded collective experience memory without human approval during the loop?
2. Does memory accumulated after each batch improve diagnostic performance on successive unseen smart-camera cases compared with an otherwise identical static RAG system?

## Confirmed Constraints

- Project period: October 3–November 14, 2026.
- Effort: approximately 5 hours per week for 6 weeks, or 30 hours total.
- Planned work: 27 hours with 3 hours of reserve.
- API budget: maximum USD 20 using existing OpenAI API access.
- Environment: personal computer and local vector storage.
- Evaluation: controlled offline experiment with no live users.
- Data: 24 frozen synthetic conversations in 3 sequential batches of 8.
- Submission: proposal/report and offline demonstration; a packaged public source repository is not currently required.
- No fine-tuning, prompt optimization, live feedback, production deployment, secondary experiment, or multi-model comparison.

## Experimental Design

### Domain and Data

- Three problem families: camera offline, viewing or recording failure, and missing motion alerts or event recordings.
- Six frozen diagnosis labels grounded in official Tuya documentation.
- Each case contains 2–4 turns and a gold diagnosis with expected official evidence.
- A Customer Simulator knows the hidden scenario. A separate Support Interviewer sees only the conversation and asks neutral diagnostic questions.
- All cases, batch assignments, gold labels, evidence, pattern links, and prompts are frozen before Batch 1.

### Compared Conditions

- **Static RAG:** fixed official KB with no experience-memory update.
- **Self-Improving RAG:** the same official KB and settings, plus automatically validated collective experience memory that updates only between batches.

Both conditions use the same cases, order, pinned model, prompts, embedding model, retrieval settings, and structured output. The memory policy is the intervention.

### Temporal Protocol

```text
Batch 1 -> Update 1 -> Batch 2 -> Update 2 -> Batch 3 -> Final analysis
```

Memory from a batch can affect only later batches. It cannot rescore the batch that created it. Batch 3 memory is retained only as an output because no measured future batch follows it.

## Autonomous Memory Loop

Collective experience memory contains two layers:

- **Retrieval memory:** grounded query variations or Q&A anchors linked to an existing official KB passage.
- **Corrective memory:** an evidence-backed instruction created when the correct evidence was retrieved but the diagnosis was wrong.

The feedback router uses exact diagnosis correctness, expected-evidence retrieval, and selected RAGAS signals:

- correct diagnosis plus evidence hit and adequate faithfulness: create grounded query variations;
- wrong diagnosis and expected evidence absent: treat as a retrieval gap and create query variations linked to the correct passage;
- wrong diagnosis despite expected evidence being retrieved: treat as a reasoning failure and create a corrective instruction;
- invalid or unsupported output: quarantine it and do not update memory.

Automatic validation checks the schema, frozen diagnosis labels, evidence IDs, exact evidence spans, consistency, and near-duplicates. No person approves individual memory items during the measured loop. The researcher may inspect logs only after the complete experiment and may not selectively edit memory and rerun later batches.

## Evaluation

- **Primary metric:** paired Diagnosis Accuracy by batch.
- **Primary target:** Self-Improving RAG answers at least one more case correctly than Static RAG in Batch 3.
- **Repeated Diagnostic Error Rate:** target at least one fewer repeated-error case than Static RAG.
- **Evidence Hit Rate:** expected official evidence appears in retrieved top-k results.
- **Memory Acceptance Rate:** target at least 80%.
- **Detected Memory Contamination:** target zero.
- **RAGAS:** Faithfulness and Response Relevancy are secondary quality signals, not the sole correctness judge.
- **Faithfulness guardrail:** final-batch self-improving mean no more than 0.05 below static RAG.

All cases will be reported as helped, harmed, or unchanged by memory. Flat or negative results remain valid findings.

## Planned Stack

- Diagnostic and memory-writing model: proposed pinned `gpt-4.1-mini-2025-04-14`, subject to account-access confirmation.
- Embeddings: `text-embedding-3-small`.
- Local vector database: ChromaDB.
- Structured validation: JSON Schema or Pydantic.
- Analysis: Python, pandas, and optionally Jupyter.
- RAG evaluation: RAGAS.

## Ethics and Boundaries

- Synthetic text only; no customer data, credentials, camera feeds, images, or live streams.
- No device control, account action, or replacement of support staff.
- Immutable official KB remains separate from mutable experience memory.
- Every retrieval, route, generated candidate, validation decision, quarantine reason, token count, and cost should be logged.
- Findings are limited to the selected synthetic cases, prompts, model version, and camera problem families.

## Authoritative Files

### Proposal

- `docs/proposal/README.md`: proposal index and confirmed constraints.
- `docs/proposal/01-project-title-and-selected-topic.md` through `10-work-plan-expected-outcomes-and-references.md`: authoritative proposal sections.
- `docs/proposal/glossary.md`: English definitions of project terminology.

### Presentation

- `docs/presentation-outline.md`: ten-slide structure and timing, including dedicated scope, intended-user/stakeholder, and data-source sections.
- `docs/presentation-prompt.md`: self-contained deck-generation prompt.
- `docs/presentation-visual-prompts.md`: standalone image-generation prompts mapped to slides.
- `docs/presentation-speaker-notes-th.md`: Thai speaker notes targeting 11 minutes 15 seconds for the complete ten-slide version.

### Historical Material

- `docs/archive/proposal.md`: archived NotebookLM-derived note. It is not authoritative and should not be updated to match current decisions.

## Current State

- The ten-section proposal and glossary are drafted and aligned around the autonomous memory-loop experiment.
- The latest committed proposal revision is commit `cf98957` on `master`.
- Presentation outline, deck-generation prompt, visual-asset prompts, and Thai speaker notes are available in `docs/`. The expanded ten-slide version now covers project scope, intended users, stakeholders, required data, and data sources explicitly.
- Prototype implementation, dataset generation, and measured experiments have not started.

## Decisions Still to Confirm

- Evidence supporting the practical problem statement before making a strong market claim.
- Access to the proposed pinned OpenAI model.
- Tuya documentation reuse terms before sharing a generated dataset publicly.
- Final slide design after a presentation-generation service produces the first draft.

## Next Actions

1. Review the four presentation files for consistency and generate the first slide draft.
2. Revise the slide deck and rehearse the Thai speaker notes against the 11:15 plan; prepare a shorter version if a nine-minute limit is required.
3. Begin implementation with the frozen protocol, attributed KB, label set, schemas, and temporal controls.

## Cross-Device Resume Checklist

1. Pull the current branch.
2. Read `AGENTS.md`, this file, and `docs/proposal/README.md`.
3. Run `git status --short` before editing.
4. Inspect the most recent commits and any unfinished work recorded under `Current State`.
5. Work only from repository-relative paths and keep secrets outside Git.
6. Before switching devices again, update stale context, review the diff, and commit and push the intended files.
