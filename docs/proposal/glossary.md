# Project Glossary

This glossary defines the main terms as they are used in this project. Some terms, especially **Collective Experience Memory**, are operational definitions created for the proposed system and should not be interpreted as universal industry standards.

## Automated Feedback Loop

A process that evaluates completed system interactions, identifies the type of outcome or failure, selects an improvement action, validates the generated knowledge, and makes accepted knowledge available to future cases without retraining the language model.

In this project, memory is updated only after an entire experimental batch is completed.

## Automated Q&A Generation

The use of a language model to generate alternative questions or customer utterances that an existing official knowledge-base passage can answer.

The generated items do not become independent factual answers. They remain linked to an existing diagnosis, evidence identifier, and exact evidence span.

## Batch

A fixed group of eight synthetic support cases processed before the self-improving system is allowed to update its memory.

The experiment contains three sequential batches. Memory created from one batch becomes available only to later batches.

## Collective Experience Memory

The shared collection of validated experience distilled from multiple earlier support interactions. Future cases can retrieve relevant items from this collection.

It contains two main types:

- **Retrieval memory**, which helps different customer wording retrieve the correct official evidence.
- **Corrective memory**, which helps the model avoid a previously observed reasoning error.

The term is an operational name used by this project.

## Corrective Instruction

A structured natural-language rule created after the model retrieves relevant evidence but still produces an incorrect diagnosis.

A corrective instruction records:

- the conditions under which it applies;
- the misleading cue;
- the earlier incorrect diagnosis;
- the preferred diagnosis;
- the corrective rule; and
- the official evidence supporting that rule.

## Corrective Memory

The portion of Collective Experience Memory containing corrective instructions derived from verified reasoning failures.

Corrective memory changes the context provided to the model at inference time. It does not change the model's weights.

## Diagnosis Accuracy

The proportion of cases in which the predicted `diagnosis_id` exactly matches the frozen gold diagnosis.

```text
Diagnosis Accuracy = Correct Diagnoses / All Evaluated Cases
```

## Diagnostic RAG

A Retrieval-Augmented Generation system used to identify the likely cause of a reported problem. It retrieves relevant support evidence and produces a structured diagnosis rather than only generating a general conversational answer.

## Evidence Hit Rate

The proportion of cases for which the retrieved top-k passages include at least one expected evidence identifier.

This metric evaluates whether retrieval found the official passage needed to diagnose the case.

## Evidence ID

A unique identifier assigned to a passage in the official knowledge base, such as `kb-camera-04`.

Evidence IDs make retrieval, generation, validation, and evaluation auditable.

## Evidence Span

An exact excerpt from an official knowledge-base passage that supports a diagnosis or memory item.

The automatic validator checks that a generated `evidence_span` occurs exactly within the cited passage.

## Faithfulness

A RAGAS metric that estimates whether claims in a generated answer are supported by the retrieved context.

Faithfulness is used as a secondary quality signal. It does not replace the frozen gold diagnosis or deterministic evidence checks.

## Feedback Router

The rule-based component that classifies an evaluated interaction and selects the next improvement action.

The main routes are:

- **Grounded success:** generate query variations linked to the successful evidence.
- **Retrieval gap:** generate query variations that bridge the case wording to the expected evidence.
- **Reasoning failure:** generate a corrective instruction.
- **Unsafe or invalid output:** quarantine the candidate and make no memory update.

## Gold Diagnosis

The predefined correct `diagnosis_id` for a synthetic case.

It is established from the scenario card and official evidence before the experiment begins. It provides the main signal for determining whether the system's diagnosis is correct.

## Grounded Q&A Anchor

A retrieval-memory item containing synthetic question variations linked to an existing official answer or evidence passage.

Its purpose is to improve retrieval for varied, short, or ambiguous customer wording without adding unsupported facts to the knowledge base.

## Grounding

The requirement that a diagnosis, explanation, or generated memory item be supported by identifiable source evidence rather than only by the language model's internal knowledge.

## LLM-as-a-Judge

The use of a language model to score another model's output against specified criteria.

RAGAS may use LLM-based evaluation for metrics such as Faithfulness and Response Relevancy. In this project, these scores are secondary signals because automated judges can be variable or biased.

