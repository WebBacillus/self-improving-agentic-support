Project Title: Self-Improving Agentic Support: Autonomous Planning and Diagnostic RAG for Enterprise Customer Service

# **Background**

Enterprise customer support operations are undergoing a structural transition from static, rule-based decision trees to dynamic Retrieval-Augmented Generation (RAG) architectures. Traditional Large Language Models (LLMs) rely solely on static parametric memory acquired during pre-training, rendering them vulnerable to factual hallucinations, knowledge cutoff limitations, and an inability to query private enterprise repositories. RAG addresses this by decoupling reasoning from static knowledge storage, positioning the LLM as a cognitive synthesis engine while an external, authoritative knowledge base serves as a real-time memory layer.

In enterprise contact centers, handling tens of thousands of monthly support requests across complex product catalogs presents immense operational strain. Industry data indicates that follow-up interactions, reopened tickets, and repeat contacts account for **25% to 35% of total support volume**, burning substantial operational expenditure on questions previously answered. Furthermore, global estimates indicate that poor customer experiences put **\$3.7 trillion in revenue at risk annually**. 

While basic "retrieve-then-generate" RAG pipelines improve factual grounding over unaugmented LLMs, they operate linearly and passively—fetching a single set of vector chunks and attempting a single-pass response. To overcome the rigid boundaries of basic RAG, **Agentic RAG** introduces an autonomous control layer. The LLM acts as an active agent capable of turn-by-turn intent classification, multi-hop query decomposition, dynamic API tool execution, and iterative self-reflection.

---

# **Problem Significance & Production Challenges**

**1. The Financial and Operational Drag of Support Stagnation**
Follow-up questions, reopened tickets, and repeat customer contacts represent a massive, hidden operational drain on enterprise contact centers. Industry surveys consistently show that repeat interactions account for **25% to 35% of total monthly support volume**. Every repeat contact consumes secondary handle time, burns support resources, and measurably erodes customer trust. On a global scale, poor customer experiences put an estimated **\$3.7 trillion in revenue at risk annually**. 

Standard "retrieve-then-generate" RAG architectures fail to solve this problem because they operate statelessly and linearly—retrieving context once and generating a response once without operational memory. When a static system gives a vague, inaccurate, or incomplete answer, the customer is forced back into the queue. Because the system possesses no memory of past failure modes, the next customer asking the same question receives the **exact same flawed response**, creating a continuous cycle of avoidable ticket volume.

**2. Production Decay and the 73% Deployment Failure Rate**
Deploying RAG in real-world enterprise environments exposes a stark gap between prototype demos and production realities. Empirical data indicates that **up to 73% of production RAG implementations fail or degrade after initial launch**.

* **Knowledge Drift & Static Corpus Stagnation:** Enterprise documentation, policies, and software specifications evolve continuously. Basic RAG pipelines lack automated mechanisms for continuous knowledge updates, causing retrieval indices to become stale. A chunk drawn from a document deprecated months prior will still retrieve with high similarity scores, allowing the LLM to generate plausible but completely wrong answers.
* **The "Fine-Tuning Tax" Bottleneck:** Attempting to update model knowledge via continual pre-training or fine-tuning is computationally expensive, risks catastrophic forgetting, and locks the system into specific model weights. When new foundation models land, fine-tuned setups require costly re-validation projects. Enterprise systems require a way to "teach without training"—refining context, retrieval parameters, and prompt instructions dynamically without modifying model weights.

**3. The "Silent Failure" Ceiling in 100% Autonomous Systems**
Operating a support system as **100% fully autonomous** (zero human-in-the-loop review) exposes critical architectural vulnerabilities that cannot be solved by prompt engineering alone:

* **Silent Retrieval Failures & "Confident Garbage":** Large language models are highly adept at sounding authoritative even when provided with irrelevant or garbage context. When retrieval fetches topically adjacent but factually incomplete chunks, the LLM fills in the gaps, leading to hallucinations in **up to 40% of responses** in poorly evaluated RAG pipelines.
* **Architectural vs. Prompting Failures:** Hallucinations in RAG are fundamentally plumbing problems (retrieval gaps, noisy context windows, or improper reranking) rather than model reasoning flaws. Reaching for stricter system prompts fails because prompt engineering cannot fix an underlying retrieval breakdown.

**4. The Missing Closed-Loop Feedback Infrastructure**
Current production deployments lack the automated feedback mechanisms required for continuous self-improvement:

1. **Uncaptured Resolution Knowledge:** When complex support cases are successfully resolved, the resolution steps remain trapped in unstructured conversation logs. Systems lack automated pipelines to extract these resolutions and synthesize multi-perspective Q&A pairs (simple, compound, conditional) to enrich the knowledge base for future zero-shot deflection.
2. **Absence of Corrective Context Memory:** When a diagnostic search fails or hits low confidence, static architectures drop the session. Without an automated self-reflection loop that writes *corrective instructions* (e.g., *"When condition X occurs, do not assume Y"*) back into vector memory, the system repeats identical diagnostic mistakes.
3. **Prompt Fragility & Instruction Drift:** Hand-crafted prompts suffer from instruction bloat and degrade as user query distributions shift. Without declarative prompt compilation (using optimizers like MIPROv2 or GEPA coupled with RAGAS evaluation metrics), autonomous agents cannot algorithmically re-tune their system prompts against real execution traces. Declarative compilation has been shown to yield **38% higher factual consistency** while producing shorter, token-efficient system prompts.

---

# Project Objectives and Research Questions

### ** Project Objectives (วัตถุประสงค์ของโครงการ)**

All objectives begin with action verbs and follow the **SMART** criteria (Specific, Measurable, Achievable, Relevant, Time-bound):

* **Objective 1 (Engine Development & Corrective Memory):**  
  **To develop** a closed-loop corrective memory engine for 100% autonomous technical support that extracts corrective instructions from low-confidence/failed sessions, achieving a **\\(\ge 35\%\\) reduction in repeated diagnostic failure rates** and reducing average interaction length to **\\(\le 4.0\\) turns per session** on a 150-scenario enterprise IT support benchmark by **November 14, 2026 (project completion)**.

* **Objective 2 (Synthetic Knowledge Ingestion & Deflection):**  
  **To develop** an automated synthetic Q&A generation pipeline that parses resolved support transcripts into multi-perspective Q&A pairs (simple, compound, conditional), expanding knowledge base coverage to achieve a **zero-shot ticket deflection rate of \\(\ge 50\%\\)** and a **Context Recall of \\(\ge 0.85\\)** on unhandled customer inquiries by **November 14, 2026 (project completion)**.

* **Objective 3 (Declarative Prompt Optimization):**  
  **To compare** programmatic prompt compilation using DSPy optimizers (MIPROv2 and GEPA) against static hand-crafted system prompts, demonstrating a **\\(\ge 25\%\\) reduction in system prompt token length** while increasing factual **Faithfulness to \\(\ge 0.90\\)** across continuous execution traces by **November 14, 2026 (project completion)**.

