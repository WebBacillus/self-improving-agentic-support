# Related Work and Literature Review

The literature review covers eight verified works across five connected areas: retrieval-augmented generation, language-based feedback, experiential memory, query generation for retrieval, and RAG evaluation. Table 1 compares the works and positions the proposed project in the final row.

## Table 1: Comparison of Related Work

| Study | Method | Main Finding | Limitation for This Project |
| :--- | :--- | :--- | :--- |
| Lewis et al. (2020), **RAG** | Combines a generator with passages retrieved from a non-parametric index | External retrieval improved several knowledge-intensive generation tasks | The corpus remains static and does not learn from interactions |
| Shinn et al. (2023), **Reflexion** | Stores natural-language reflections from feedback in episodic memory | Verbal feedback can improve later attempts without updating weights | Primarily studies repeated agent attempts rather than cross-case support diagnosis |
| Zhong et al. (2023), **MemoryBank** | Retrieves long-term conversation summaries and user information | External memory improves recall and conversational continuity | Focuses on personalization rather than evidence-backed diagnostic learning |
| Zhao et al. (2024), **ExpeL** | Extracts insights from successful and failed trajectories and recalls them for new tasks | Performance can improve as reusable experience accumulates | Uses a larger agent pipeline and broad benchmarks rather than a small inspectable support loop |
| Nogueira et al. (2019), **doc2query** | Predicts questions that a document may answer and adds them to its indexed representation | Query generation can reduce query-document vocabulary mismatch and improve retrieval | Does not use interaction feedback or distinguish successful from failed diagnoses |
| Asai et al. (2024), **Self-RAG** | Trains a model to retrieve and critique using reflection tokens | Improved factuality and retrieval control across several tasks | Requires specialized training, outside the API-only 30-hour scope |
| Kamoi et al. (2024) | Surveys intrinsic and externally guided LLM self-correction | Intrinsic self-correction is unreliable without dependable external feedback | Provides design guidance rather than an automated memory-update implementation |
| Es et al. (2024), **RAGAS** | Uses automated metrics to assess retrieval and generation quality | Separates dimensions such as faithfulness, context precision, context recall, and response relevance | LLM-based scores add cost and variability and should not be the sole feedback signal |
| **This Project** | Routes evaluated interactions into grounded Q&A anchors or corrective instructions, validates them automatically, and makes accepted memory available to later batches | Tests whether an autonomous memory-update loop produces a measurable learning trend without model training | Small synthetic benchmark, fixed domain, automated evaluators, and limited generalizability |

## Synthesis by Research Stream

### Static Retrieval and Query Expansion

RAG establishes the static retrieval-and-generation baseline (Lewis et al., 2020). Document expansion by query prediction shows that indexing questions a document may answer can reduce mismatch between short user language and formal documentation (Nogueira et al., 2019). The proposed project adapts this idea to support interactions: query variations are generated only from evaluated cases and remain linked to an existing official KB passage rather than becoming unsupported free-form knowledge.

### Feedback and Collective Experience Memory

Reflexion and ExpeL demonstrate that language can carry feedback or experience across attempts without gradient-based model updates (Shinn et al., 2023; Zhao et al., 2024). MemoryBank demonstrates the broader value of external long-term memory (Zhong et al., 2023). The proposed system combines these ideas in a small shared collection containing retrieval memory from successful or missed-retrieval cases and corrective memory from verified reasoning failures.

### Reliability of Autonomous Self-Correction

Kamoi et al. (2024) warn that intrinsic self-correction is unreliable without dependable external feedback. Therefore, the feedback router does not let the model decide correctness from its own confidence. Diagnosis correctness is determined against a frozen gold label, retrieval failure is determined from expected evidence identifiers, and generated memory must cite an exact evidence span from the supplied KB. RAGAS scores are secondary quality signals rather than the only trigger for learning.

### Evaluation

RAGAS provides automated metrics for inspecting retrieval and generation quality (Es et al., 2024). This project uses RAGAS Faithfulness and Response Relevancy alongside deterministic Diagnosis Accuracy, Evidence Hit Rate, and Repeated Diagnostic Error Rate. This combination preserves an objective task outcome while still testing an established RAG evaluation library.

## Research Gap

Prior work separately studies static RAG, query generation, verbal reflection, long-term memory, and automated evaluation. The gap addressed here is an inspectable closed loop that uses evaluated support interactions to choose an improvement action, automatically validates the generated knowledge, accumulates accepted items across batches, and compares its learning curve with a static RAG system.

| Condition | Official KB | Experience-Memory Update | Cases and Model |
| :--- | :---: | :---: | :--- |
| Static RAG | Fixed | None | Same frozen batches and model |
| Self-Improving RAG | Fixed | Automatic update after each completed batch | Same frozen batches and model |

The study does not optimize prompts, fine-tune the language model, or use live customer feedback. Its intervention is limited to the autonomous construction, validation, and retrieval of collective experience memory.
