# Related Work and Literature Review

Recent literature in Retrieval-Augmented Generation (RAG) has expanded from basic single-pass pipelines toward autonomous, self-improving agentic systems. While basic RAG decouples generative reasoning from static knowledge storage to reduce hallucinations, deploying RAG in complex, multi-turn enterprise support environments presents significant technical challenges. Up to 73% of production RAG systems experience operational decay due to knowledge drift, noisy retrieval, and uncorrected error repetition. To contextualize this project, existing research is evaluated across five key architectural domains: multi-turn diagnostic reasoning, reference-free automated evaluation, declarative prompt compilation, temporal knowledge adaptation, and closed-loop feedback systems.

A comparative summary of the most relevant studies across consistent evaluation dimensions is presented in **Table 1**, with the proposed project positioned in the final row.

---

## Table 1: Systematic Comparison of Related Work

| Study / Reference | Core Methodology | Dataset / Domain | Key Performance & Results | Limitations for 100% Autonomous Support |
| :--- | :--- | :--- | :--- | :--- |
| **Kapoor et al. (2025)** *(DQA)* | Diagnostic Question Answering (DQA) with Retrieval-Aggregated Generation (RAggG) & persistent state. | 150 enterprise IT support scenarios (replay protocol). | **78.7% success rate** (vs. 41.3% baseline RAG); reduced turns from **8.4 to 3.9**. | Relies on static prompts; lacks a closed-loop compiler or automated corrective instruction injection for continuous self-learning. |
| **Es et al. (2023)** *(RAGAS)* | Reference-free automated evaluation framework measuring Faithfulness, Answer Relevancy, and Context Relevancy. | WikiEval dataset (50 post-cutoff Wikipedia pages) & Amnesty QA. | High correlation with human annotators (**0.95 accuracy** for faithfulness, **0.78** for answer relevancy). | Operates purely as an offline/batch evaluation tool; does not dynamically drive online prompt compilation or real-time corrective memory. |
| **Future AGI / DSPy (2026)** | Declarative prompt compilation algorithms (BootstrapFewShot, MIPROv2, COPRO, GEPA). | Stanford DSPy benchmark tasks & AIME 2025. | **+38% factual consistency**, **28% token reduction**; GEPA achieved **+13% gain** over MIPROv2 with 35x fewer rollouts. | Designed for single-task module optimization; does not natively integrate closed-loop corrective memory from diagnostic execution traces. |
| **Liu et al. (2026)** *(Chronos)* | Time-aware retrieval with Event Evolution Graphs (EEG) to handle continuous knowledge drift. | Dynamic Real-World Event Benchmark (2024–2025; 10 domains). | **73.86% overall accuracy** on GPT-4o (vs. 47.48% for vanilla RAG) under knowledge drift. | Tailored specifically to temporal entity updates; does not address multi-turn customer troubleshooting or closed-loop prompt optimization. |
| **Gersic (2025) & Relevance AI (2025)** | Self-improving RAG combining synthetic Q&A generation from resolved tickets and corrective instruction injection. | Production customer support ticket repositories. | **28.6% faster resolution** times; reduced repeat contacts and lower AHT. | Relies heavily on Human-in-the-Loop (HITL) review and manual ratings to validate corrections; fails in 100% autonomous setups. |
| **This Project** *(Proposed Architecture)* | **100% Autonomous Closed-Loop Agentic RAG** combining DQA diagnostic state tracking, automated corrective memory injection, synthetic Q&A generation, and DSPy prompt compilation (MIPROv2/GEPA) driven by RAGAS metrics. | 150 enterprise IT support troubleshooting scenarios + historical ticket logs. | **Target:** ≥ 75% resolution success, ≥ 35% reduction in repeat diagnostic errors, ≥ 50% zero-shot deflection, ≤ 4.0 turns, **zero human intervention**. | *Directly addresses the research gap by uniting diagnostic multi-turn state tracking, closed-loop prompt compilation, and corrective memory into a fully autonomous, self-improving system.* |

---

## Detailed Literature Synthesis by Research Stream

### Stream A: Multi-Turn Diagnostic RAG & State Tracking

Standard multi-turn RAG pipelines process retrieved documents statelessly at each turn, causing conversational drift, repetitive questioning, and context window contamination when handling vague user statements (e.g., *"it's still broken"*). To resolve this, **Kapoor et al. (2025)** introduced **Diagnostic Question Answering (DQA)**, which maintain a persistent diagnostic state tracking candidate root-cause hypotheses ($h_k$) alongside accumulated evidence. DQA incorporates **Retrieval-Aggregated Generation (RAggG)** to cluster historical support cases by root-cause embeddings rather than processing flat, redundant text chunks. In benchmark evaluations, maintaining an explicit diagnostic state produced a **24.9 percentage point gain** in resolution success over standard RAG while reducing interaction length from 8.4 turns down to 3.9 turns. However, DQA relies on static, hand-written prompts and lacks a closed-loop compilation mechanism to learn from unhandled diagnostic failures.

### Stream B: Reference-Free Automated RAG Evaluation

