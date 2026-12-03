# Scope, Target Users, and Stakeholders

## 1. Scope

### In Scope

- A controlled offline experiment using selected Tuya smart-security-camera patterns from camera offline, viewing or recording failure, and missing motion alerts or event recordings.
- Synthetic conversations with technician-verified diagnoses and official Tuya evidence prepared before the run.
- A lightweight diagnostic RAG baseline over fixed multi-turn conversation histories, using vector retrieval and structured diagnosis output.
- Three sequential batches of frozen cases, processed in the same order by static RAG and self-improving RAG: eight Batch 1 source cases, eight linked plus four control cases in Batch 2, and eight linked plus two control cases in Batch 3.
- A feedback router that checks exact diagnoses and expected evidence IDs against the answer key after Batch 1.
- Automatic query-variation generation from confirmed retrieval misses, linked to existing official KB passages.
- Automated schema, evidence-span, identifier, and near-duplicate validation; rejected items are quarantined without manual intervention during the loop.
- Retrieval of official KB passages plus accepted collective experience memory in the self-improving condition.
- Evidence Hit@2, Hit@5, and expected-passage rank, with a harm check on control cases and candidate generation and validation logs.
- An offline back-office demo of researcher-provided references, automatic updates, and paired case results.

### Out of Scope

- Live users, customer traffic, or deployment to an enterprise helpdesk.
- Claims about ticket deflection, customer satisfaction, first-contact resolution, cost savings, or return on investment.
- Free-form synthetic answers that are not anchored to an existing Tuya KB passage.
- DSPy, prompt compilation, fine-tuning, or comparison of multiple language models.
- Hybrid search, BM25, cross-encoder reranking, query decomposition, or root-cause clustering.
- Production agent orchestration, external tool execution, account actions, and production dashboards.
- Live online learning from unverified customer interactions; updates occur only between frozen experimental batches.
- Corrective-memory generation, adding new KB documents during the run, repeated-error metrics, and LLM-based evaluation metrics.
- Production security, compliance certification, or generalization beyond the selected benchmark.

## 2. Intended Users of the Project Output

| User | Need | Project Output |
| :--- | :--- | :--- |
| Student researcher | A feasible and reproducible experiment | Notebook or scripts, dataset files, and results table |
| Academic reviewer | Clear evidence that isolates the memory intervention | Controlled comparison, metric definitions, and error analysis |
| AI/support practitioner | An early indication of when autonomous experience memory may help or harm | Inspectable update logs, examples, and documented limitations |

No end user participates in the experiment. All conversations are public, synthetic, or manually constructed test scenarios without personal data.

## 3. Stakeholder Map

```text
                         [Course Instructor / Reviewer]
                         evaluates rigor and feasibility
                                      │
                                      ▼
[Public Data or Document Owner] → [Student Researcher] → [AI / Support Practitioner]
 grants use under its license       builds and tests       potential future user of findings
                                      │
                                      ▼
                           [IT Support Team]
                    potential beneficiary; not a study participant
```

| Stakeholder | Role | Need or Concern |
| :--- | :--- | :--- |
| Student researcher | Developer and experiment owner | Feasible implementation, reproducible results, and clear limitations |
| Course instructor/reviewer | Evaluator and academic decision maker | Alignment among problem, method, data, metrics, and schedule |
| AI/support practitioner | Potential user of the research output | Evidence about when autonomous retrieval memory help or harm |
| Smart-home customer-support team | Potential beneficiary, not a participant | Fewer repeated diagnostic mistakes without unsafe production claims |
| Data/document owner | Source-rights holder | Proper attribution, licensing, and use within permitted terms |

## 4. Constraints

- **Time:** The original plan allows about 30 hours across six weeks. See the [revised submission scope](10-work-plan-expected-outcomes-and-references.md#revised-submission-scope) for the current deadline.
- **Data:** A deliberately small benchmark rather than a statistically representative production sample.
- **Compute and cost:** OpenAI API access with a hard project budget of USD 20, using one fixed language model and one embedding configuration on the researcher's personal computer.
- **Validity:** Although the project title describes a general self-improvement method, the experiment uses only synthetic Tuya smart-camera cases. Findings therefore apply only to the selected camera problem families, prompts, model version, and dataset; they do not establish effectiveness for other brands or support domains.
- **Reproducibility:** Model outputs may remain nondeterministic even when settings are fixed; all raw outputs and configuration values will therefore be retained.
- **Deliverable:** The assessed outputs are the proposal and offline demonstration. A packaged or public source-code repository is not a required deliverable.
