# AI Application Approach and System Development Framework

## 6.1 Selected AI Task Type & Model Selection Rationale (01 & 02)

### AI Task Type

This project falls under **Generative AI, Multi-Turn Natural Language Processing (NLP), and Agentic Decision-Making**. The system processes unstructured, ambiguous customer support inquiries, executes multi-hop reasoning, and autonomously generates grounded troubleshooting responses.

### Model & Infrastructure Stack

1. **Cognitive Foundation LLM (Generative Reasoner):**  
   * **Selected Model:** **GPT-4o** / **Claude 3.5 Sonnet**.  
   * **Rationale:** Chosen for superior multi-hop reasoning, instruction-following precision, and zero-shot structured output (JSON) generation necessary for multi-turn diagnostic state tracking. Large foundation models excel as reasoning engines when decoupled from static knowledge storage.
2. **Retrieval & Reranking Infrastructure:**  
   * **Vector Embedding & Sparse Search:** **OpenAI `text-embedding-3-large`** / **BGE-M3** paired with **Sparse BM25 (Hybrid Search)**.  
   * **Cross-Encoder Reranker:** **Cohere Rerank** / **Teacher-Distilled Cross-Encoder**.  
   * **Rationale:** Pure vector search frequently misses exact part numbers or error codes. Combining dense semantic vectors with sparse BM25 keyword search elevates retrieval recall, while a cross-encoder reranker filters topically adjacent noise, reducing hallucinations by feeding dense context into the LLM.
