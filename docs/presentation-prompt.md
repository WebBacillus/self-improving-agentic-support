# Presentation Generation Prompt

Copy everything below this line into a presentation-generation service.

---

Create a professional academic proposal presentation based only on the instructions and content below.

## Presentation Requirements

- Create exactly **10 slides in total: 1 cover slide and 9 content slides**.
- Use a **16:9 widescreen layout**.
- The target speaking time is approximately **11–12 minutes** for the complete version.
- Use English for all slide text.
- Use a clean academic technology style suitable for a university proposal presentation.
- Use a restrained color palette: dark navy or charcoal as the base, blue or cyan for the self-improving system, neutral gray for the static baseline, and muted orange only for risks or quarantine.
- Use one modern sans-serif font family. Keep titles at approximately 32 pt or larger and body text at approximately 20 pt or larger.
- Prefer a flat visual composition with clear hierarchy. Do not use a dashboard layout, repeated UI cards, decorative badges, or dense text boxes.
- Use editable diagrams, tables, and a milestone flow where requested.
- Use simple line icons or abstract technical visuals only when they clarify the content. Do not use product logos or generic customer-service stock-photo collages.
- Keep citations small but readable at the bottom of the relevant slide.
- Do not add an agenda slide, bibliography slide, glossary slide, thank-you slide, or extra section divider.

## Accuracy and Scope Rules

- This is a **proposal**. The experiment has not yet produced results.
- Do not invent experimental scores, charts, customer interviews, user counts, accuracy improvements, cost savings, or customer-satisfaction claims.
- Present all numerical success criteria as **targets**, not achieved results.
- Use Tuya-compatible smart-camera support only as the bounded experimental domain. Do not include Tuya in the project title and do not imply that the proposed method works across all brands or support domains.
- Do not claim that cameras alone are the most purchased smart-home product in Thailand.
- Do not imply that the system replaces human support staff or operates on live customer traffic.
- Gold diagnosis labels and expected evidence IDs determine the two evaluation metrics.
- The language model weights never change. Self-improvement occurs through external collective experience memory.
- Memory created from one batch becomes available only to later batches. Never imply that a case can improve its own score retrospectively.

## Slide 0 — Cover

### Title

**Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG**

### Supporting text

**Project Proposal**

[Student Name]  
[Student ID]  
[Course Name]  
[Presentation Date]

### Layout and visual composition

- Keep the cover minimal with the title occupying most of the visual hierarchy.
- Break the long title naturally across two or three lines without reducing it to a small font.
- Add a subtle abstract visual showing a support conversation connected to a knowledge base and a shared memory layer.
- Do not show the full system architecture on the cover.

### Presenter emphasis

The project asks whether a diagnostic RAG system can automatically learn evidence-grounded lessons from earlier support cases and use them to avoid similar mistakes in later unseen cases.

---

## Slide 1 — Problem and Motivation

### Slide title

**Repeated Diagnostic Errors in Static RAG**

### Main takeaway

Conventional RAG can retrieve product documentation, but it does not automatically retain lessons from earlier successful or failed support interactions.

### Slide content

Use concise statements rather than long paragraphs:

- Smart-camera troubleshooting depends on details distributed across a multi-turn conversation.
- Customers can describe the same fault using different wording and incomplete symptoms.
- Static RAG may miss the correct document or repeat an earlier wrong diagnosis in a similar case.
- This project tests whether an external experience memory can reduce those repeated mistakes.

Add a short scope line:

**Experimental scope:** Six synthetic Tuya-compatible smart-camera cases covering selected connectivity, recording, or motion-event patterns.

Add a concise evidence callout:

**36.32% of Thailand's smart-home revenue in 2024 came from Security & Access Controls, the country's largest product segment.**

Add a small source note and limitation:

**Source:** Grand View Research (2026), using 2024 market data. This statistic covers the full security and access-control segment and does not represent the share of camera purchases.

### Layout and visual composition

- Use a two-part composition.
- On the left, place the main problem statements.
- On the right, show a simple visual sequence: a first support case produces a wrong diagnosis, then a differently worded later case produces the same mistake because no experience is retained.
- Use gray for the static RAG path and a visibly empty memory symbol between the cases.
- Keep the source and limitation as one unobtrusive footer line rather than a large warning box.

### Presenter emphasis

