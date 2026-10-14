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
- Use editable diagrams, tables, and a Gantt chart where requested.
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
- RAGAS is a secondary evaluation signal. Gold diagnosis labels and expected evidence identifiers determine the core task outcome.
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

**Experimental scope:** 24 synthetic Tuya-compatible smart-camera cases covering connectivity, viewing or recording, and motion-alert problems.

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
- Automatic feedback routing, memory generation, validation, quarantine, and evaluation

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

Explain that the limited scope makes a controlled comparison possible within 30 hours and prevents unsupported production claims.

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

**RQ1:** Can an autonomous feedback loop convert evaluated support interactions into grounded collective experience memory without human approval during the loop?

**RQ2:** Does memory accumulated after each batch improve diagnostic performance on successive unseen cases compared with an otherwise identical static RAG system?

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

## Slide 5 — Autonomous Feedback Loop

### Slide title

**Autonomous Feedback and Collective Experience Memory**

### Main takeaway

The system evaluates each completed case, selects the appropriate improvement action, validates the generated lesson, and exposes accepted memory only to future batches.

### Central process diagram

Create one editable left-to-right or top-to-bottom process diagram with the following stages:

1. **Support case**
2. **Official KB and experience retrieval**
3. **Structured diagnosis**
4. **Deterministic scoring and RAGAS evaluation**
5. **Automatic feedback router**
6. **Memory validator**
7. **Collective experience memory for later cases**

From the feedback router, show three routes:

- **Retrieval gap:** expected evidence was not retrieved, so generate grounded query variations linked to the correct official passage.
- **Reasoning failure:** expected evidence was retrieved but the diagnosis was wrong, so generate an evidence-backed corrective instruction.
- **Invalid or unsupported candidate:** send it to quarantine and do not update memory.

### Memory definitions

Place two short definitions near the collective memory component:

- **Retrieval memory:** alternative customer wording linked to an existing official KB passage.
- **Corrective memory:** an evidence-backed rule that distinguishes an earlier wrong diagnosis from the preferred diagnosis.

Add one short definition below them:

**Collective** means that later cases can retrieve lessons distilled from several earlier interactions. It does not mean storing raw conversation history.

### Validation content

Use one concise line near the validator:

**Validation:** schema, diagnosis label, evidence ID, exact evidence span, consistency, and duplicate checks.

### Layout and visual composition

- Make the process diagram the dominant element on the slide.
- Use blue or cyan for accepted improvement paths and muted orange for quarantine.
- Keep the official KB visually separate from the mutable collective experience memory.
- Do not use screenshots, JSON examples, or a dense grid of component cards.

### Presenter emphasis

This slide represents the core project contribution. Emphasize that the model does not retrain itself. The system changes the external evidence and corrective guidance available during later retrieval.

---

## Slide 6 — Required Data and Data Sources

### Slide title

**Required Data and Evidence Pipeline**

### Main takeaway

The experiment combines a small attributed official knowledge base with researcher-defined scenario cards and validated synthetic conversations.

### Required data

Show these planned data components:

| Data component | Planned size or content | Purpose |
| :--- | :--- | :--- |
| Official source pages | 4–6 Tuya support or developer pages | Authoritative basis for evidence and diagnoses |
| Official KB entries | 10–20 short attributed passages | Fixed corpus shared by both conditions |
| Synthetic support cases | 24 cases in 3 batches of 8 | Sequential evaluation benchmark |
| Labels and families | 6 diagnosis labels across 3 problem families | Deterministic scoring and bounded scope |
| Case evidence | Gold diagnosis, expected evidence IDs, and exact evidence span | Outcome, retrieval, and grounding checks |
| Audit metadata | Prompts, model versions, retrieved IDs, routes, validation, tokens, and cost | Reproducibility and inspection |

### Data pipeline

Create an editable pipeline with these stages:

**Official documentation → Attributed KB → Researcher-defined scenario card → Two-agent dialogue → Data-quality validation → Frozen case**

### Two isolated generation roles

