# Project Glossary

This glossary defines the main terms as they are used in this project. Some terms, especially **Collective Experience Memory**, are operational definitions created for the proposed system and should not be interpreted as universal industry standards.

## Automated Feedback Loop

The evaluation, generation, and validation steps that turn eligible Batch 1 retrieval misses into query anchors for Batch 2.

## Automated Query Generation

The use of a language model to produce alternative customer wording linked to an existing official KB passage.

## Batch

A fixed group of synthetic support cases. Batch 1 holds eight source cases. Batch 2 holds eight linked and four control cases, and Batch 3 holds eight linked and two control cases. All batches are frozen before the experiment.

## Collective Experience Memory

The shared collection of validated query anchors derived from eligible earlier support cases.

## Diagnostic RAG

A Retrieval-Augmented Generation system used to identify the likely cause of a reported problem. It retrieves relevant support evidence and produces a structured diagnosis rather than only generating a general conversational answer.

## Evidence Hit Rate

The proportion of cases for which the final retrieved official passages supplied to the diagnostic model include at least one expected evidence identifier.

This metric evaluates whether retrieval found the official passage needed to diagnose the case.

## Evidence ID

A unique identifier assigned to a passage in the official knowledge base, such as `kb-camera-04`.

Evidence IDs make retrieval, generation, validation, and evaluation auditable.

## Evidence Span

An exact excerpt from an official knowledge-base passage that supports a diagnosis or memory item.

The automatic validator checks that a generated `evidence_span` occurs exactly within the cited passage.

## Feedback Router

The deterministic step that triggers anchor generation for any valid Batch 1 diagnosis whose supplied passages miss all expected evidence present in the fixed KB, whether the diagnosis is correct or not.

## Gold Diagnosis

The predefined correct `diagnosis_id` for a synthetic case.

It is established from the scenario card and official evidence before the experiment begins. It provides the main signal for determining whether the system's diagnosis is correct.

## Grounded Query Anchor

A searchable phrase linked to an expected official passage ID and checked against an exact evidence span.

## Grounding

The requirement that a diagnosis, explanation, or generated memory item be supported by identifiable source evidence rather than only by the language model's internal knowledge.

## Memory Acceptance Rate

The proportion of generated memory candidates that pass every automatic validation rule.

```text
Memory Acceptance Rate = Accepted Candidates / All Generated Candidates
```

## Memory Contamination

An accepted anchor that introduces a false association between customer wording and an official passage or carries invalid reference metadata.

## Memory Validator

The automatic check for required fields, reference ID membership, exact evidence span, and duplicate anchors.

## Near-Duplicate

An anchor sufficiently similar to an existing one for the same passage that it adds little retrieval coverage.

## Pattern ID

A label that links cases sharing a diagnostic pattern while using different wording or details.

## Quarantine

A log and holding area for generated candidates that fail one or more validation checks.

Quarantined items are retained for analysis but are not retrievable by the self-improving RAG system.

## Query-Document Asymmetry

The mismatch between the short, informal, or ambiguous language used by customers and the longer, formal language used in product documentation.

Grounded query variations are intended to reduce this mismatch.

## Query Variation

An alternative phrasing of a support question or symptom that remains linked to the same official evidence and diagnosis.

Examples may vary vocabulary, sentence structure, or the amount of context while preserving the underlying problem.

## Wrong Diagnosis With Evidence Retrieved

A logged outcome where a valid prediction mismatches the gold label and the retrieved passages include expected evidence. This outcome alone does not establish why the diagnosis was wrong.

## Retrieval-Augmented Generation (RAG)

An approach that retrieves external information and supplies it to a language model as context before the model produces an answer.

In this project, the external information can include official knowledge-base passages. Validated query anchors can help locate those passages in the self-improving condition.

## Retrieval Gap

A measured miss of every expected passage when those references exist in the fixed KB. For this experiment, any valid diagnosis together with a retrieval gap triggers query-anchor generation.

## Retrieval Memory

Validated query anchors that steer retrieval to original official KB passages in later batches.

## Self-Improving RAG

The condition that makes validated Batch 1 retrieval memory available for Batch 2. The diagnostic model weights stay fixed.

## Source Case ID

The identifier of the Batch 1 case that supplied feedback for an anchor or that a related Batch 2 case was linked to before the run.

## Static RAG

The baseline experimental condition that retrieves only from the fixed official knowledge base and never writes or retrieves Collective Experience Memory.

## Synthetic Support Conversation

A short, artificial support transcript drafted or generated from a researcher-defined scenario card without customer data.

## Temporal Leakage

The use of same-batch or future information in an earlier diagnosis. This experiment isolates the references and enables accepted memory only from the batch after it is written.