Explain that smart-camera support is the bounded case study. The research contribution is the memory-update mechanism, so the brand does not appear in the general project title.

---

## Slide 2 — Project Scope and Boundaries

### Slide title

**Project Scope and Boundaries**

### Main takeaway

The project deliberately limits the technical experiment so its findings remain feasible and interpretable.

### Scope content

Create a clear boundary between these two groups:

**In scope**

- Synthetic multi-turn smart-camera support cases grounded in official documentation
- Static RAG versus self-improving RAG over the same frozen batches
- Automatic retrieval-memory generation, validation, quarantine, and evaluation

**Out of scope**

- Live users, customer traffic, camera feeds, account actions, or production deployment
- Fine-tuning, prompt optimization, multi-model comparison, or a secondary experiment
- Claims about customer satisfaction, ticket deflection, cost savings, or generalization beyond the selected benchmark

### Layout and visual composition

- Use one clear native boundary diagram with the research experiment inside and excluded production capabilities outside.
- Use blue or cyan for In Scope and neutral gray for Out of Scope.
- Keep the technical intervention, dataset, and evaluation inside the boundary.
- Keep live customers, production actions, business claims, and additional model experiments outside the boundary.

### Presenter emphasis

Explain that the reduced scope makes a controlled offline comparison feasible for the submission.

---

## Slide 3 — Intended Users and Stakeholders

### Slide title

**Intended Users and Stakeholder Roles**

### Main takeaway

The project serves academic and technical users of the research output. Live customers are not participants in the study.

### Intended users of the project output

Use this compact editable table:

| Intended user | Need | Project output |
| :--- | :--- | :--- |
| Student researcher | A feasible and reproducible experiment | Scripts or notebook, frozen data, and results |
| Academic reviewer | Evidence that isolates the memory intervention | Controlled comparison, metrics, and limitations |
| AI or support practitioner | Early evidence about when autonomous memory helps or harms | Audit logs, examples, and documented failure modes |

### Stakeholder roles

Build a simple editable relationship map with the student researcher at the center:

- **Student researcher:** develops, runs, and reports the experiment
- **Course instructor or reviewer:** evaluates rigor, feasibility, and alignment
- **AI or support practitioner:** possible future user of the findings
- **Smart-home support team:** potential beneficiary, not a participant
- **Public document owner:** source-rights holder requiring attribution and permitted use

Add this participation boundary clearly:

**No customer or end user participates in the experiment.**

### Layout and visual composition

- Use approximately half of the slide for the intended-user table and half for the stakeholder map.
- Keep each relationship label short and place it next to its connection.
- Distinguish direct project roles from potential future beneficiaries.
- Do not use a generated raster image because the role labels must remain editable.

### Presenter emphasis

Separate the users of the research output from customers who might interact with a future production system.

---

## Slide 4 — Research Gap and Research Questions

### Slide title

**Research Foundations and Remaining Gap**

### Main takeaway

Prior research provides retrieval, language-based feedback, experiential memory, and automated evaluation, but it does not directly test this complete autonomous loop for cross-case support diagnosis.

### Slide content

Present the literature as three connected research streams:

| Research stream | Contribution | Remaining gap |
| :--- | :--- | :--- |
| RAG and query generation | Retrieve external evidence and reduce mismatch between customer wording and documentation | The knowledge source normally remains static |
| Reflexion and experiential memory | Reuse language-based lessons without updating model weights | Prior work does not directly test this small support-diagnosis setting |
| Self-correction and RAG evaluation | Use external feedback and grounding checks to evaluate outputs | Autonomous updates can still amplify incorrect memory |

Place the two research questions below or beside the literature synthesis:

**RQ1:** Can an autonomous feedback loop turn confirmed retrieval misses into evidence-linked memory using references prepared by a human?

**RQ2:** How does that memory change evidence retrieval and diagnosis on unseen cases compared with Static RAG?

### Layout and visual composition

- Use three horizontal research streams that visually converge on one clearly labeled research gap.
- Place the two research questions in a clean text area below the convergence point.
- Do not create eight separate paper summaries.
- Highlight the phrase **autonomous, evidence-grounded, cross-case learning** as the project gap.

### Citations

Use a small footer:

Lewis et al. (2020); Nogueira et al. (2019); Shinn et al. (2023); Zhao et al. (2024); Kamoi et al. (2024); Es et al. (2024).

