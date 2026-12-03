# Presentation Outline

## Recommended Format

The final results deck is `presentation/deck.html` in the private evaluation bundle. It has 15 visual-first slides generated from the measured v3 artifacts. The proposal-era slide plan below has been updated to match the v3 protocol.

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
- Automatic retrieval-memory generation, validation, quarantine, and evaluation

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

**RQ1:** Can an autonomous feedback loop turn confirmed retrieval misses into evidence-linked memory using references prepared by a human?

**RQ2:** How does that memory change evidence retrieval and diagnosis on unseen cases compared with Static RAG?

### Speaker focus

Mention representative work rather than every citation: Lewis et al. for RAG, doc2query for query generation, Reflexion and ExpeL for language-based experience, Kamoi et al. for self-correction risks, and RAGAS for automated evaluation.

### Suggested time

**1 minute 20 seconds**

---

## Slide 5 — Autonomous Retrieval-Memory Loop

### On the slide

```text
Before the run: Researcher verifies the gold diagnosis and passage in the fixed KB
After Batch 1:  Compare diagnosis and retrieved IDs with the reference
                └─ All expected evidence missed (any valid diagnosis)
                   → Generate query anchor → Check ID and exact span
                   → Accept for Batch 2 or quarantine with a reason
```

Show one hypothetical anchor linking customer wording about missing event clips to a verified official passage about motion detection. Display the passage ID and the validator's decision.

### Speaker focus

The researcher supplies the reference before the experiment. The agent applies the update automatically. An anchor helps retrieve the original KB passage. The model weights stay fixed.

### Suggested time

**1 minute 45 seconds**

---

## Slide 6 — Required Data and Assumptions

### On the slide

- 271 prepared official Tuya FAQ passages, unchanged. Only approved rows serve as expected evidence.
- 20 validated synthetic transcripts with a gold diagnosis, expected passage IDs, and exact supporting spans.
- All expected passages are present in the frozen KB. Preflight verifies presence and exact spans.
- The answer key is held separately. The diagnostic model sees only the transcript and retrieved passages.
- The reference record, retrieval trace, and memory audit make the demo inspectable.

### Visual direction

Use an editable pipeline from official documentation through technician verification to the frozen KB and the separate case references.

### Suggested time

**1 minute**

---

## Slide 7 — Controlled Two-Batch Experiment

### On the slide

| | Batch 1, eight source cases | Batch 2, eight linked and four control cases |
| :--- | :--- | :--- |
| Static RAG | Official KB | Official KB |
| Self-Improving RAG | Official KB, empty memory | Official KB and accepted retrieval memory |

Show one memory update between the two batches, in the self-improving lane. Both conditions use identical transcripts, models, prompts, embeddings, KB and passage budget. Batch 2 answer keys are reserved for scoring.

### Speaker focus

Freeze both batches before the run. Show how different wording in a related Batch 2 case can reach the same official evidence through an anchor.

### Suggested time

**1 minute 25 seconds**

---

## Slide 8 — Evaluation and Safety

### On the slide

| Metric | What counts as a hit |
| :--- | :--- |
| Evidence Hit@2 (primary) | At least one expected passage reaches the diagnostic model |
| Hit@5, rank, MRR | How far memory moves the expected passage among all 271 |
| Diagnosis Accuracy | The predicted label matches the frozen gold diagnosis |
| Harm | A control case gets worse on Hit@2 or diagnosis with memory |

Report counts with denominators and paired per-case outcomes, with Batch 2 as the main comparison. Show accepted and quarantined anchor counts in the audit. Use synthetic text and keep the official KB fixed. Flat and negative outcomes are valid.

### Speaker focus

Retrieval can improve while diagnosis stays the same. Present only measured results and explain gaps in any incomplete run.

### Suggested time

**1 minute 35 seconds**

---

## Slide 9 — Submission Plan and Offline Demo

### On the slide

Show four milestones in order: freeze evidence and cases, run Static RAG, run the retrieval-memory comparison, and prepare the presentation and demo.

### Visual direction

Use a short editable milestone flow. In the back-office demo, open a Batch 1 case and show the technician's evidence, the retrieval miss, the generated anchor, and the validation result. Then compare evidence and predictions for a related Batch 2 case. If using the existing chat to introduce the problem, use a synthetic example.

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

The expanded structure gives project scope, intended users and stakeholders, and data provenance their own space rather than hiding them inside denser methodology slides. If the presentation must remain strictly under nine minutes, shorten the literature examples and audit details rather than removing the new coverage slides.

Do not add a separate glossary slide. Define unfamiliar terms when they first appear, especially retrieval memory, expected evidence, and retrieval miss.

## Content to Keep Out of the Main Slides

- The full list of eight related works and complete APA references
- JSON examples and the complete memory schema
- The full candidate diagnosis catalog
- Detailed scoring or validator implementation
- Full risk register and contingency table
- Complete budget breakdown by development activity
- Product-level claims about customer satisfaction, ticket deflection, or operational savings

These details can remain in the written proposal or in backup slides if questions arise.