3. **Programmatic Prompt Optimization Engine:**  
   * **Selected Framework:** **DSPy** (Stanford's declarative prompt compiler) utilizing **MIPROv2** (Multiprompt Instruction PRoposal Optimizer) and **GEPA** (Genetic-Pareto Reflection) optimizers.  
   * **Rationale:** Manual prompt engineering is fragile, model-dependent, and prone to instruction bloat. DSPy treats system prompts and few-shot exemplars as learnable parameters, algorithmically re-compiling them against **RAGAS loss metrics**. Declarative optimization yields **38% higher factual consistency** and **28% shorter, token-efficient system prompts**.

### Two-Tier Baseline Comparison

To rigorously evaluate performance gains, the proposed system is benchmarked against two distinct baselines:

* **Baseline (a) Current Enterprise Standard (Human Benchmark):** Unassisted Human Support Agents & Static Knowledge Base Search. This baseline suffers from context-switching overhead (switching applications 25 times/day) and long onboarding ramp-up times (3.2 months).
* **Baseline (b) Naive / Standard Multi-Turn RAG:** A stateless, single-pass vector RAG pipeline with static, hand-written system prompts. Standard multi-turn RAG lacks explicit diagnostic state tracking, achieves an end-to-end task success rate of **only 41.3%**, requires an average of **8.4 turns**, and cannot learn from diagnostic failures.

---

## 6.2 System Architecture Diagram & Data Flow (03)

```text
 [Input: Customer Inquiry]
            │
            ▼
 [Processing: Turn-by-Turn Intent Classification & Multi-Hop Query Decomposition]
            │
            ▼
 [Model / Engine Layer]
   ├── (A) State-Aware Diagnostic Planner (DQA / RAggG Root-Cause Clusters)
   ├── (B) Hybrid Retrieval (Dense Vector Embeddings + Sparse BM25 + Reranker)
   └── (C) LLM Response Synthesizer & Guardrail Verification (Confidence Gate)
            │
            ▼
 [Output: Grounded Answer with Inline Citations] ──► [User Interface]
            │
            ▼
 [100% Autonomous Closed-Loop Self-Improvement Engine]
   ├── [Success (CSAT ≥ 4/5)] ──► Auto Synthetic Q&A Ingestion (Simple, Compound, Conditional)
   └── [Failure / Low Confidence] ──► Self-Reflection ──► Corrective Memory & DSPy Compilation (MIPROv2/GEPA)
```

### End-to-End Data Flow Path

1. **Input Stage:** The customer submits a multi-turn, unstructured troubleshooting inquiry via the chat interface.
2. **Pre-Processing Stage:**  
   * **Intent Classification:** Classifies the query every turn into *Answerable* (KB search), *Actionable* (API call), or *Escalation*.
   * **Conversational Query Rewriting (CQR) & Decomposition:** Converts vague follow-ups (e.g., *"it's still broken"*) into standalone, search-optimized sub-queries using dialogue history and current diagnostic context.
3. **Model & Engine Execution Layer:**  
   * **Diagnostic State Update (DQA / RAggG):** Aggregates retrieved historical tickets into root-cause clusters and recomputes hypothesis weights ($h_k$).
   * **Hybrid Retrieval & Reranking:** Searches dense vector stores and sparse BM25 indices simultaneously. The cross-encoder reorders candidates, selecting the top 3–5 dense chunks.
   * **Grounded Generation & Guardrail Verification:** The LLM generates a response strictly conditioned on retrieved context. An output guardrail verifies **Context Adherence** and confidence scores before returning the output.
4. **Output Stage:** The system delivers a grounded answer containing inline citations to official KB articles.
5. **100% Autonomous Closed-Loop Feedback Engine:**  
   * **Synthetic Q&A Generation (On Success):** Upon session resolution, the system extracts the solution and synthesizes simple, compound, and conditional Q&A pairs to enrich the knowledge base for zero-shot deflection.
   * **Corrective Memory Injection (On Failure):** If an interaction hits low confidence or fails, an automated self-reflection pass generates a *corrective instruction* (e.g., *"When error X is present under condition Y, do not assume Z"*), indexing it into vector memory.
   * **DSPy Prompt Compilation:** Accumulated execution traces are evaluated using **RAGAS metrics** (Faithfulness, Answer Relevancy, Context Recall). The **MIPROv2 / GEPA optimizers** algorithmically re-compile prompt signatures to continuously eliminate recurring errors.

---

## 6.3 Development Methodology & Lifecycle Framework (04)

The project follows the **CRISP-ML(Q)** (Cross-Industry Standard Process for Machine Learning with Quality Assurance) framework, executed across **six one-week Agile sprints from October 3 to November 14, 2026**, aligned with the work plan in Section 10:

```text
[Week 1: Data & Setup] → [Week 2: Diagnostic RAG] → [Week 3: Closed-Loop Memory]
                                                           │
                                                           ▼
[Week 6: Report & Demo] ← [Week 5: Benchmarking] ← [Week 4: DSPy & Guardrails]
```

* **Week 1 (October 3–10): Environment Setup & Data Ingestion.** Set up the development stack, redact PII, ingest enterprise documentation, establish chunking boundaries, partition the data, and curate the 150-scenario benchmark.
* **Week 2 (October 10–17): Core Diagnostic RAG Engine.** Configure hybrid search with BM25 and cross-encoder reranking, implement conversational query rewriting and persistent diagnostic state tracking ($h_k$), and run baseline replay evaluations.
* **Week 3 (October 17–24): Closed-Loop Corrective Memory & Synthetic Q&A.** Develop automated post-session self-reflection, corrective instruction indexing, and synthetic multi-perspective Q&A extraction.
* **Week 4 (October 24–31): DSPy Optimization & Guardrails.** Connect RAGAS metrics to MIPROv2 and GEPA, compile prompts, and implement confidence-gated rejection and output adherence checks. Include the three-day compilation buffer specified in the work plan.
* **Week 5 (October 31–November 7): Replay Benchmarking & Evaluation.** Evaluate all 150 IT support scenarios, measure objective targets, stress-test the system, and validate fairness across query complexity tiers.
* **Week 6 (November 7–14): Results Synthesis, Final Report & Demonstration.** Consolidate findings, finalize the project report and repository, and prepare the final system demonstration by **November 14, 2026**.
