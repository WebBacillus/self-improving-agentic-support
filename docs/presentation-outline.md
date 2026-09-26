# Presentation Outline

## Recommended Format

- **Total slides:** 7 slides, consisting of 1 cover slide and 6 content slides
- **Presentation time:** approximately 9 minutes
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

## Slide 1 — Problem and Project Scope

### Main message

Conventional RAG can retrieve product documentation, but it does not automatically retain lessons from successful and failed support interactions.

### On the slide

- Smart-camera troubleshooting depends on details spread across a conversation, such as network changes, recording settings, cloud accounts, and notification permissions.
- Different customers can describe the same underlying fault using very different wording.
- A static RAG system may therefore miss the relevant document or repeat an earlier wrong diagnosis.
- The project tests a small offline proof of concept using synthetic Tuya-compatible smart-camera support cases.

### Boundaries shown briefly

- No live customers or camera feeds
- No production deployment or account actions
- No model fine-tuning
- Findings apply only to the selected synthetic benchmark

### Visual direction

Show one simple contrast:

`New support case → Static RAG → Same possible mistake`

Beside it, show a small memory symbol indicating the missing capability. Keep the slide focused on the problem rather than the complete solution.

### Speaker focus

Explain that Tuya smart-camera support provides a bounded experimental domain. The research contribution remains a general memory mechanism, which is why the brand does not appear in the project title.

### Suggested time

**1 minute 10 seconds**

---

## Slide 2 — Research Gap, Objectives, and Questions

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

## Slide 3 — Autonomous Feedback and Collective Experience Memory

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

## Slide 4 — Data and Experimental Design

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

**1 minute 35 seconds**

---

## Slide 5 — Evaluation, Success Criteria, and Safety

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

## Slide 6 — Feasibility, Work Plan, and Expected Output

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
| Slide 1 — Problem and scope | 1:10 |
| Slide 2 — Research gap and questions | 1:20 |
| Slide 3 — Autonomous feedback loop | 1:45 |
| Slide 4 — Experimental design | 1:35 |
| Slide 5 — Evaluation and safety | 1:35 |
| Slide 6 — Feasibility and outcome | 1:10 |
| **Planned speaking time** | **8:55** |

## Optional Expansion to Eight Content Slides

Use this only if the instructor allows more than six content slides or if the presentation time increases. Keep the recommended six-slide structure for a nine-minute talk.

1. Split Slide 2 into **Related Work and Research Gap** and **Objectives and Research Questions**.
2. Split Slide 5 into **Evaluation Metrics** and **Ethics and Responsible AI**.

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