* **Objective 4 (Autonomous Evaluation & Guardrails):**  
  **To evaluate** an end-to-end Evaluation-Driven Development (EDD) framework incorporating RAGAS automated metrics and confidence-gated negative rejection, maintaining an **Answer Relevancy score of \\(\ge 0.85\\)** and capping **factual hallucinations at \\(\le 5\%\\)** in a 100% autonomous deployment mode by **November 14, 2026 (project completion)**.

---

### ** Research Questions (คำถามวิจัย)**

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

### **Mapping Matrix: Objectives, Research Questions, and Metrics (Item 08)**

This matrix maps every objective and research question directly to measurable experimental metrics, target thresholds, and evaluation tools:

| Objective # & Focus | Corresponding Research Question | Measurable Metric / Target (Item 08) | Evaluation Tool / Method | Reference Baseline |
| :--- | :--- | :--- | :--- | :--- |
| **Objective 1:**<br>Corrective Memory Engine | **RQ1:** Corrective memory impact on repeat errors & turns | • **Repeat Diagnostic Error Rate:** \\(\ge 35\%\\) reduction<br>• **Average Interaction Length:** \\(\le 4.0\\) turns/session<br>• **Diagnosis Success Rate:** \\(\ge 75\%\\) | Replay-based evaluation on 150 enterprise IT support scenarios | Baseline multi-turn RAG (41.3% success, 8.4 turns) |
| **Objective 2:**<br>Synthetic Knowledge Ingestion | **RQ2:** Synthetic Q&A effect on recall & deflection | • **Zero-Shot Deflection Rate:** \\(\ge 50\%\\)<br>• **Context Recall (RAGAS):** \\(\ge 0.85\\)<br>• **First-Contact Resolution (FCR):** \\(\ge 60\%\\) | RAGAS automated evaluator & historical ticket log simulation | Content-only retrieval without synthetic Q&A |
| **Objective 3:**<br>DSPy Prompt Optimization | **RQ3:** MIPROv2/GEPA vs. static hand-crafted prompts | • **Faithfulness (RAGAS):** \\(\ge 0.90\\)<br>• **Prompt Token Reduction:** \\(\ge 25\%\\) shorter prompts<br>• **Factual Consistency Gain:** \\(\ge 30\%\\) | DSPy compiler benchmarking (BootstrapFewShot vs. MIPROv2 vs. GEPA) | Hand-written system prompts |
| **Objective 4:**<br>Autonomous Guardrails & EDD | **RQ4:** EDD guardrail impact on hallucinations | • **Answer Relevancy (RAGAS):** \\(\ge 0.85\\)<br>• **Hallucination Rate:** \\(\le 5\%\\) (Context Adherence \\(\ge 0.95\\))<br>• **Appropriate Negative Recline:** \\(\ge 90\%\\) | DeepEval / RAGAS LLM-as-a-Judge & hallucination test suite | Ungrounded LLM / naive RAG without confidence gates |

---

# Scope, Users, Stakeholders
---

### **1. In Scope vs. Out of Scope (01)**

To prevent scope creep and ensure focus on the core objective of **100% autonomous self-improvement**, the project boundaries are defined as follows:

#### **In Scope:**
* **100% Autonomous Closed-Loop Runtime Pipeline:** Multi-turn conversational handling with turn-by-turn intent classification, multi-hop query decomposition, hybrid retrieval (dense vectors + sparse BM25), and confidence-gated negative rejection.
* **Automated Corrective Memory Engine:** A post-session self-reflection pass that analyzes failed or low-confidence interactions, synthesizes candidate *corrective instructions*, and indexes them into vector memory to prevent repeating identical diagnostic trajectories.
* **Synthetic Q&A Knowledge Base Enrichment:** Automated extraction of resolutions from successfully resolved support transcripts, converting them into multi-perspective Q&A pairs (simple, compound, conditional) to enrich knowledge base coverage for zero-shot deflection.
* **Declarative Prompt Optimization (DSPy):** Programmatic compilation of prompt signatures and few-shot exemplars using evolutionary and Bayesian compilers (**MIPROv2** and **GEPA**) driven by continuous execution traces.
* **Evaluation-Driven Development (EDD) & Benchmarking:** Continuous automated evaluation using **RAGAS** metrics (Faithfulness, Answer Relevancy, Context Precision, Context Recall) across **150 anonymized enterprise IT support scenarios** using a replay-based diagnostic protocol.

#### **Out of Scope:**
* **Human-in-the-Loop (HITL) Runtime Review:** Manual agent intervention, human-in-the-loop review queues, or human annotation during runtime execution (system operates 100% autonomously).
* **Model Parameter Fine-Tuning:** Continual pre-training or full parameter updating of the base LLM weights, adhering strictly to a "teaching without training" paradigm.
* **Custom Helpdesk UI / Mobile App Development:** Building proprietary end-user frontend widgets (evaluation and execution occur via standardized API endpoints and diagnostic evaluation harnesses).
* **Multi-Modal Physical Hardware / Voice Channels:** Processing physical images, video streams, or telephony voice feeds (focus is strictly bounded to multi-turn text/chat troubleshooting logs).

---

### **2. Primary Users and Their Needs (02)**

| User Category | Who Operates / Interacts | Usage Scenario & Timing | Required Output / Capabilities Needed |
| :--- | :--- | :--- | :--- |
| **Primary End Users** *(Inquirers)* | Enterprise employees and customers facing technical/IT issues. | Submitting multi-turn troubleshooting inquiries 24/7 via text/chat interface. | • Multi-turn diagnostic troubleshooting without repetitive questions.<br>• Fully grounded answers with inline citations to official KB articles.<br>• Zero false promises or hallucinated troubleshooting steps. |
| **System Operators** *(AI & Automation Lead)* | Enterprise AI Engineers, MLOps, and Support Automation Lead. | Monitoring production traces, deploying prompt updates, and analyzing system drift. | • Programmatic evaluation dashboards (RAGAS / Langfuse execution traces).<br>• Automated DSPy prompt compilation logs and performance metrics.<br>• Automated Knowledge Gap Reports identifying missing documentation topics. |

---

### **3. Stakeholder Map (03)**

```
             ┌──────────────────────────────────────────────┐
             │       CIO / VP of Enterprise AI              │
             │   (Decision Maker: Security, Compliance, ROI)│
             └──────────────────────┬───────────────────────┘
                                    │
         ┌──────────────────────────┼──────────────────────────┐
         ▼                          ▼                          ▼
[Support & IT Service Desk]  [Knowledge Base Owners]  [AI & MLOps Engineering]
 (Primary Beneficiaries)      (Impacted Operations)    (System Developers)
  • Deflection Rate           • Knowledge Gap Reports   • DSPy / RAGAS Engine
  • First-Contact Resolution  • Automated Q&A Ingestion • Closed-Loop Memory
```

* **Primary Beneficiaries (Customer Support & IT Service Desk Leadership):**  
  Benefits from reduced repeat contacts (which currently account for 25%–35% of support volume), lower Average Handle Time (AHT), and higher First-Contact Resolution (FCR).
