# Work Plan, Expected Outcomes, and References

## Methodology (Process Flow)

$$\text{Deconstruct into Activities} \rightarrow \text{Estimate Time per Task} \rightarrow \text{Sequence \& Identify Parallel Tasks} \rightarrow \text{Define Deliverables (Milestones)}$$

---

## Work Plan Table (October 3, 2026 – November 14, 2026)

| Activity | Timeline / Week | Date Range | Concrete Deliverable & Milestones |
| :--- | :--- | :--- | :--- |
| **Phase 1: Environment Setup & Data Ingestion**<br>• Setup DSPy, RAGAS, pgvector, and LLM API stack.<br>• Clean, redact PII, and ingest enterprise KB articles (~1,000) & DQA IT support logs.<br>• Partition dataset (70/15/15 temporal split). | **Week 1** | Oct 3 – Oct 10 | Cleaned & Partitioned Enterprise Corpus + Baseline Development Environment **(Milestone 1)** |
| **Phase 2: Core Diagnostic RAG Engine (DQA / RAggG)**<br>• Build Hybrid Search (Dense vector + Sparse BM25 + Cross-Encoder reranker).<br>• Implement Conversational Query Rewriting (CQR).<br>• Build persistent diagnostic state tracking ($h_k$) & RAggG root-cause clustering. | **Week 2** | Oct 10 – Oct 17 | Functional Multi-Turn Diagnostic RAG Engine & Initial Baseline Replay Evaluation Results |
| **Phase 3: Closed-Loop Corrective Memory & Synthetic Q&A**<br>• Build post-session self-reflection pass for failed/low-confidence sessions.<br>• Index candidate *corrective instructions* into vector memory.<br>• Implement automated multi-perspective Q&A extraction (simple, compound, conditional). | **Week 3** | Oct 17 – Oct 24 | Working Closed-Loop Self-Improvement Engine & Synthetic KB Enrichment Pipeline **(Milestone 2)** |
| **Phase 4: DSPy Declarative Prompt Optimization & Guardrails**<br>• Connect RAGAS loss metrics (Faithfulness, Relevancy, Recall) to DSPy compilers.<br>• Execute MIPROv2 & GEPA evolutionary prompt optimization runs.<br>• Deploy confidence-gated negative rejection & output adherence guardrails. | **Week 4** | Oct 24 – Oct 31 | Programmatically Compiled DSPy System Prompts & Autonomous Safety Guardrail Suite |
| **Phase 5: Replay Benchmarking, Stress Testing & Evaluation**<br>• Run end-to-end replay evaluation across 150 IT support scenarios.<br>• Measure repeat error reduction (≥ 35%), turn efficiency (≤ 4.0 turns), zero-shot deflection (≥ 50%), and hallucination rates (≤ 5%).<br>• Validate sub-group fairness across query complexity tiers. | **Week 5** | Oct 31 – Nov 7 | Comprehensive Benchmark Evaluation Report & Validated Metric Suite **(Milestone 3)** |
| **Phase 6: Results Synthesis, Final Report & Demonstration**<br>• Synthesize experimental findings and draft comparison matrices.<br>• Finalize project report, clean codebase repository, and prepare system demonstration package. | **Week 6** | Nov 7 – Nov 14 | **Final Deliverable:** Final Project Report, Open-Source Code Repository, and Live System Demonstration **(Milestone 4)** |

---

## Targeted Buffer Time Allocation

* **Buffer Allocation (3 Days in Week 4):** A dedicated 3-day execution buffer is allocated during **Week 4 (DSPy Prompt Optimization & Compilation)**. Prompt compilation using evolutionary algorithms (GEPA/MIPROv2) over multi-turn execution traces represents the highest computational and iteration risk phase.

---

## Risk-Adjusted Contingency Plan

| Potential Risk / Bottleneck | Likelihood & Impact | Actionable Contingency Plan |
| :--- | :--- | :--- |
| **DSPy Optimization Convergence Latency / API Rate Limits** | Medium Likelihood / High Impact | If MIPROv2/GEPA optimization runs hit API rate limits or require excessive rollouts, fall back to **BootstrapFewShotWithRandomSearch** (a faster, lower-cost compiler) on a subset of validation traces to guarantee prompt compilation within schedule. |
| **Low Quality in Synthetic Q&A Generation** | Low Likelihood / Medium Impact | If auto-extracted Q&A pairs fail RAGAS Faithfulness gates (<0.85), apply strict strict-schema JSON validation and enforce a two-stage filter pass before indexing synthetic vectors into the production store. |
| **Retrieval Over-Rejection (Excessive Negative Recline)** | Medium Likelihood / Medium Impact | If confidence-gated negative rejection causes valid queries to be prematurely declined (>10%), dynamically adjust the Cross-Encoder score cutoff from 0.60 down to 0.50 and re-calibrate via validation set grid search. |