## Memory Acceptance Rate

The proportion of generated memory candidates that pass every automatic validation rule.

```text
Memory Acceptance Rate = Accepted Candidates / All Generated Candidates
```

## Memory Contamination

The presence of incorrect, unsupported, conflicting, or invalid information in accepted memory.

Examples include a nonexistent evidence ID, an invalid diagnosis label, or an evidence span that does not occur in the cited official passage.

## Memory Validator

The automatic component that checks a generated memory candidate before it can enter Collective Experience Memory.

Checks include:

- JSON schema validity;
- permitted diagnosis labels;
- valid evidence identifiers;
- exact evidence-span matching;
- conflicting information; and
- near-duplicate detection.

## Near-Duplicate

A generated memory candidate that is substantially similar to an existing memory item and is unlikely to add useful new retrieval coverage or corrective guidance.

Near-duplicates are identified using embedding similarity and are rejected or quarantined according to a threshold frozen before the experiment.

## Pattern ID

An identifier connecting different cases that share the same underlying diagnostic pattern while using different wording, surface details, or distractors.

Pattern IDs are assigned before the experiment and support repeated-error analysis across batches.

## Quarantine

A log and holding area for generated candidates that fail one or more validation checks.

Quarantined items are retained for analysis but are not retrievable by the self-improving RAG system.

## Query-Document Asymmetry

The mismatch between the short, informal, or ambiguous language used by customers and the longer, formal language used in product documentation.

Grounded query variations are intended to reduce this mismatch.

## Query Variation

An alternative phrasing of a support question or symptom that remains linked to the same official evidence and diagnosis.

Examples may vary vocabulary, sentence structure, or the amount of context while preserving the underlying problem.

## RAGAS

An evaluation framework for Retrieval-Augmented Generation systems.

This project uses:

- **Faithfulness**, to evaluate support from retrieved context; and
- **Response Relevancy**, to evaluate whether the answer addresses the case.

RAGAS is not the sole mechanism for deciding whether the diagnosis is correct.

## Reasoning Failure

A case in which the expected official evidence is present in the retrieved context, but the system still produces the wrong diagnosis.

The improvement action for a reasoning failure is to generate a corrective instruction.

## Repeated Diagnostic Error

A later case in which the system repeats the same incorrect diagnosis previously observed for a predefined related diagnostic pattern.

Only cases linked in advance through `pattern_id` and `source_case_id` are eligible for this metric.

## Response Relevancy

A RAGAS metric that estimates whether a generated response directly addresses the input question or support case.

It is reported as a secondary answer-quality measure.

## Retrieval-Augmented Generation (RAG)

An approach that retrieves external information and supplies it to a language model as context before the model produces an answer.

In this project, the external information can include official knowledge-base passages and, in the self-improving condition, validated Collective Experience Memory.

## Retrieval Gap

A failure in which the system's top-k retrieved passages do not include the expected official evidence required for the correct diagnosis.

The improvement action is to generate grounded query variations linked to the missing evidence.

## Retrieval Memory

The portion of Collective Experience Memory containing query variations and Q&A anchors linked to official knowledge-base passages.

Its purpose is to improve retrieval rather than directly instruct the model to change its reasoning.

## Self-Improving RAG

The experimental RAG condition that automatically evaluates completed batches, generates and validates memory, and retrieves accepted experience memory in later batches.

Self-improvement occurs through external memory updates, not through fine-tuning or model-weight changes.

## Source Case ID

The identifier of an earlier related case associated with a later case for temporal and repeated-error analysis.

A source case must belong to an earlier batch. It cannot point to the same or a future batch.

## Static RAG

The baseline experimental condition that retrieves only from the fixed official knowledge base and never writes or retrieves Collective Experience Memory.

## Synthetic Support Conversation

An artificial multi-turn conversation generated from a researcher-defined scenario card by two isolated AI roles:

- a Customer Simulator that knows the hidden scenario; and
- a Support Interviewer that asks neutral clarification questions.

Synthetic conversations contain no real customer data.

## Temporal Leakage

The use of information from the current or a future evaluation batch to improve performance on an earlier or same-batch case.

The experiment prevents temporal leakage by allowing memory updates only after a batch is completed and making those updates available only to later batches.