* **Impacted Operational Teams (Knowledge Management & Documentation Owners):**  
  Receives automated **Knowledge Gap Reports** generated by low-confidence query clusters, allowing them to patch missing documentation directly at the source.
* **Key Decision Makers & Governance (CIO / VP of Enterprise AI & Security):**  
  Evaluates enterprise compliance, PII redaction, source traceability, and cost efficiency (\$0.49–\$0.99 per resolution equivalent).

---

### **4. System Constraints (04)**

* **Time Constraints:** **6-Week Project Duration (October 3–November 14, 2026)** divided into six weekly phases: environment setup and data ingestion; core diagnostic RAG engine; corrective memory and synthetic Q&A; DSPy optimization and guardrails; benchmarking and evaluation; and final report and demonstration.
* **Hardware & Compute Constraints:** 
  * Execution hosted on a single GPU workstation (1x NVIDIA A800 80GB GPU / RTX 4090) for local vector indexing (pgvector / Pinecone) and DSPy prompt compilation runs.
  * Bounded API token budget for foundation LLM calls (e.g., GPT-4o / Claude 3.5 Sonnet) during DSPy compilation and replay evaluations.
* **Data Constraints:**
  * Evaluation restricted to 150 anonymized enterprise IT support scenarios (DQA benchmark) + historical resolved support ticket logs.
  * **Zero live human agent access** during runtime, enforcing a 100% programmatic feedback loop.
* **Technical Skill Set Limitations:** Stack relies on Python 3.12, DSPy framework, RAGAS / DeepEval libraries, LangChain / LangGraph orchestration, and vector databases.

---
# **Related Work and Literature Review**

Recent literature in Retrieval-Augmented Generation (RAG) has expanded from basic single-pass pipelines toward autonomous, self-improving agentic systems. While basic RAG decouples generative reasoning from static knowledge storage to reduce hallucinations, deploying RAG in complex, multi-turn enterprise support environments presents significant technical challenges. Up to 73% of production RAG systems experience operational decay due to knowledge drift, noisy retrieval, and uncorrected error repetition. To contextualize this project, existing research is evaluated across five key architectural domains: multi-turn diagnostic reasoning, reference-free automated evaluation, declarative prompt compilation, temporal knowledge adaptation, and closed-loop feedback systems.

A comparative summary of the most relevant studies across consistent evaluation dimensions is presented in **Table 1**, with the proposed project positioned in the final row.

---

### **Table 1: Systematic Comparison of Related Work**

| Study / Reference | Core Methodology | Dataset / Domain | Key Performance & Results | Limitations for 100% Autonomous Support |
| :--- | :--- | :--- | :--- | :--- |
| **Kapoor et al. (2025)** *(DQA)* | Diagnostic Question Answering (DQA) with Retrieval-Aggregated Generation (RAggG) & persistent state. | 150 enterprise IT support scenarios (replay protocol). | **78.7% success rate** (vs. 41.3% baseline RAG); reduced turns from **8.4 to 3.9**. | Relies on static prompts; lacks a closed-loop compiler or automated corrective instruction injection for continuous self-learning. |
| **Es et al. (2023)** *(RAGAS)* | Reference-free automated evaluation framework measuring Faithfulness, Answer Relevancy, and Context Relevancy. | WikiEval dataset (50 post-cutoff Wikipedia pages) & Amnesty QA. | High correlation with human annotators (**0.95 accuracy** for faithfulness, **0.78** for answer relevancy). | Operates purely as an offline/batch evaluation tool; does not dynamically drive online prompt compilation or real-time corrective memory. |
| **Future AGI / DSPy (2026)** | Declarative prompt compilation algorithms (BootstrapFewShot, MIPROv2, COPRO, GEPA). | Stanford DSPy benchmark tasks & AIME 2025. | **+38% factual consistency**, **28% token reduction**; GEPA achieved **+13% gain** over MIPROv2 with 35x fewer rollouts. | Designed for single-task module optimization; does not natively integrate closed-loop corrective memory from diagnostic execution traces. |
| **Liu et al. (2026)** *(Chronos)* | Time-aware retrieval with Event Evolution Graphs (EEG) to handle continuous knowledge drift. | Dynamic Real-World Event Benchmark (2024–2025; 10 domains). | **73.86% overall accuracy** on GPT-4o (vs. 47.48% for vanilla RAG) under knowledge drift. | Tailored specifically to temporal entity updates; does not address multi-turn customer troubleshooting or closed-loop prompt optimization. |
| **Gersic (2025) & Relevance AI (2025)** | Self-improving RAG combining synthetic Q&A generation from resolved tickets and corrective instruction injection. | Production customer support ticket repositories. | **28.6% faster resolution** times; reduced repeat contacts and lower AHT. | Relies heavily on Human-in-the-Loop (HITL) review and manual ratings to validate corrections; fails in 100% autonomous setups. |
| **This Project** *(Proposed Architecture)* | **100% Autonomous Closed-Loop Agentic RAG** combining DQA diagnostic state tracking, automated corrective memory injection, synthetic Q&A generation, and DSPy prompt compilation (MIPROv2/GEPA) driven by RAGAS metrics. | 150 enterprise IT support troubleshooting scenarios + historical ticket logs. | **Target:** \\(\ge 75\%\\) resolution success, \\(\ge 35\%\\) reduction in repeat diagnostic errors, \\(\ge 50\%\\) zero-shot deflection, \\(\le 4.0\\) turns, **zero human intervention**. | *Directly addresses the research gap by uniting diagnostic multi-turn state tracking, closed-loop prompt compilation, and corrective memory into a fully autonomous, self-improving system.* |

---

### **Detailed Literature Synthesis by Research Stream**

#### **Stream A: Multi-Turn Diagnostic RAG & State Tracking**
Standard multi-turn RAG pipelines process retrieved documents statelessly at each turn, causing conversational drift, repetitive questioning, and context window contamination when handling vague user statements (e.g., *"it's still broken"*). To resolve this, **Kapoor et al. (2025)** introduced **Diagnostic Question Answering (DQA)**, which maintain a persistent diagnostic state tracking candidate root-cause hypotheses (\\(h_k\\)) alongside accumulated evidence. DQA incorporates **Retrieval-Aggregated Generation (RAggG)** to cluster historical support cases by root-cause embeddings rather than processing flat, redundant text chunks. In benchmark evaluations, maintaining an explicit diagnostic state produced a **24.9 percentage point gain** in resolution success over standard RAG while reducing interaction length from 8.4 turns down to 3.9 turns. However, DQA relies on static, hand-written prompts and lacks a closed-loop compilation mechanism to learn from unhandled diagnostic failures.

#### **Stream B: Reference-Free Automated RAG Evaluation**
Evaluating production RAG without ground-truth human annotations led to the development of reference-free evaluation metrics. **Es et al. (2023)** introduced **RAGAS** (Retrieval Augmented Generation Assessment), establishing the core evaluation triad: *Faithfulness* (measuring factual adherence to retrieved context), *Answer Relevancy* (measuring alignment with user intent), and *Context Relevance* (measuring chunk precision). Subsequent frameworks, such as **DeepEval** and **Evaluation-Driven Development (EDD)** paradigms, extended RAGAS metrics to run continuously as deployment gates in CI/CD pipelines. While RAGAS provides robust diagnostic scoring, existing implementations utilize it purely as a passive monitoring tool rather than an active loss signal for closed-loop prompt optimization.