Evaluating production RAG without ground-truth human annotations led to the development of reference-free evaluation metrics. **Es et al. (2023)** introduced **RAGAS** (Retrieval Augmented Generation Assessment), establishing the core evaluation triad: *Faithfulness* (measuring factual adherence to retrieved context), *Answer Relevancy* (measuring alignment with user intent), and *Context Relevance* (measuring chunk precision). Subsequent frameworks, such as **DeepEval** and **Evaluation-Driven Development (EDD)** paradigms, extended RAGAS metrics to run continuously as deployment gates in CI/CD pipelines. While RAGAS provides robust diagnostic scoring, existing implementations utilize it purely as a passive monitoring tool rather than an active loss signal for closed-loop prompt optimization.

### Stream C: Declarative Prompt Optimization via DSPy

To replace fragile, hand-crafted system prompts, **Khattab et al.** and **Future AGI (2026)** developed declarative prompt compilation using **DSPy**. Instead of manual prompt tuning, DSPy parameterizes instructions and few-shot exemplars, optimizing them algorithmically against objective evaluation metrics. Algorithms such as **MIPROv2** (Bayesian joint search over instructions and demonstrations) and **GEPA** (Genetic-Pareto Reflection, which reflects in natural language on execution trajectories) demonstrate superior performance. GEPA achieves a **13% aggregate gain over MIPROv2** while requiring 35 times fewer rollouts. Compiled prompts deliver up to **38% higher factual consistency** and **28% shorter token lengths**. However, DSPy optimizers are traditionally applied to single-turn modules in offline settings, without ingesting real-time corrective instructions from production diagnostic execution traces.

### Stream D: Continuous Knowledge Drift & Temporal Adaptation

Real-world enterprise environments suffer from continuous knowledge drift as software versions, business policies, and entity attributes evolve. **Liu et al. (2026)** introduced **Chronos**, a time-aware retrieval framework that constructs an *Event Evolution Graph (EEG)* to preserve temporal consistency without model retraining. Chronos significantly outperformed fine-tuning (LoRA) and knowledge editing baselines (ROME, MEMIT, WISE), which suffered from catastrophic forgetting and overwriting effects. While Chronos proves that retrieval-based structures outperform model fine-tuning under knowledge drift, it focuses primarily on temporal fact updates rather than interactive, multi-turn troubleshooting conversations.

### Stream E: Closed-Loop Feedback & Corrective Memory

Moving beyond static pipelines, **Gersic (2025)** and **Relevance AI (2025)** proposed self-improving RAG architectures that capture operational telemetry to refine system context over time. These systems introduce two key self-learning mechanisms: (1) **Automated Q&A Generation**, which parses resolved transcripts into simple, compound, and conditional Q&A pairs to enrich vector coverage, and (2) **Corrective Memory Injection**, which synthesizes natural language instructions from failed sessions (e.g., *"When error X occurs under condition Y, do not assume Z"*) and indexes them into vector memory. However, existing commercial implementations remain dependent on **Human-in-the-Loop (HITL)** review queues and manual user ratings to validate corrections before re-indexing. In a 100% fully autonomous deployment, human review creates an operational bottleneck that halts continuous self-improvement.

---

## Definition of the Research Gap

The reviewed literature reveals a critical, unaddressed research gap at the intersection of these five domains:

> **The Research Gap:**  
> Existing RAG architectures either focus on **multi-turn diagnostic state tracking** (e.g., DQA) using static, hand-written prompts, or implement **closed-loop feedback mechanisms** (e.g., Gersic, Relevance AI) that rely heavily on human-in-the-loop review queues to validate system corrections. Furthermore, declarative prompt compilers (e.g., DSPy MIPROv2/GEPA) and reference-free evaluators (e.g., RAGAS) operate primarily as offline development tools rather than integrated, online control mechanisms. **There is currently no unified framework that achieves 100% fully autonomous self-improvement for multi-turn technical troubleshooting by combining persistent diagnostic state tracking, automated corrective memory injection, and declarative prompt compilation without human intervention or model fine-tuning.**

---

## How This Project Addresses the Research Gap

This project directly fulfills this unaddressed need by building a **100% Autonomous, Closed-Loop Self-Improving Agentic RAG Architecture** for enterprise technical support:

1. **Eliminating Human-in-the-Loop Bottlenecks:** Replaces manual human review queues with an automated self-reflection engine that evaluates execution traces using **RAGAS** metrics (Faithfulness, Answer Relevancy, Context Recall) and confidence thresholds.
2. **Uniting Diagnostic State Tracking and Corrective Memory:** Integrates **DQA's persistent diagnostic state tracking ($h_k$)** with an **automated Corrective Memory Engine**, ensuring that when a multi-turn troubleshooting path fails, the generated corrective instruction is indexed into vector memory to prevent repeating the identical diagnostic error across future sessions.
3. **Programmatic Prompt Compilation Driven by Telemetry:** Connects production execution traces directly to **DSPy's MIPROv2 and GEPA evolutionary compilers**, automatically re-compiling system prompts and few-shot exemplars to prevent instruction drift and reduce token consumption without fine-tuning base LLM weights.