- **Customer Simulator:** knows the hidden scenario and reveals only the allowed facts in natural customer language.
- **Support Interviewer:** sees only the conversation, asks one neutral diagnostic question per turn, and cannot see the gold diagnosis.

### Data-quality checks

- Every case has one gold diagnosis and at least one official supporting passage.
- Every gold evidence span must occur exactly in its cited KB passage.
- A later source-case link can point only to an earlier batch.
- Reject invented facts, diagnostic hints from the interviewer, and duplicate transcripts.
- No personal data, customer transcripts, credentials, camera images, or live streams are used.

### Layout and visual composition

- Make the editable data pipeline the dominant visual.
- Place the compact data table above or below the pipeline.
- Show the Customer Simulator and Support Interviewer as two isolated branches that form the conversation.
- Visually distinguish official evidence, researcher-defined fields, AI-generated dialogue, and frozen evaluation data.
- Do not generate the pipeline as a raster image because all stages and labels must remain editable.

### Presenter emphasis

Clarify that AI generates the conversational wording, while the researcher defines and validates the scenario constraints, gold diagnosis, and official evidence before the experiment. The model does not create its own answer key.

---

## Slide 7 — Experimental Design

### Slide title

**Controlled Three-Batch Experiment**

### Main takeaway

The experiment gives both conditions the same model, cases, prompts, and official knowledge base so that the memory policy remains the only experimental difference.

### Dataset content

Show the following facts in a compact strip or short list:

- **24 frozen synthetic cases** divided into **3 batches of 8**
- **2–4 conversation turns** per case
- **3 problem families:** camera offline, viewing or recording failure, and missing motion alerts or event recordings
- **6 frozen diagnosis labels** grounded in official Tuya documentation
- Conversations generated by two isolated roles: **Customer Simulator** and **Support Interviewer**

### Experimental comparison

Create two parallel lanes:

**Static RAG**

- Uses the fixed official KB
- Receives no experience-memory updates

**Self-Improving RAG**

- Starts with the same official KB and empty experience memory
- Adds validated memory after Batch 1 and Batch 2

State once across both lanes:

**Controlled:** same pinned model, prompts, embeddings, retrieval settings, cases, order, and output schema.

### Sequential protocol

Show this timeline prominently:

**Batch 1 → Memory Update 1 → Batch 2 → Memory Update 2 → Batch 3 → Final Analysis**

Add two temporal-control notes:

- All cases, gold labels, pattern links, and evidence are frozen before Batch 1.
- Memory from a batch can affect only later batches and never rescores the batch that created it.

### Layout and visual composition

- Use the parallel experimental lanes as the main visual.
- Align the three batches vertically or horizontally across both conditions.
- Show memory updates only in the self-improving lane.
- Include the dataset facts in a narrow band above the comparison.
- Avoid a large paragraph about the synthetic-data process.

### Presenter emphasis

Explain that later cases use new wording and surface details while retaining predefined links to earlier diagnostic patterns. This allows the study to measure repeated errors without copying the same case.

---

## Slide 8 — Evaluation and Responsible AI

### Slide title

**Success Measures and Safety Controls**

### Main takeaway

The evaluation measures whether memory helps later diagnosis and whether autonomous updates introduce unsupported or harmful knowledge.

### Evaluation content

Use a compact editable table with these rows:

| Evaluation area | Metric | Proposed target or interpretation |
| :--- | :--- | :--- |
| Diagnostic performance | Paired Diagnosis Accuracy by batch | At least one more correct case than static RAG in Batch 3 |
| Repeated mistakes | Repeated Diagnostic Error Rate | At least one fewer repeated-error case than static RAG |
| Retrieval | Evidence Hit Rate | Expected official evidence appears in the retrieved top-k |
| Memory quality | Acceptance and contamination | Acceptance at least 80%; zero detected contamination |
| Answer grounding | RAGAS Faithfulness and Response Relevancy | Secondary signals; final-batch Faithfulness no more than 0.05 below static RAG |

Add this analysis statement:

**Every case will be classified as helped, harmed, or unchanged by memory.**