#### **Stream C: Declarative Prompt Optimization via DSPy**
To replace fragile, hand-crafted system prompts, **Khattab et al.** and **Future AGI (2026)** developed declarative prompt compilation using **DSPy**. Instead of manual prompt tuning, DSPy parameterizes instructions and few-shot exemplars, optimizing them algorithmically against objective evaluation metrics. Algorithms such as **MIPROv2** (Bayesian joint search over instructions and demonstrations) and **GEPA** (Genetic-Pareto Reflection, which reflects in natural language on execution trajectories) demonstrate superior performance. GEPA achieves a **13% aggregate gain over MIPROv2** while requiring 35 times fewer rollouts. Compiled prompts deliver up to **38% higher factual consistency** and **28% shorter token lengths**. However, DSPy optimizers are traditionally applied to single-turn modules in offline settings, without ingesting real-time corrective instructions from production diagnostic execution traces.

#### **Stream D: Continuous Knowledge Drift & Temporal Adaptation**
Real-world enterprise environments suffer from continuous knowledge drift as software versions, business policies, and entity attributes evolve. **Liu et al. (2026)** introduced **Chronos**, a time-aware retrieval framework that constructs an *Event Evolution Graph (EEG)* to preserve temporal consistency without model retraining. Chronos significantly outperformed fine-tuning (LoRA) and knowledge editing baselines (ROME, MEMIT, WISE), which suffered from catastrophic forgetting and overwriting effects. While Chronos proves that retrieval-based structures outperform model fine-tuning under knowledge drift, it focuses primarily on temporal fact updates rather than interactive, multi-turn troubleshooting conversations.

#### **Stream E: Closed-Loop Feedback & Corrective Memory**
Moving beyond static pipelines, **Gersic (2025)** and **Relevance AI (2025)** proposed self-improving RAG architectures that capture operational telemetry to refine system context over time. These systems introduce two key self-learning mechanisms: (1) **Automated Q&A Generation**, which parses resolved transcripts into simple, compound, and conditional Q&A pairs to enrich vector coverage, and (2) **Corrective Memory Injection**, which synthesizes natural language instructions from failed sessions (e.g., *"When error X occurs under condition Y, do not assume Z"*) and indexes them into vector memory. However, existing commercial implementations remain dependent on **Human-in-the-Loop (HITL)** review queues and manual user ratings to validate corrections before re-indexing. In a 100% fully autonomous deployment, human review creates an operational bottleneck that halts continuous self-improvement.

---

### **Definition of the Research Gap**

The reviewed literature reveals a critical, unaddressed research gap at the intersection of these five domains:

> **The Research Gap:**  
> Existing RAG architectures either focus on **multi-turn diagnostic state tracking** (e.g., DQA) using static, hand-written prompts, or implement **closed-loop feedback mechanisms** (e.g., Gersic, Relevance AI) that rely heavily on human-in-the-loop review queues to validate system corrections. Furthermore, declarative prompt compilers (e.g., DSPy MIPROv2/GEPA) and reference-free evaluators (e.g., RAGAS) operate primarily as offline development tools rather than integrated, online control mechanisms. **There is currently no unified framework that achieves 100% fully autonomous self-improvement for multi-turn technical troubleshooting by combining persistent diagnostic state tracking, automated corrective memory injection, and declarative prompt compilation without human intervention or model fine-tuning.**

---

### **How This Project Addresses the Research Gap**

This project directly fulfills this unaddressed need by building a **100% Autonomous, Closed-Loop Self-Improving Agentic RAG Architecture** for enterprise technical support:

1. **Eliminating Human-in-the-Loop Bottlenecks:** Replaces manual human review queues with an automated self-reflection engine that evaluates execution traces using **RAGAS** metrics (Faithfulness, Answer Relevancy, Context Recall) and confidence thresholds.
2. **Uniting Diagnostic State Tracking and Corrective Memory:** Integrates **DQA's persistent diagnostic state tracking (\\(h_k\\))** with an **automated Corrective Memory Engine**, ensuring that when a multi-turn troubleshooting path fails, the generated corrective instruction is indexed into vector memory to prevent repeating the identical diagnostic error across future sessions.
3. **Programmatic Prompt Compilation Driven by Telemetry:** Connects production execution traces directly to **DSPy's MIPROv2 and GEPA evolutionary compilers**, automatically re-compiling system prompts and few-shot exemplars to prevent instruction drift and reduce token consumption without fine-tuning base LLM weights.

---

# **AI Application Approach and System Development Framework**

### **6.1 Selected AI Task Type & Model Selection Rationale (01 & 02)**

#### **AI Task Type**
This project falls under **Generative AI, Multi-Turn Natural Language Processing (NLP), and Agentic Decision-Making**. The system processes unstructured, ambiguous customer support inquiries, executes multi-hop reasoning, and autonomously generates grounded troubleshooting responses.

#### **Model & Infrastructure Stack**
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

#### **Two-Tier Baseline Comparison**
To rigorously evaluate performance gains, the proposed system is benchmarked against two distinct baselines:
* **Baseline (a) Current Enterprise Standard (Human Benchmark):** Unassisted Human Support Agents & Static Knowledge Base Search. This baseline suffers from context-switching overhead (switching applications 25 times/day) and long onboarding ramp-up times (3.2 months).
* **Baseline (b) Naive / Standard Multi-Turn RAG:** A stateless, single-pass vector RAG pipeline with static, hand-written system prompts. Standard multi-turn RAG lacks explicit diagnostic state tracking, achieves an end-to-end task success rate of **only 41.3%**, requires an average of **8.4 turns**, and cannot learn from diagnostic failures.

---

### **6.2 System Architecture Diagram & Data Flow (03)**