---

## Expected Outcomes

The expected achievements of this project are categorized into direct tangible deliverables (**Output**), immediate operational performance improvements (**Outcome**), and long-term enterprise benefits (**Impact**):

* **Output (Direct Deliverables):**
  1. **Functional Prototype System:** A 100% autonomous, closed-loop Agentic RAG engine featuring multi-turn Diagnostic Question Answering (DQA), Conversational Query Rewriting (CQR), and confidence-gated negative rejection.
  2. **Automated Corrective Memory & Synthetic Ingestion Pipelines:** Modules that automatically generate corrective instructions from failed traces and extract multi-perspective Q&A pairs (simple, compound, conditional) from resolved sessions.
  3. **Compiled DSPy Prompt Artifacts:** Programmatically compiled system prompts and few-shot exemplars optimized via MIPROv2 and GEPA evolutionary algorithms.
  4. **Benchmark Evaluation Suite & Curated Datasets:** The 150-scenario enterprise IT support replay benchmark, 250 golden evaluation query-triples, and comprehensive RAGAS execution trace reports.
  5. **Project Documentation & Repository:** Complete technical report, architectural blueprints, PII compliance documentation, and a fully documented, open-source Python 3.12 codebase repository.

* **Outcome (Direct Results & Behavioral Changes):**
  1. **Significant Reduction in Repeat Errors:** A **≥ 35% reduction in repeated diagnostic failure rates** across successive evaluation runs without human intervention.
  2. **Dramatically Improved Interaction Efficiency:** A reduction in average interaction length from **8.4 turns down to ≤ 4.0 turns per session**, cutting customer handle time by over 50%.
  3. **High Zero-Shot Query Deflection:** A **≥ 50% zero-shot deflection rate** on unhandled customer inquiries driven by synthetic knowledge base enrichment.
  4. **Near-Zero Factual Hallucinations:** Maintenance of a factual **Faithfulness score of ≥ 0.90** and capping closed-domain hallucinations at **≤ 5%** through strict context adherence checks.
  5. **Token & Latency Efficiency:** A **≥ 25% contraction in prompt token length** achieved through symbolic DSPy prompt compilation, directly lowering LLM inference costs.

* **Impact (Long-Term Effects):**
  1. **Elimination of the "Fine-Tuning Tax":** Demonstrates that enterprise support systems can dynamically adapt to continuous knowledge drift and new product versions without expensive model fine-tuning or full pre-training.
  2. **Enterprise Scalability Across Departments:** Establishes a domain-agnostic, self-improving RAG architecture that can be seamlessly scaled to HR helpdesks, billing operations, and technical product lines.
  3. **Enhanced Customer Trust & Brand Value:** Eliminates "confident garbage" and contradictory support answers, mitigating customer churn and safeguarding enterprise revenue streams.

---

## References (APA 7th Edition)

1. Kapoor, V., Dundua, M., Ahuja, S., Kordjazi, N., Yortucboylu, E., Padala, V., Ho, D., Whitted, J., & Steinert, R. (2025). *DQA: Diagnostic Question Answering for IT Support*. arXiv preprint arXiv:2501.XXXXX.
2. Gersic, T. (2025). *Closing the loop on RAG: Building a customer-support agent that gets smarter every day*. Enterprise AI Technical Reports.
3. Relevance AI. (2025). *Agentic RAG for customer support: Building self-improving support systems*. Relevance AI Engineering Blog.
4. Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2023). RAGAS: Automated evaluation of retrieval augmented generation. *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics (EACL 2024)*, 150–158.
5. Splunk AI Research. (2026). *How to reduce hallucinations in RAG applications*. Splunk Engineering Insights.
6. Future AGI. (2026). *DSPy optimizers explained in 2026: BootstrapFewShot, MIPROv2, COPRO, and GEPA*. Future AGI Technical Guides.
7. Liu, H., Cao, L., & Li, Y. (2026). *RAG or learning? Understanding the limits of LLM adaptation under continuous knowledge drift in the real world*. arXiv preprint arXiv:2604.05096.
8. Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems (NeurIPS 33)*, 9459–9474.
9. Confident AI. (2025). *RAG evaluation metrics: Assessing answer relevancy, faithfulness, contextual relevancy, and more*. DeepEval Documentation.
10. Khattab, O., Santhanam, K., Li, X. L., Hall, D., Potts, C., & Zaharia, M. (2022). *Demonstrate-Search-Predict: Composing retrieval and language models for knowledge-intensive NLP*. arXiv preprint arXiv:2212.14024.
11. Personal Data Protection Act, B.E. 2562. (2019). *Royal Thai Government Gazette*.
