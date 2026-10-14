# Presentation Outline

## Recommended Format

- **Total slides:** 10 slides, consisting of 1 cover slide and 9 content slides
- **Presentation time:** approximately 11–12 minutes for the complete version; a nine-minute trim is possible
- **Main narrative:** support systems repeat diagnostic mistakes because conventional RAG does not learn from previous cases; this project builds and tests an autonomous, evidence-grounded memory loop within a small controlled experiment
- **Experimental domain:** synthetic Tuya smart-camera support cases, presented as the study limitation rather than part of the general project title

## Cover — Project Title

### On the slide

**Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG**

- Student name and student ID
- Course name
- Presentation date

### Visual direction

Use a minimal cover. A subtle background can show the relationship between a support conversation, a knowledge base, and shared memory. Do not add methodology details to this slide.

### Speaker focus

Introduce the project in one sentence:

> This project studies whether a diagnostic RAG system can automatically learn evidence-grounded lessons from earlier support cases and use them to avoid repeating similar mistakes in later cases.

### Suggested time

**20 seconds**

---

## Slide 1 — Problem and Motivation

### Main message

Conventional RAG can retrieve product documentation, but it does not automatically retain lessons from successful and failed support interactions.

### On the slide

- Smart-camera troubleshooting depends on details spread across a conversation, such as network changes, recording settings, cloud accounts, and notification permissions.
- Different customers can describe the same underlying fault using very different wording.
- A static RAG system may therefore miss the relevant document or repeat an earlier wrong diagnosis.
- The project tests a small offline proof of concept using synthetic Tuya-compatible smart-camera support cases.

### Evidence callout

Security and access controls represented **36.32% of Thailand's smart-home revenue in 2024**, the largest product segment. This supports the practical relevance of the experimental domain but does not mean cameras alone represented 36.32% of purchases.

Source: Grand View Research (2026), using 2024 market data.

### Visual direction

Show one simple contrast:

`New support case → Static RAG → Same possible mistake`

Beside it, show a small memory symbol indicating the missing capability. Keep the slide focused on the problem rather than the complete solution.

### Speaker focus

Explain that Tuya smart-camera support provides a bounded and practically relevant experimental domain. The research contribution remains a general memory mechanism, which is why the brand does not appear in the project title.

### Suggested time

**1 minute**

---

## Slide 2 — Project Scope and Boundaries

### Main message

The project deliberately limits the technical experiment so its findings remain feasible and interpretable.

### On the slide

**In scope**

- Synthetic multi-turn smart-camera support cases grounded in official documentation
- Static RAG versus self-improving RAG over the same frozen batches
- Automatic routing, memory generation, validation, quarantine, and evaluation

**Out of scope**

- Live users, production helpdesk deployment, camera feeds, or account actions
- Fine-tuning, multi-model comparison, prompt optimization, or a secondary experiment
- Claims about customer satisfaction, ticket deflection, cost savings, or generalization beyond the benchmark

### Visual direction

Use one clear boundary diagram with the experiment inside and excluded production capabilities outside. Keep In Scope and Out of Scope visually distinct without using a dense checklist.

### Speaker focus

Emphasize that the limited scope makes the causal comparison and 30-hour implementation feasible. The study does not test production business outcomes.

### Suggested time

**55 seconds**

---

## Slide 3 — Intended Users and Stakeholders

### Main message

The project serves academic and technical users of the research output; live customers are not study participants.

### On the slide

| Intended user | Need | Project output |
| :--- | :--- | :--- |
| Student researcher | Feasible and reproducible experiment | Scripts or notebook, frozen data, and results |
| Academic reviewer | Evidence that isolates the memory intervention | Controlled comparison, metrics, and limitations |
| AI or support practitioner | Early evidence about when autonomous memory helps or harms | Audit logs, examples, and documented failure modes |

**Stakeholder relationships**

- Student researcher: develops, runs, and reports the experiment
- Course instructor or reviewer: evaluates rigor and feasibility
- AI or support practitioner and smart-home support team: potential future users or beneficiaries
- Public document owner: source-rights holder requiring attribution and permitted use

**Participation boundary:** No customer or end user participates in the experiment.

### Visual direction

Use the student researcher as the center of a small native stakeholder map. Connect the instructor or reviewer, potential practitioner or support team, and public document owner with short role labels. Place the intended-user table beside or below the map.

### Speaker focus

Distinguish intended users of the research output from end customers of a future operational system.

### Suggested time

**45 seconds**

---

## Slide 4 — Research Gap, Objectives, and Questions

### Main message

Previous work provides the pieces for self-improvement, but this project tests them together as an inspectable autonomous loop for cross-case diagnosis.

### On the slide

Group the literature into three streams instead of listing every paper separately:

| Research stream | What it contributes | Remaining gap |
| :--- | :--- | :--- |
| RAG and query generation | External evidence and better matching between user wording and documents | The retrieval corpus normally remains static |
| Reflexion and experiential memory | Language-based lessons can help later attempts without updating model weights | Prior work does not directly test this small support-diagnosis setting |
| Self-correction and RAG evaluation | External feedback and grounding checks improve reliability | An autonomous update can still amplify incorrect memory |

**RQ1:** Can an autonomous feedback loop convert evaluated interactions into grounded collective experience memory without human approval during the loop?

**RQ2:** Does accumulated memory improve diagnostic performance on later unseen cases compared with an otherwise identical static RAG system?

### Speaker focus

Mention representative work rather than every citation: Lewis et al. for RAG, doc2query for query generation, Reflexion and ExpeL for language-based experience, Kamoi et al. for self-correction risks, and RAGAS for automated evaluation.

### Suggested time

**1 minute 20 seconds**

---

## Slide 5 — Autonomous Feedback and Collective Experience Memory

### Main message

The system uses verified outcomes to decide what lesson to create, validates that lesson, and exposes accepted memory only to future batches.

### On the slide

Use the feedback loop as the central visual:

```text
Support case
    ↓
KB + experience retrieval
    ↓
Diagnosis and evaluation
    ↓
Automatic feedback router
    ├── Retrieval gap → grounded query variations
    ├── Reasoning failure → corrective instruction
    └── Invalid or unsupported → quarantine
    ↓
Automatic validation
    ↓
Collective experience memory for later cases
```

Add short definitions beside the loop:

- **Retrieval memory:** alternative customer wording linked to an existing official KB passage
- **Corrective memory:** an evidence-backed rule that distinguishes an earlier wrong diagnosis from the preferred diagnosis
- **Collective:** later cases can retrieve lessons distilled from several earlier interactions; it does not mean raw conversation history

### Validation rules to mention

The candidate must use a valid diagnosis label and evidence ID, contain an exact evidence span from the official KB, and pass schema and duplicate checks. Failed candidates enter quarantine automatically.

### Speaker focus

This is the core contribution and should receive the most explanation. Emphasize that the model does not change its weights. The system improves by changing the external memory available during later retrieval.

### Suggested time

**1 minute 45 seconds**

---

## Slide 6 — Required Data and Data Sources

### Main message

The experiment combines a small attributed official knowledge base with researcher-defined scenario cards and validated synthetic conversations.

### On the slide

**Required data**

- 4–6 official Tuya support or developer pages
- 10–20 short attributed KB passages
- 24 synthetic multi-turn cases in three batches of eight
- Three problem families and six frozen diagnosis labels
- Gold diagnosis, expected evidence IDs, and an exact evidence span for every case
- Complete generation, retrieval, routing, validation, token, and cost metadata

**Data pipeline**

`Official documentation → Attributed KB → Scenario card → Two-agent dialogue → Validation → Frozen case`

**Two isolated generation roles**

- Customer Simulator knows the hidden scenario and reveals only allowed facts.
- Support Interviewer sees only the dialogue and asks neutral diagnostic questions.

**Quality controls**

- Exact evidence span must occur in the cited KB passage.
- Later `source_case_id` links can point only to an earlier batch.
- Remove duplicate transcripts and reject facts outside the scenario card.

### Visual direction

Make the data pipeline the main visual. Show official documentation and the fixed KB in one color, researcher-defined scenario and gold fields in another, and the two isolated AI roles as separate branches that produce the conversation. Keep personal data and live customer sources visibly outside the pipeline.

### Speaker focus

Clarify that the dialogues are AI-generated, while the scenario constraints, gold diagnosis, and official evidence are defined and checked before the experiment. Synthetic data does not mean the model creates its own answer key.

### Suggested time

**1 minute**

---

## Slide 7 — Controlled Experimental Design

### Main message

The experiment isolates the effect of collective memory through a controlled sequential comparison.

### On the slide

**Dataset**

- 24 frozen synthetic conversations
- Three batches of eight cases
- Three problem families: camera offline, viewing or recording failure, and missing motion alerts or event recordings
- Six frozen diagnosis labels grounded in official Tuya documentation
- Customer Simulator and Support Interviewer generate two-to-four-turn conversations from researcher-defined scenario cards

**Comparison**

| Static RAG | Self-Improving RAG |
| :--- | :--- |
| Fixed official KB | Same official KB plus accepted experience memory |
| No memory updates | Memory updates after Batch 1 and Batch 2 |
| Same model, prompts, retrieval settings, cases, and order | Same controls |

**Temporal protocol**

`Batch 1 → Memory Update 1 → Batch 2 → Memory Update 2 → Batch 3`

Memory from a case can only affect a later batch. All scenarios, links, labels, and evidence are frozen before Batch 1.

### Visual direction

Make the three-batch timeline the main visual. Put the static condition above it and the self-improving condition below it so the audience can see that only the memory policy changes.

### Speaker focus