```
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

#### **End-to-End Data Flow Path**
1. **Input Stage:** The customer submits a multi-turn, unstructured troubleshooting inquiry via the chat interface.
2. **Pre-Processing Stage:**  
   * **Intent Classification:** Classifies the query every turn into *Answerable* (KB search), *Actionable* (API call), or *Escalation*.
   * **Conversational Query Rewriting (CQR) & Decomposition:** Converts vague follow-ups (e.g., *"it's still broken"*) into standalone, search-optimized sub-queries using dialogue history and current diagnostic context.
3. **Model & Engine Execution Layer:**  
   * **Diagnostic State Update (DQA / RAggG):** Aggregates retrieved historical tickets into root-cause clusters and recomputes hypothesis weights (\\(h_k\\)).
   * **Hybrid Retrieval & Reranking:** Searches dense vector stores and sparse BM25 indices simultaneously. The cross-encoder reorders candidates, selecting the top 3–5 dense chunks.
   * **Grounded Generation & Guardrail Verification:** The LLM generates a response strictly conditioned on retrieved context. An output guardrail verifies **Context Adherence** and confidence scores before returning the output.
4. **Output Stage:** The system delivers a grounded answer containing inline citations to official KB articles.
5. **100% Autonomous Closed-Loop Feedback Engine:**  
   * **Synthetic Q&A Generation (On Success):** Upon session resolution, the system extracts the solution and synthesizes simple, compound, and conditional Q&A pairs to enrich the knowledge base for zero-shot deflection.
   * **Corrective Memory Injection (On Failure):** If an interaction hits low confidence or fails, an automated self-reflection pass generates a *corrective instruction* (e.g., *"When error X is present under condition Y, do not assume Z"*), indexing it into vector memory.
   * **DSPy Prompt Compilation:** Accumulated execution traces are evaluated using **RAGAS metrics** (Faithfulness, Answer Relevancy, Context Recall). The **MIPROv2 / GEPA optimizers** algorithmically re-compile prompt signatures to continuously eliminate recurring errors.

---

### **6.3 Development Methodology & Lifecycle Framework (04)**

The project follows the **CRISP-ML(Q)** (Cross-Industry Standard Process for Machine Learning with Quality Assurance) framework, executed across **six one-week Agile sprints from October 3 to November 14, 2026**, aligned with the work plan in Section 10:

```text
[Week 1: Data & Setup] → [Week 2: Diagnostic RAG] → [Week 3: Closed-Loop Memory]
                                                           │
                                                           ▼
[Week 6: Report & Demo] ← [Week 5: Benchmarking] ← [Week 4: DSPy & Guardrails]
```

* **Week 1 (October 3–10): Environment Setup & Data Ingestion.** Set up the development stack, redact PII, ingest enterprise documentation, establish chunking boundaries, partition the data, and curate the 150-scenario benchmark.
* **Week 2 (October 10–17): Core Diagnostic RAG Engine.** Configure hybrid search with BM25 and cross-encoder reranking, implement conversational query rewriting and persistent diagnostic state tracking (\\(h_k\\)), and run baseline replay evaluations.
* **Week 3 (October 17–24): Closed-Loop Corrective Memory & Synthetic Q&A.** Develop automated post-session self-reflection, corrective instruction indexing, and synthetic multi-perspective Q&A extraction.
* **Week 4 (October 24–31): DSPy Optimization & Guardrails.** Connect RAGAS metrics to MIPROv2 and GEPA, compile prompts, and implement confidence-gated rejection and output adherence checks. Include the three-day compilation buffer specified in the work plan.
* **Week 5 (October 31–November 7): Replay Benchmarking & Evaluation.** Evaluate all 150 IT support scenarios, measure objective targets, stress-test the system, and validate fairness across query complexity tiers.
* **Week 6 (November 7–14): Results Synthesis, Final Report & Demonstration.** Consolidate findings, finalize the project report and repository, and prepare the final system demonstration by **November 14, 2026**.

---

# **Required Data and Data Sources**

A production-grade Retrieval-Augmented Generation (RAG) system relies heavily on the quality, freshness, and governance of its underlying data corpus. "Data will be sourced later" is a primary cause of RAG failure in production. This section defines the exact data types, volume estimates, collection methods, splitting ratios, and quality control pipelines required to power our 100% autonomous, self-improving support agent.

---

### **Summary Table: Required Data & Data Sources**

| Dimension | Details & Specifications |
| :--- | :--- |
| **Data Sources** | • Primary Enterprise Knowledge Base (KB) Articles & Product Manuals.<br>• Historical Resolved Support Ticket Repository (Amazon DQA Anonymized Logs).<br>• Closed-Loop Synthetic Repositories (Auto Q&A + Corrective Instructions). |
| **Data Types** | • Unstructured Text: Support articles, troubleshooting manuals, API documentation.<br>• Conversational Text: Multi-turn chat transcripts, customer symptoms, resolution logs.<br>• Structured Synthetic Context: Multi-perspective Q&A pairs & natural language constraints. |
| **Data Quantity** | • **Enterprise Corpus:** ~1,000 KB articles (~50,000 logical chunks).<br>• **Historical Tickets:** ~10,000 anonymized resolved support ticket transcripts.<br>• **Benchmark Replay Dataset:** 150 anonymized enterprise IT support scenarios.<br>• **Eval Goldens:** 250 curated production evaluation queries. |
| **Annotation & Labeling** | • Automated LLM-as-a-Judge annotation using **RAGAS** & **DeepEval**.<br>• Cross-validation by 2 Senior IT Support / AI Engineers for ground-truth verification. |
| **Data Split Ratio** | **70 / 15 / 15** (Train / Validation / Test), **partitioned temporally by ticket timestamp** to prevent data leakage and simulate continuous knowledge drift. |
| **Data Quality & Governance** | • Real-time **PII Redaction** (email, SSN, credit cards, account IDs) for SOC 2 / GDPR compliance.<br>• Deduplication of near-identical support tickets via root-cause embedding clustering.<br>• Removal of unverified, corrupt, or deprecated documentation. |

---

### **Step-by-Step Data Infrastructure Breakdown**

#### **01 | Data Types & Functional Categories**
The architecture operates across four distinct data categories:
1. **Authoritative Knowledge Base Corpus (Inference Retrieval):** Technical documentation, help center articles, hardware/software specifications, and policy libraries.
2. **Historical Case Memory (RAggG Root-Cause Clusters):** Multi-turn support ticket transcripts containing initial user symptom descriptions and verified free-text resolution fields.
3. **Closed-Loop Dynamic Context (Self-Improvement Memory):**
   * *Synthetic Q&A Pairs:* Generated from successfully resolved sessions across three perspectives—*Simple* (single phrase), *Compound* (complex multi-doc context), and *Conditional* (prerequisite constraints).
   * *Corrective Instructions:* Natural language constraints extracted from failed or low-confidence sessions (e.g., *"When error X is present under condition Y, do not assume Z"*).
4. **Gold-Standard Evaluation Dataset (EDD & DSPy Optimization):** Curated query-context-response triples used as the loss signal for DSPy prompt compilers (MIPROv2 / GEPA) and RAGAS benchmark gates.

#### **02 | Data Sources & Access Authorization**
* **Primary Data Sources:**
  * **Enterprise Helpdesk Repository:** Internal product documentation, knowledge base articles, and policy manuals.
  * **DQA IT Support Benchmark (Amazon Research):** 150 anonymized enterprise IT support scenarios spanning hardware, software configuration, access management, and authentication issues.
  * **WikiEval & Amnesty QA Datasets (RAGAS Benchmarks):** Reference-free evaluation corpora used to validate automated evaluator alignment.
* **Permissions & Compliance Authorization:**  
  All ticket logs are sourced from fully anonymized public research repositories or enterprise partners under formal data usage agreements. No live personal data is ingested unencrypted.

#### **03 | Volume Estimation & Annotation Methodology**
* **Corpus & Sample Sizes:**
  * **Knowledge Base Corpus:** ~1,000 documents partitioned into ~50,000 logical, metadata-enriched chunks (carrying title, category, and freshness metadata).
  * **Historical Resolved Tickets:** 10,000 historical support transcripts clustered into ~5 candidate root-cause clusters per diagnostic domain.
  * **Evaluation Suite (Golden Dataset):** 250 representative multi-turn queries covering direct factual lookups, procedural policies, multi-doc synthesis, and edge cases (where the model must decline to answer).
* **Labeling & Annotation Protocol:**
  * **Automated Scoring:** **RAGAS** (Faithfulness, Answer Relevancy, Context Recall) and **DeepEval** metrics run continuously on execution traces using GPT-4o as an LLM judge.
  * **Human Verification:** To prevent evaluator drift, 2 senior support engineers manually audit a random sample of 20 low-confidence traces weekly to verify ground-truth alignment.

#### **04 | Data Splitting & Quality Control Pipeline**

```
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