### Presenter emphasis

Explain that query generation helps retrieval, experience memory helps reuse lessons, and external evaluation helps control self-correction. The proposed study combines these ideas in one small and inspectable pipeline.

---

## Slide 5 — Autonomous Retrieval-Memory Loop

**Title** — Autonomous Retrieval-Memory Loop

Use an editable flow with two clearly labeled roles. **Researcher before the run** verifies the gold diagnosis, expected passage IDs, and exact supporting text. **Agent after Batch 1** compares each prediction and retrieved passage list with the reference. Only a valid wrong diagnosis with no expected evidence retrieved triggers query-anchor generation.

Show the validator checking required fields, the expected passage ID, an exact KB span, and duplicates. Show accepted anchors entering Batch 2 retrieval and rejected candidates entering quarantine. An anchor links alternate customer wording to the original official passage. Show the fixed official KB separately from editable experience memory. Use muted orange for rejected candidates.

---

## Slide 6 — Required Data and Assumptions

**Title** — Required Data and Evidence Preparation

Show the pipeline as editable shapes.

**Official Tuya documentation → attributed KB passages → researcher-verified case references → freeze both case batches**

Show six short synthetic transcripts. For each case, keep the gold diagnosis, expected passage IDs, and exact supporting spans. Preflight checks that every expected passage and span exists in the fixed KB. Keep the answer key separate from diagnostic input. The same fixed official KB serves both conditions. Use short source citations for the official passages selected for the actual demo.

---

## Slide 7 — Controlled Two-Batch Experiment

**Title** — Static RAG vs Self-Improving RAG

Use two editable lanes sharing the same stages.

- **Batch 1:** three frozen cases. Both lanes use the official KB. Self-improving memory starts empty.
- **Between batches:** only Self-Improving RAG automatically adds validated query anchors from eligible Batch 1 cases.
- **Batch 2:** three unseen cases. Show how the Static RAG lane uses the fixed KB and the Self-Improving RAG lane can also use an anchor to recall an official passage.

State that the transcripts, KB, diagnosis model, prompt, embeddings and passage budget are shared. Show Batch 2 references as evaluation-only.

---

## Slide 8 — Evaluation and Responsible AI

**Title** — Evidence Retrieval and Diagnosis

| Metric | Calculation |
| :--- | :--- |
| Evidence Hit Rate | Cases where an expected official passage reaches the diagnostic model, out of three |
| Diagnosis Accuracy | Cases where the predicted label exactly matches the gold diagnosis, out of three |

Show a paired table structure for Batch 2 with retrieval and diagnosis outcomes for each case. The audit can show eligible misses, accepted anchors, and quarantined anchors. Keep the KB fixed and use synthetic text. Show metric definitions until verified run results are available. Report gains, losses, and ties separately for retrieval and diagnosis.

---

## Slide 9 — Submission Plan and Offline Demo

**Title** — From Technician Reference to Later Retrieval

Show four editable milestones. **Freeze KB and six cases → Run Static RAG → Run the two-batch comparison → Present the offline demo.** Keep the USD 20 API cap in the spoken or supporting material.

The presenter can open with the existing support chat. The offline back-office demo then shows a Batch 1 prediction, the original retrieved passages, the technician's expected passage, the generated anchor, and the validation result. Finish with paired Batch 2 retrieval and diagnosis. Label a hypothetical walkthrough as illustrative.

---

## Final Quality Check

Before returning the deck, verify that:

- The deck contains exactly ten slides.
- The project title does not contain Tuya or another product brand.
- All slide text remains readable without shrinking the body below approximately 20 pt.
- Slide 2 clearly separates In Scope from Out of Scope.
- Slide 3 identifies intended users, stakeholder roles, potential beneficiaries, and non-participating end customers.
- Slide 5 shows the retrieval-miss trigger, anchor validation, and the researcher and agent responsibilities.
- Slide 6 shows that the researcher verifies references in the frozen KB before the run.
- Slide 7 clearly shows that only the self-improving condition receives memory updates.
- Slide 8 separates experimental setup and any verified results.
- Slide 9 shows the offline demo sequence and the paired Batch 2 comparison.
- No fabricated experimental outcome or unsupported market claim appears anywhere in the presentation.
- The complete deck can be presented in approximately 11–12 minutes without reading dense paragraphs from the slides.
