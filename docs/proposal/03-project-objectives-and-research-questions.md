# Project Objectives and Research Questions

## Project Objectives (วัตถุประสงค์ของโครงการ)

1. **To develop** an autonomous feedback loop that evaluates each completed batch, routes outcomes to grounded Q&A generation or corrective-memory generation, validates the new items, and makes accepted collective memory available to the next batch by November 7, 2026.
2. **To evaluate** the grounding and acceptance of automatically generated memory using deterministic validation logs and selected RAGAS metrics.
3. **To compare** self-improving RAG with static RAG on the same 24 frozen Tuya smart-camera cases arranged into three sequential unseen batches by November 14, 2026.

The numerical values are performance targets, not guaranteed outcomes. The research question is still answered if the treatment does not meet them.

## Research Question (คำถามวิจัย)

> **RQ1:** Can an autonomous feedback loop convert evaluated support interactions into grounded collective experience memory without human approval during the loop?

> **RQ2:** Does memory accumulated after each batch improve diagnostic performance on successive unseen Tuya smart-camera cases compared with an otherwise identical static RAG system?

## Working Hypothesis

The automated validators will accept most grounded memory candidates, and the self-improving condition will show a positive paired performance trend across batches while the static condition does not receive memory updates.

## Experimental Variables

| Variable Type | Definition |
| :--- | :--- |
| Independent variable | Memory policy: static KB only versus automatically updated collective experience memory |
| Process variables | Feedback route, generated memory type, validator decision, duplicate flag, and memory size by batch |
| Primary dependent variable | Paired Diagnosis Accuracy by batch |
| Secondary dependent variables | Repeated Diagnostic Error Rate, Evidence Hit Rate, Memory Acceptance Rate, and selected RAGAS scores |
| Controlled variables | Language model and pinned version, initial prompt, knowledge base, embedding model, retrieval settings, test cases, output schema, and run procedure |

## Objective, Question, and Metric Mapping

| Objective | Research Question Link | Metric or Completion Evidence | Target |
| :--- | :--- | :--- | :--- |
| Objective 1: Build the autonomous loop | Answers RQ1 | All three batches complete with routing, generation, validation, and update logs | End-to-end loop runs without manual approval between batches |
| Objective 2: Evaluate generated memory and answer grounding | Answers RQ1 | Memory Acceptance Rate and RAGAS Faithfulness | At least 80% accepted; final-batch faithfulness no more than 0.05 below static RAG |
| Objective 3: Evaluate learning | Answers RQ2 | Paired Diagnosis Accuracy by batch | Self-improving RAG exceeds static RAG in the final batch |
| Objective 3: Measure repeated errors | Answers RQ2 | Repeated Diagnostic Error Rate | At least one fewer repeated-error case than static RAG among eligible linked cases |

## Operational Definition of a Repeated Error

A case in Batch 2 or Batch 3 can be linked in advance to an earlier case through `pattern_id` and `source_case_id`. A repeated diagnostic error occurs when the system predicts the same incorrect `diagnosis_id` previously observed for that linked pattern. Memory created from a batch becomes available only after that batch is complete and may never be used to rescore the same batch.