---


---

# **Key Performance Indicators (KPIs) and Success Metrics**

To ensure rigorous Evaluation-Driven Development (EDD), every project objective is directly tied to measurable technical, operational, and business metrics. Evaluating Generative AI and RAG pipelines solely on raw accuracy is deceptive—an LLM can sound authoritative while generating ungrounded facts or misinterpreting incomplete context. Therefore, our success framework decouples **retriever quality**, **generator faithfulness**, and **multi-turn interaction efficiency** to evaluate the 100% autonomous system end-to-end.

---

### **Table 2: Key Performance Indicators Aligned with Project Objectives**

| Objective | Metric & Target Focus | Baseline | Target Value | Evaluation Method |
| :--- | :--- | :--- | :--- | :--- |
| **Objective 1:**<br>Closed-Loop Corrective Memory Engine | • **Repeat Diagnostic Error Rate**<br>• **Average Interaction Length**<br>• **Diagnosis Success Rate** | Standard Multi-Turn RAG:<br>• **Avg Turns:** 8.4 turns/session<br>• **Success Rate:** 41.3% | • **Repeat Error Rate:** \\(\ge 35\%\\) reduction<br>• **Avg Turns:** \\(\le 4.0\\) turns/session<br>• **Success Rate:** \\(\ge 75\%\\) | Replay evaluation on 150 anonymized enterprise IT support scenarios (DQA benchmark) |
| **Objective 2:**<br>Synthetic Knowledge Base Enrichment | • **Zero-Shot Deflection Rate**<br>• **Context Recall (RAGAS)**<br>• **First-Contact Resolution (FCR)** | Static KB without Auto-Q&A:<br>• **Deflection:** 25%–40%<br>• **Context Recall:** ~0.50 | • **Deflection Rate:** \\(\ge 50\%\\)<br>• **Context Recall:** \\(\ge 0.85\\)<br>• **FCR:** \\(\ge 60\%\\) | RAGAS automated evaluator suite + 1,000 unhandled support ticket log simulation |
| **Objective 3:**<br>Declarative Prompt Optimization (DSPy) | • **Faithfulness (RAGAS)**<br>• **Prompt Token Reduction**<br>• **Factual Consistency Gain** | Static Hand-Crafted Prompts:<br>• **Faithfulness:** ~0.65<br>• **Token Overhead:** Unoptimized | • **Faithfulness:** \\(\ge 0.90\\)<br>• **Token Reduction:** \\(\ge 25\%\\) shorter<br>• **Factual Gain:** \\(\ge 30\%\\) | DSPy compiler benchmarking (MIPROv2 / GEPA) against held-out validation traces |
| **Objective 4:**<br>Autonomous Guardrails & EDD Framework | • **Answer Relevancy (RAGAS)**<br>• **Hallucination / Closed-Domain Error Rate**<br>• **Appropriate Negative Recline** | Ungrounded / Naive RAG:<br>• **Hallucinations:** ~40%<br>• **Answer Relevancy:** ~0.60 | • **Answer Relevancy:** \\(\ge 0.85\\)<br>• **Hallucination Rate:** \\(\le 5\%\\) (Adherence \\(\ge 0.95\\))<br>• **Appropriate Recline:** \\(\ge 90\%\\) | DeepEval / RAGAS LLM-as-a-Judge test suite + 250 Golden Evaluation queries |

---

### **Rationale for Metric Selection**

#### **1. Decoupling Retrieval Quality from Generation Fidelity**
A primary cause of RAG failure in production is treating output quality as a single monolithic score. If a system produces a wrong answer, the breakdown could stem from the retriever fetching irrelevant chunks (*Context Precision/Recall failure*) or the generator ignoring valid context (*Faithfulness/Adherence failure*).
* **Context Recall & Context Precision (Retriever Metrics):** Measure whether all necessary ground-truth facts were retrieved and ranked in the top-3 slots. High context recall prevents the LLM from "filling in the blanks" with parametric assumptions.
* **Faithfulness & Context Adherence (Generator Metrics):** Measure closed-domain hallucination by verifying that every assertion in the response is strictly supported by retrieved context. Evaluating faithfulness independently ensures prompt optimization targets reasoning and grounding rather than retriever noise.

#### **2. Why Faithfulness Over Raw Classification Accuracy**
In enterprise technical support, customer queries represent an imbalanced distribution where routine questions are frequent and complex diagnostic edge cases are rare. Standard classification accuracy can appear deceptively high if an LLM confidently answers routine questions while hallucinating on technical troubleshooting edge cases. Prioritizing **Faithfulness (\\(\ge 0.90\\))** and **Context Adherence (\\(\ge 0.95\\))** ensures near-zero hallucination rates, which is essential for deploying a 100% fully autonomous system without human-in-the-loop safety nets.

#### **3. Measuring Diagnostic Interaction Efficiency (Turns & Repeat Errors)**
Technical support is an iterative diagnostic process. Measuring single-turn deflection alone fails to capture whether a bot engaged in exhausting, repetitive questioning. 
* Tracking **Average Interaction Length (\\(\le 4.0\\) turns)** directly reflects state-aware reasoning efficiency—dramatically cutting handle time compared to standard multi-turn RAG's 8.4 turns.
* Tracking **Repeat Diagnostic Error Rate (\\(\ge 35\%\\) reduction)** measures the efficacy of our **Closed-Loop Corrective Memory Engine**, verifying that generated corrective instructions prevent the agent from repeating identical diagnostic mistakes across independent customer sessions.

---

## **Ethics, Privacy, Safety, and Responsible AI**

#### **Overview & Governance Principle**
Deploying a **100% fully autonomous** AI agent in enterprise customer support requires elevated ethical, safety, and privacy standards. Operating without a human agent in the loop during runtime does not mean operating without control; on the contrary, safety is enforced programmatically through deterministic guardrails, confidence gates, automated PII scrubbing, strict role-based access control (RBAC), and verifiable citation chains.

> **Governance Principle:**  
> The system operates under a **Strict Closed-Domain and Bounded-Execution Paradigm**. The autonomous agent is strictly forbidden from speculating beyond retrieved enterprise context or executing unauthenticated account actions. When uncertainty exceeds established thresholds or when non-compliant context is detected, the engine executes deterministic negative rejection or triggers automated escalation queues.

---

