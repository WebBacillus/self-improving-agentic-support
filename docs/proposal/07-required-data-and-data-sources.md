# Required Data and Data Sources

A production-grade Retrieval-Augmented Generation (RAG) system relies heavily on the quality, freshness, and governance of its underlying data corpus. "Data will be sourced later" is a primary cause of RAG failure in production. This section defines the exact data types, volume estimates, collection methods, splitting ratios, and quality control pipelines required to power our 100% autonomous, self-improving support agent.

---

## Summary Table: Required Data & Data Sources

| Dimension | Details & Specifications |
| :--- | :--- |
| **Data Sources** | • Primary Enterprise Knowledge Base (KB) Articles & Product Manuals.<br>• Historical Resolved Support Ticket Repository (Amazon DQA Anonymized Logs).<br>• Closed-Loop Synthetic Repositories (Auto Q&A + Corrective Instructions). |
| **Data Types** | • Unstructured Text: Support articles, troubleshooting manuals, API documentation.<br>• Conversational Text: Multi-turn chat transcripts, customer symptoms, resolution logs.<br>• Structured Synthetic Context: Multi-perspective Q&A pairs & natural language constraints. |
| **Data Quantity** | • **Enterprise Corpus:** ~1,000 KB articles (~50,000 logical chunks).<br>• **Historical Tickets:** ~10,000 anonymized resolved support ticket transcripts.<br>• **Benchmark Replay Dataset:** 150 anonymized enterprise IT support scenarios.<br>• **Eval Goldens:** 250 curated production evaluation queries. |
| **Annotation & Labeling** | • Automated LLM-as-a-Judge annotation using **RAGAS** & **DeepEval**.<br>• Cross-validation by 2 Senior IT Support / AI Engineers for ground-truth verification. |
| **Data Split Ratio** | **70 / 15 / 15** (Train / Validation / Test), **partitioned temporally by ticket timestamp** to prevent data leakage and simulate continuous knowledge drift. |
| **Data Quality & Governance** | • Real-time **PII Redaction** (email, SSN, credit cards, account IDs) for SOC 2 / GDPR compliance.<br>• Deduplication of near-identical support tickets via root-cause embedding clustering.<br>• Removal of unverified, corrupt, or deprecated documentation. |

---

## Step-by-Step Data Infrastructure Breakdown

### 01 | Data Types & Functional Categories

The architecture operates across four distinct data categories:

1. **Authoritative Knowledge Base Corpus (Inference Retrieval):** Technical documentation, help center articles, hardware/software specifications, and policy libraries.
2. **Historical Case Memory (RAggG Root-Cause Clusters):** Multi-turn support ticket transcripts containing initial user symptom descriptions and verified free-text resolution fields.
3. **Closed-Loop Dynamic Context (Self-Improvement Memory):**
   * *Synthetic Q&A Pairs:* Generated from successfully resolved sessions across three perspectives—*Simple* (single phrase), *Compound* (complex multi-doc context), and *Conditional* (prerequisite constraints).
   * *Corrective Instructions:* Natural language constraints extracted from failed or low-confidence sessions (e.g., *"When error X is present under condition Y, do not assume Z"*).
4. **Gold-Standard Evaluation Dataset (EDD & DSPy Optimization):** Curated query-context-response triples used as the loss signal for DSPy prompt compilers (MIPROv2 / GEPA) and RAGAS benchmark gates.

### 02 | Data Sources & Access Authorization

* **Primary Data Sources:**
   * **Enterprise Helpdesk Repository:** Internal product documentation, knowledge base articles, and policy manuals.
   * **DQA IT Support Benchmark (Amazon Research):** 150 anonymized enterprise IT support scenarios spanning hardware, software configuration, access management, and authentication issues.
   * **WikiEval & Amnesty QA Datasets (RAGAS Benchmarks):** Reference-free evaluation corpora used to validate automated evaluator alignment.
* **Permissions & Compliance Authorization:**  
  All ticket logs are sourced from fully anonymized public research repositories or enterprise partners under formal data usage agreements. No live personal data is ingested unencrypted.

### 03 | Volume Estimation & Annotation Methodology

* **Corpus & Sample Sizes:**
   * **Knowledge Base Corpus:** ~1,000 documents partitioned into ~50,000 logical, metadata-enriched chunks (carrying title, category, and freshness metadata).
   * **Historical Resolved Tickets:** 10,000 historical support transcripts clustered into ~5 candidate root-cause clusters per diagnostic domain.
   * **Evaluation Suite (Golden Dataset):** 250 representative multi-turn queries covering direct factual lookups, procedural policies, multi-doc synthesis, and edge cases (where the model must decline to answer).
* **Labeling & Annotation Protocol:**
   * **Automated Scoring:** **RAGAS** (Faithfulness, Answer Relevancy, Context Recall) and **DeepEval** metrics run continuously on execution traces using GPT-4o as an LLM judge.
   * **Human Verification:** To prevent evaluator drift, 2 senior support engineers manually audit a random sample of 20 low-confidence traces weekly to verify ground-truth alignment.

### 04 | Data Splitting & Quality Control Pipeline

```text
 [Raw Multi-Source Ingestion]
            │
            ▼
 (1) PII Redaction & Security Filtering (SOC 2 / GDPR)
            │
            ▼
 (2) Data Cleaning (Remove corrupted text / Deduplicate via RAggG)
            │
            ▼
 (3) Logical Boundary Chunking (Sentence-Window / Parent-Child)
            │
            ▼
 (4) Temporal Partitioning (70% Train / 15% Val / 15% Test by Date)
```

* **Methodological Data Splitting (70 / 15 / 15):**  
   * **Train Set (70%):** Historical tickets used by RAggG for initial root-cause clustering and DSPy prompt compiler training.
   * **Validation Set (15%):** Used by DSPy Bayesian search (MIPROv2) and GEPA evolutionary reflection to evaluate candidate prompts during compilation.
   * **Test Set (15%):** Held-out 150 IT support scenarios used strictly for final replay-based benchmarking.
   * **Temporal Partitioning:** Data is split strictly by creation timestamp (e.g., historical logs before cutoff vs. contemporary queries post-cutoff) to prevent data leakage and evaluate performance under continuous knowledge drift.
* **Data Cleaning & Quality Assurance:**
   * **Real-Time PII Shielding:** Built-in PII redaction layer filters credit card numbers, SSNs, personal emails, and account credentials prior to vector indexing.
   * **De-noising & Deduplication:** Removes near-duplicate tickets using sentence-transformer embeddings (`all-mpnet-base-v2`), compressing raw ticket noise into clean root-cause representations.
   * **Stale Document Removal:** Articles older than 12 months without verification metadata are flagged and excluded from high-confidence retrieval to prevent outdated answer generation.