Explain why this design avoids data leakage and why the later cases are unseen variants rather than copies of earlier cases.

### Suggested time

**1 minute 25 seconds**

---

## Slide 8 — Evaluation, Success Criteria, and Safety

### Main message

The evaluation measures both improvement and the risk that autonomous memory introduces new errors.

### On the slide

| Area | Metric | Target or interpretation |
| :--- | :--- | :--- |
| Diagnostic performance | Paired Diagnosis Accuracy by batch | At least one more correct case than static RAG in Batch 3 |
| Repeated mistakes | Repeated Diagnostic Error Rate | At least one fewer repeated error than static RAG |
| Retrieval | Evidence Hit Rate | Correct official evidence appears in the retrieved top-k |
| Memory quality | Acceptance and contamination | Acceptance at least 80%; zero detected contamination |
| Answer quality | RAGAS Faithfulness and Response Relevancy | Secondary signals; Faithfulness must not fall by more than 0.05 in Batch 3 |

Show that every case is classified as **helped**, **harmed**, or **unchanged** by memory. A learning-curve chart will compare both conditions across the three batches.

### Safety points

- Synthetic text only; no personal data, credentials, images, or live streams
- Immutable official KB kept separate from mutable experience memory
- Complete routing, retrieval, validation, quarantine, cost, and token logs
- Negative or flat results remain valid findings

### Speaker focus

Clarify that exact diagnosis labels and expected evidence IDs determine core correctness. RAGAS supports the analysis but does not act as the sole judge.

### Suggested time

**1 minute 35 seconds**

---

## Slide 9 — Feasibility, Work Plan, and Expected Output

### Main message

The project is deliberately constrained to an auditable prototype that can be completed in 30 hours and within a USD 20 API budget.

### On the slide

**Six-week Gantt chart**

| Work package | W1 | W2 | W3 | W4 | W5 | W6 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Protocol and official KB | ● |  |  |  |  |  |
| Dataset and batch design | ● | ● |  |  |  |  |
| Static RAG and evaluation |  |  | ● |  |  |  |
| Autonomous memory loop |  |  |  | ● |  |  |
| Frozen sequential experiment |  |  |  |  | ● |  |
| Analysis, report, and demo |  |  |  |  | ● | ● |
| Reserve for rework | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |

The intentional overlaps are Week 1, where dataset design begins after the protocol is defined, and Week 5, where analysis starts as soon as the frozen experiment produces results. The core implementation remains sequential because the static baseline must work before the memory loop is integrated, and the system must be frozen before the measured experiment begins.

**Constraints**

- 27 planned hours plus 3 reserve hours
- USD 20 API cap, including USD 4 reserved for RAGAS
- Personal computer, OpenAI API, ChromaDB, Python or Jupyter, and structured validation

**Expected output**

- A working autonomous memory loop
- An auditable comparison with static RAG
- A learning curve and analysis of helped and harmed cases

### Visual direction

Use a native horizontal Gantt chart rather than a text-heavy weekly list. Give each work package one thin row, highlight the Week 2 dataset milestone, Week 4 autonomous-loop milestone, and Week 5 experimental milestone, and place the time and budget constraints in a small area below the chart. Avoid writing full task descriptions inside the bars.

Close with the intended contribution:

> The study will determine whether automatically generated, evidence-grounded experience memory improves later diagnosis, has no effect, or creates harmful feedback under controlled conditions.

### Suggested time

**1 minute 10 seconds**

---

## Timing Summary

| Section | Time |
| :--- | ---: |
| Cover | 0:20 |
| Slide 1 — Problem and motivation | 1:00 |
| Slide 2 — Scope and boundaries | 0:55 |
| Slide 3 — Intended users and stakeholders | 0:45 |
| Slide 4 — Research gap and questions | 1:20 |
| Slide 5 — Autonomous feedback loop | 1:45 |
| Slide 6 — Required data and sources | 1:00 |
| Slide 7 — Experimental design | 1:25 |
| Slide 8 — Evaluation and safety | 1:35 |
| Slide 9 — Feasibility and outcome | 1:10 |
| **Planned speaking time** | **11:15** |

## Slide Count Rationale

The expanded structure gives project scope, intended users and stakeholders, and data provenance their own space rather than hiding them inside denser methodology slides. If the presentation must remain strictly under nine minutes, shorten the literature examples and secondary metric explanations rather than removing the new coverage slides.

Do not add a separate glossary slide. Define unfamiliar terms when they first appear, especially collective experience memory, retrieval memory, corrective memory, and RAGAS.

## Content to Keep Out of the Main Slides

- The full list of eight related works and complete APA references
- JSON examples and the complete memory schema
- All six diagnosis-label definitions
- Detailed formulas for every metric
- Full risk register and contingency table
- Complete budget breakdown by development activity
- Product-level claims about customer satisfaction, ticket deflection, or operational savings

These details can remain in the written proposal or in backup slides if questions arise.