### **Table 3: Multi-Dimensional Risk Assessment and Mitigation Matrix**

| Dimension | Specific Production Risk | Concrete Technical & Operational Mitigation Measure |
| :--- | :--- | :--- |
| **01 \| Privacy** | • PII / PHI leakage in prompt context (credit card numbers, SSNs, passwords).<br>• User session cross-contamination in vector memory. | • **Always-On Built-In PII Redaction:** Real-time regex & Named Entity Recognition (NER) pipeline strips sensitive personal data before embedding or prompting.<br>• **Session Isolation & Anonymization:** Data usage complies with PDPA/GDPR; chat logs are cryptographically anonymized before synthetic indexing. |
| **02 \| Fairness & Bias** | • Performance degradation on colloquial phrasing, regional dialects, or technical literacy variations.<br>• Skewed retrieval favoring high-frequency tickets over rare edge cases. | • **Multi-Perspective Dataset Curation:** Evaluation suites sample across all customer tiers, sentiment ranges, and phrasing variations (simple, compound, conditional).<br>• **Sub-Group Metric Disaggregation:** RAGAS Faithfulness and Answer Relevancy are evaluated and reported separately across customer sub-groups to detect bias. |
| **03 \| Safety & Risk** | • "Confident Garbage" / Silent hallucinations causing wrong technical fixes or policy claims.<br>• Account-takeover vectors via unauthenticated tool calling (e.g., unauthorized password resets). | • **Confidence-Gated Negative Recline:** If retrieval confidence falls below threshold (\\(<0.75\\)) or context adherence fails, the system executes negative rejection.<br>• **Authenticated Scoped Tool Boundaries:** Account actions execute strictly within authenticated user sessions with mandatory natural language confirmation prompts. |
| **04 \| Transparency & Accountability** | • Unverifiable LLM responses and "black-box" diagnostic decisions.<br>• Difficulty auditing why an automated action was executed. | • **Strict Citation Enforcement:** Every factual claim must include an inline citation linking directly to a verified KB article URL or ticket ID.<br>• **Tamper-Evident Diagnostic Audit Logs:** Full recording of Query-Retrieval-State-Generation quadruples and tool execution payloads for post-hoc compliance audits. |
| **05 \| Data Security & Governance** | • Unauthorized access to restricted internal docs or Tier-2 guidance by Tier-1 users or public callers.<br>• Data leakage to 3rd-party LLM providers. | • **Retrieval-Time RBAC:** Role-Based Access Control filters vector store queries so callers only retrieve chunks corresponding to their authorization scope.<br>• **Zero-Retention Provider Agreements:** SOC 2 Type II, ISO 27001, and GDPR compliant LLM APIs with zero data-retraining agreements. |

---

### **Detailed Technical Deep-Dive on Core Pillars**

#### **01 | Privacy & Data Protection (PDPA / GDPR / HIPAA Compliance)**
* **In-Flight PII Redaction:** All user inputs pass through an automated PII shielding layer before hitting the embedding engine or LLM context window. Regex patterns and Named Entity Recognition (NER) models detect and mask credit card numbers, Social Security Numbers, phone numbers, and addresses in real time.
* **Data Anonymization for Self-Improvement:** When resolved interaction transcripts are processed by the **Synthetic Q&A Generation** engine, all customer-specific identifiers are permanently scrubbed. The system extracts only abstract problem-solution relationships, preventing PII from leaking into the vector store.
* **Compliance Standards:** Storage and transmission conform to SOC 2 Type II, ISO 27001, GDPR, and HIPAA standards, featuring AES-256 encryption at rest and TLS 1.3 in transit.

#### **02 | Fairness and Bias Mitigation**
* **Demographic & Dialect Neutrality:** Customer service inquiries vary widely in grammar, slang, and technical literacy. By deploying **Conversational Query Rewriting (CQR)** and **HyDE (Hypothetical Document Embeddings)**, the system normalizes informal customer phrasing into clean semantic representations before vector search, eliminating bias against non-native speakers or colloquial phrasing.
* **Balanced Evaluation Protocols:** Evaluation datasets are explicitly constructed to balance simple FAQs, multi-step technical troubleshooting, and rare long-tail edge cases, ensuring that accuracy gains do not come at the expense of minority customer personas.

#### **03 | Safety, Guardrails, and 100% Autonomous Failure Recovery**
In a 100% autonomous setup where human reps do not review individual chat outputs in real time, safety is guaranteed through a multi-tier guardrail system:
1. **Input Guardrails (Intent & Prompt Injection Screening):** Incoming queries are screened for jailbreak attempts, adversarial prompt injections, and off-topic abuse using specialized guardrail models.
2. **Retrieval-Time Confidence Thresholding:** If top-ranked retrieval scores fall below a calibrated threshold (e.g., Cosine Similarity \\(< 0.75\\) or Cross-Encoder Rerank Score \\(< 0.60\\)), the model declines to answer or asks a targeted clarifying question rather than guessing.
3. **Output Guardrails (Context Adherence Verification):** Generated responses pass through an automated **Faithfulness / Groundedness** check before rendering to the user. If the response contains claims unsupported by retrieved context, the generation is blocked and replaced with a safe, standardized response.
4. **Tool Execution Authentication:** For self-service tools (e.g., password resets, order status tracking), execution requires an active, authenticated user session. The agent presents an explicit natural language confirmation prompt (e.g., *"I am about to issue a password reset link to user@acme.com. Do you confirm?"*) before triggering the API endpoint.

#### **04 | Transparency, Citation Traceability, and Accountability**
* **Inline Verifiable Citations:** Every response generated by the system incorporates mandatory inline citations linking directly to authoritative enterprise documentation URLs or verified ticket IDs. Customers can click any citation to inspect the source material.
* **Explainable Diagnostic State & Audit Logging:** The system logs every step of the diagnostic trajectory into an immutable, tamper-evident audit log. Each log entry records:
  \\[\text{Audit Record} = \langle \text{User Query}, \text{Retrieved Chunks}, \text{Diagnostic State } h_k, \text{Generated Output}, \text{RAGAS Faithfulness Score} \rangle\\]
  This allows enterprise compliance teams to conduct complete post-hoc audits on any automated conversation.

---

# Task Breakdown, Schedule, and Deliverables**

#### **Methodology (Process Flow)**

\\[\text{Deconstruct into Activities} \rightarrow \text{Estimate Time per Task} \rightarrow \text{Sequence \& Identify Parallel Tasks} \rightarrow \text{Define Deliverables (Milestones)}\\]

---

### **10.1 Work Plan Table (October 3, 2026 – November 14, 2026)**