### Responsible AI and validity controls

Place four concise controls beside or below the table:

- Synthetic text only; no personal data, credentials, camera images, or live streams
- Immutable official KB separated from mutable experience memory
- Complete logs for retrieval, routing, validation, quarantine, tokens, and cost
- Flat or negative performance remains a valid result and will not trigger selective reruns

### Layout and visual composition

- Use approximately two-thirds of the slide for the metric table and one-third for the safety controls.
- Highlight **Diagnosis Accuracy** as the primary metric.
- Visually distinguish core deterministic measures from the RAGAS secondary measures.
- Do not draw a results chart because no experimental results exist yet.

### Presenter emphasis

Clarify that exact diagnosis labels and expected evidence IDs determine task correctness. RAGAS adds a view of answer quality but does not decide whether the diagnosis is correct by itself.

---

## Slide 9 — Feasibility and Work Plan

### Slide title

**Six-Week Implementation Plan**

### Main takeaway

The project limits its scope to an auditable prototype that can be completed in approximately 30 hours with a USD 20 API budget.

### Gantt chart

Create an editable horizontal Gantt chart using this schedule:

| Work package | W1 | W2 | W3 | W4 | W5 | W6 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Protocol and official KB | Active |  |  |  |  |  |
| Dataset and batch design | Active | Active |  |  |  |  |
| Static RAG and evaluation |  |  | Active |  |  |  |
| Autonomous memory loop |  |  |  | Active |  |  |
| Frozen sequential experiment |  |  |  |  | Active |  |
| Analysis, report, and demo |  |  |  |  | Active | Active |
| Reserve for rework | Partial | Partial | Partial | Partial | Partial | Partial |

Mark these milestones clearly:

- **End of W2:** frozen dataset
- **End of W4:** working autonomous loop
- **End of W5:** completed frozen experiment
- **End of W6:** final report and offline demonstration

### Constraints and tools

Place these figures below the Gantt chart:

- **Time:** 27 planned hours plus 3 reserve hours
- **Budget:** USD 20 API cap, including USD 4 reserved for RAGAS
- **Environment:** personal computer, OpenAI API, ChromaDB, Python or Jupyter, and structured validation

### Expected outputs

Add one concise line:

**Outputs:** working autonomous memory loop, auditable static-versus-self-improving comparison, learning curve, and helped-versus-harmed case analysis.

### Closing statement

Use the following sentence as the final takeaway on the slide:

**The study will determine whether automatically generated, evidence-grounded experience memory improves later diagnosis, has no effect, or creates harmful feedback under controlled conditions.**

### Layout and visual composition

- Let the Gantt chart occupy the upper two-thirds of the slide.
- Use one thin row per work package and short labels outside the bars.
- Show intentional overlap in Week 1 between protocol and dataset design, and in Week 5 between the experiment and analysis.
- Place time, budget, tools, and expected outputs in a compact area below the chart.
- Do not use a text-heavy weekly task list in place of the Gantt chart.

### Presenter emphasis

Explain that the main implementation phases remain sequential because the baseline must work before integrating the memory loop, and the complete system must be frozen before the measured experiment begins.

## Final Quality Check

Before returning the deck, verify that:

- The deck contains exactly ten slides.
- The project title does not contain Tuya or another product brand.
- All slide text remains readable without shrinking the body below approximately 20 pt.
- Slide 2 clearly separates In Scope from Out of Scope.
- Slide 3 identifies intended users, stakeholder roles, potential beneficiaries, and non-participating end customers.
- Slide 5 clearly explains both memory types and all three feedback routes.
- Slide 6 identifies the required data, its source, the two isolated AI roles, and the frozen gold evidence.
- Slide 7 clearly shows that only the self-improving condition receives memory updates.
- Slide 8 labels every numerical value as a target rather than a result.
- Slide 9 uses a real Gantt chart and shows the intended overlaps.
- No fabricated experimental outcome or unsupported market claim appears anywhere in the presentation.
- The complete deck can be presented in approximately 11–12 minutes without reading dense paragraphs from the slides.
