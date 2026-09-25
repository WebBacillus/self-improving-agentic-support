# Project Objectives and Research Questions

## Project Objectives (วัตถุประสงค์ของโครงการ)

All objectives begin with action verbs and follow the **SMART** criteria (Specific, Measurable, Achievable, Relevant, Time-bound):

* **Objective 1 (Engine Development & Corrective Memory):**  
  **To develop** a closed-loop corrective memory engine for 100% autonomous technical support that extracts corrective instructions from low-confidence/failed sessions, achieving a **≥ 35% reduction in repeated diagnostic failure rates** and reducing average interaction length to **≤ 4.0 turns per session** on a 150-scenario enterprise IT support benchmark by **November 14, 2026 (project completion)**.

* **Objective 2 (Synthetic Knowledge Ingestion & Deflection):**  
  **To develop** an automated synthetic Q&A generation pipeline that parses resolved support transcripts into multi-perspective Q&A pairs (simple, compound, conditional), expanding knowledge base coverage to achieve a **zero-shot ticket deflection rate of ≥ 50%** and a **Context Recall of ≥ 0.85** on unhandled customer inquiries by **November 14, 2026 (project completion)**.

* **Objective 3 (Declarative Prompt Optimization):**  
  **To compare** programmatic prompt compilation using DSPy optimizers (MIPROv2 and GEPA) against static hand-crafted system prompts, demonstrating a **≥ 25% reduction in system prompt token length** while increasing factual **Faithfulness to ≥ 0.90** across continuous execution traces by **November 14, 2026 (project completion)**.

* **Objective 4 (Autonomous Evaluation & Guardrails):**  
  **To evaluate** an end-to-end Evaluation-Driven Development (EDD) framework incorporating RAGAS automated metrics and confidence-gated negative rejection, maintaining an **Answer Relevancy score of ≥ 0.85** and capping **factual hallucinations at ≤ 5%** in a 100% autonomous deployment mode by **November 14, 2026 (project completion)**.

---

## Research Questions (คำถามวิจัย)

Each research question directly corresponds to an objective and is designed to be answered through experimental evaluation:

* **RQ1 (Corrective Memory & Error Prevention):**  
  *Does indexing LLM-generated corrective instructions into vector memory significantly reduce the rate of repeated diagnostic errors and average system interaction turns compared to standard multi-turn RAG?*

* **RQ2 (Synthetic Knowledge Base Enrichment):**  
  *How effectively does automated multi-perspective synthetic Q&A generation (simple, compound, conditional) from resolved transcripts improve context recall and zero-shot query deflection on unhandled customer inquiries?*

* **RQ3 (Declarative Prompt Optimization Efficiency):**  
  *How do reflective evolutionary prompt compilers (DSPy MIPROv2 / GEPA) compare against static hand-crafted prompts in terms of prompt token efficiency, factual faithfulness, and resilience to prompt drift?*

* **RQ4 (Autonomous Guardrails & Hallucination Mitigation):**  
  *Can an automated evaluation-driven guardrail framework with confidence-gated negative rejection maintain answer relevancy while capping hallucinations below 5% in a zero-human deployment?*

---

## Mapping Matrix: Objectives, Research Questions, and Metrics (Item 08)

This matrix maps every objective and research question directly to measurable experimental metrics, target thresholds, and evaluation tools:

| Objective # & Focus | Corresponding Research Question | Measurable Metric / Target (Item 08) | Evaluation Tool / Method | Reference Baseline |
| :--- | :--- | :--- | :--- | :--- |
| **Objective 1:**<br>Corrective Memory Engine | **RQ1:** Corrective memory impact on repeat errors & turns | • **Repeat Diagnostic Error Rate:** ≥ 35% reduction<br>• **Average Interaction Length:** ≤ 4.0 turns/session<br>• **Diagnosis Success Rate:** ≥ 75% | Replay-based evaluation on 150 enterprise IT support scenarios | Baseline multi-turn RAG (41.3% success, 8.4 turns) |
| **Objective 2:**<br>Synthetic Knowledge Ingestion | **RQ2:** Synthetic Q&A effect on recall & deflection | • **Zero-Shot Deflection Rate:** ≥ 50%<br>• **Context Recall (RAGAS):** ≥ 0.85<br>• **First-Contact Resolution (FCR):** ≥ 60% | RAGAS automated evaluator & historical ticket log simulation | Content-only retrieval without synthetic Q&A |
| **Objective 3:**<br>DSPy Prompt Optimization | **RQ3:** MIPROv2/GEPA vs. static hand-crafted prompts | • **Faithfulness (RAGAS):** ≥ 0.90<br>• **Prompt Token Reduction:** ≥ 25% shorter prompts<br>• **Factual Consistency Gain:** ≥ 30% | DSPy compiler benchmarking (BootstrapFewShot vs. MIPROv2 vs. GEPA) | Hand-written system prompts |
| **Objective 4:**<br>Autonomous Guardrails & EDD | **RQ4:** EDD guardrail impact on hallucinations | • **Answer Relevancy (RAGAS):** ≥ 0.85<br>• **Hallucination Rate:** ≤ 5% (Context Adherence ≥ 0.95)<br>• **Appropriate Negative Recline:** ≥ 90% | DeepEval / RAGAS LLM-as-a-Judge & hallucination test suite | Ungrounded LLM / naive RAG without confidence gates |