| Activity | Timeline / Week | Date Range | Concrete Deliverable & Milestones |
| :--- | :--- | :--- | :--- |
| **Phase 1: Environment Setup & Data Ingestion**<br>• Setup DSPy, RAGAS, pgvector, and LLM API stack.<br>• Clean, redact PII, and ingest enterprise KB articles (~1,000) & DQA IT support logs.<br>• Partition dataset (70/15/15 temporal split). | **Week 1** | Oct 3 – Oct 10 | Cleaned & Partitioned Enterprise Corpus + Baseline Development Environment **(Milestone 1)** |
| **Phase 2: Core Diagnostic RAG Engine (DQA / RAggG)**<br>• Build Hybrid Search (Dense vector + Sparse BM25 + Cross-Encoder reranker).<br>• Implement Conversational Query Rewriting (CQR).<br>• Build persistent diagnostic state tracking (\\(h_k\\)) & RAggG root-cause clustering. | **Week 2** | Oct 10 – Oct 17 | Functional Multi-Turn Diagnostic RAG Engine & Initial Baseline Replay Evaluation Results |
| **Phase 3: Closed-Loop Corrective Memory & Synthetic Q&A**<br>• Build post-session self-reflection pass for failed/low-confidence sessions.<br>• Index candidate *corrective instructions* into vector memory.<br>• Implement automated multi-perspective Q&A extraction (simple, compound, conditional). | **Week 3** | Oct 17 – Oct 24 | Working Closed-Loop Self-Improvement Engine & Synthetic KB Enrichment Pipeline **(Milestone 2)** |
| **Phase 4: DSPy Declarative Prompt Optimization & Guardrails**<br>• Connect RAGAS loss metrics (Faithfulness, Relevancy, Recall) to DSPy compilers.<br>• Execute MIPROv2 & GEPA evolutionary prompt optimization runs.<br>• Deploy confidence-gated negative rejection & output adherence guardrails. | **Week 4** | Oct 24 – Oct 31 | Programmatically Compiled DSPy System Prompts & Autonomous Safety Guardrail Suite |
| **Phase 5: Replay Benchmarking, Stress Testing & Evaluation**<br>• Run end-to-end replay evaluation across 150 IT support scenarios.<br>• Measure repeat error reduction (\\(\ge 35\%\\)), turn efficiency (\\(\le 4.0\\) turns), zero-shot deflection (\\(\ge 50\%\\)), and hallucination rates (\\(\le 5\%\\)).<br>• Validate sub-group fairness across query complexity tiers. | **Week 5** | Oct 31 – Nov 7 | Comprehensive Benchmark Evaluation Report & Validated Metric Suite **(Milestone 3)** |
| **Phase 6: Results Synthesis, Final Report & Demonstration**<br>• Synthesize experimental findings and draft comparison matrices.<br>• Finalize project report, clean codebase repository, and prepare system demonstration package. | **Week 6** | Nov 7 – Nov 14 | **Final Deliverable:** Final Project Report, Open-Source Code Repository, and Live System Demonstration **(Milestone 4)** |

---

### **10.2 Targeted Buffer Time Allocation**

* **Buffer Allocation (3 Days in Week 4):** A dedicated 3-day execution buffer is allocated during **Week 4 (DSPy Prompt Optimization & Compilation)**. Prompt compilation using evolutionary algorithms (GEPA/MIPROv2) over multi-turn execution traces represents the highest computational and iteration risk phase.

---

### **10.3 Risk-Adjusted Contingency Plan**

| Potential Risk / Bottleneck | Likelihood & Impact | Actionable Contingency Plan |
| :--- | :--- | :--- |
| **DSPy Optimization Convergence Latency / API Rate Limits** | Medium Likelihood / High Impact | If MIPROv2/GEPA optimization runs hit API rate limits or require excessive rollouts, fall back to **BootstrapFewShotWithRandomSearch** (a faster, lower-cost compiler) on a subset of validation traces to guarantee prompt compilation within schedule. |
| **Low Quality in Synthetic Q&A Generation** | Low Likelihood / Medium Impact | If auto-extracted Q&A pairs fail RAGAS Faithfulness gates (\\(<0.85\\)), apply strict strict-schema JSON validation and enforce a two-stage filter pass before indexing synthetic vectors into the production store. |
| **Retrieval Over-Rejection (Excessive Negative Recline)** | Medium Likelihood / Medium Impact | If confidence-gated negative rejection causes valid queries to be prematurely declined (\\(>10\%\\)), dynamically adjust the Cross-Encoder score cutoff from \\(0.60\\) down to \\(0.50\\) and re-calibrate via validation set grid search. |

---

# Expected Outcomes and References


### **10.2 Expected Outcomes**

The expected achievements of this project are categorized into direct tangible deliverables (**Output**), immediate operational performance improvements (**Outcome**), and long-term enterprise benefits (**Impact**):

* **Output (Direct Deliverables):**
  1. **Functional Prototype System:** A 100% autonomous, closed-loop Agentic RAG engine featuring multi-turn Diagnostic Question Answering (DQA), Conversational Query Rewriting (CQR), and confidence-gated negative rejection.
  2. **Automated Corrective Memory & Synthetic Ingestion Pipelines:** Modules that automatically generate corrective instructions from failed traces and extract multi-perspective Q&A pairs (simple, compound, conditional) from resolved sessions.
  3. **Compiled DSPy Prompt Artifacts:** Programmatically compiled system prompts and few-shot exemplars optimized via MIPROv2 and GEPA evolutionary algorithms.
  4. **Benchmark Evaluation Suite & Curated Datasets:** The 150-scenario enterprise IT support replay benchmark, 250 golden evaluation query-triples, and comprehensive RAGAS execution trace reports.
  5. **Project Documentation & Repository:** Complete technical report, architectural blueprints, PII compliance documentation, and a fully documented, open-source Python 3.12 codebase repository.

* **Outcome (Direct Results & Behavioral Changes):**
  1. **Significant Reduction in Repeat Errors:** A **\\(\ge 35\%\\) reduction in repeated diagnostic failure rates** across successive evaluation runs without human intervention.
  2. **Dramatically Improved Interaction Efficiency:** A reduction in average interaction length from **8.4 turns down to \\(\le 4.0\\) turns per session**, cutting customer handle time by over 50%.
  3. **High Zero-Shot Query Deflection:** A **\\(\ge 50\%\\) zero-shot deflection rate** on unhandled customer inquiries driven by synthetic knowledge base enrichment.
  4. **Near-Zero Factual Hallucinations:** Maintenance of a factual **Faithfulness score of \\(\ge 0.90\\)** and capping closed-domain hallucinations at **\\(\le 5\%\\)** through strict context adherence checks.
  5. **Token & Latency Efficiency:** A **\\(\ge 25\%\\) contraction in prompt token length** achieved through symbolic DSPy prompt compilation, directly lowering LLM inference costs.

* **Impact (Long-Term Effects):**
  1. **Elimination of the "Fine-Tuning Tax":** Demonstrates that enterprise support systems can dynamically adapt to continuous knowledge drift and new product versions without expensive model fine-tuning or full pre-training.
  2. **Enterprise Scalability Across Departments:** Establishes a domain-agnostic, self-improving RAG architecture that can be seamlessly scaled to HR helpdesks, billing operations, and technical product lines.
  3. **Enhanced Customer Trust & Brand Value:** Eliminates "confident garbage" and contradictory support answers, mitigating customer churn and safeguarding enterprise revenue streams.

---

### **10.3 References (APA 7th Edition)**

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

---


