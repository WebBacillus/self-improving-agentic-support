# Key Performance Indicators and Success Metrics

## Primary Metric: Paired Diagnosis Accuracy by Batch

```text
Diagnosis Accuracy = correct diagnosis_id predictions / cases in the batch
```

Static and self-improving RAG are scored on the same eight cases in each batch. The paired improvement for batch (b) is:

$$
\Delta_b = \text{Accuracy}_{self,b} - \text{Accuracy}_{static,b}
$$

The primary performance target is that self-improving RAG answers at least one more case correctly than static RAG in Batch 3, equivalent to 12.5 percentage points for eight cases. Results from all three batches and exact case counts are reported; the project does not claim statistical significance.

## Repeated Diagnostic Error Rate

A Batch 2 or Batch 3 case is eligible when it has a predefined link to an earlier pattern on which the same condition previously made an incorrect diagnosis.

$$
\text{Repeated Error Rate} =
\frac{\text{Linked later cases repeating the earlier wrong diagnosis}}
{\text{Eligible linked later cases}}
$$

The target is at least one fewer repeated-error case in the self-improving condition than in static RAG.

## Evidence Hit Rate

$$
\text{Evidence Hit Rate} =
\frac{\text{Cases whose top-k retrieval contains an expected evidence ID}}
{\text{All cases}}
$$

This deterministic metric indicates whether generated retrieval anchors improve access to the correct official passage.

## Memory Acceptance and Contamination

$$
\text{Memory Acceptance Rate} =
\frac{\text{Candidates passing every automatic validation check}}
{\text{All generated candidates}}
$$

The target acceptance rate is at least 80%. The report also lists rejected candidates by reason. A contamination event occurs if an accepted memory contains an invalid diagnosis label, nonexistent evidence ID, or evidence span absent from the cited passage. The target is zero detected contamination events.

## RAGAS Metrics

RAGAS is used for two generation-quality measures:

- **Faithfulness:** whether claims in the answer are supported by retrieved context.
- **Response Relevancy:** whether the answer addresses the support case.

Mean scores are reported for each condition and batch. The guardrail target is that final-batch mean Faithfulness for self-improving RAG is no more than 0.05 below static RAG. RAGAS scores are reported with model and configuration details and are not treated as objective ground truth.

## Evaluation Summary

| Objective | Metric | Target |
| :--- | :--- | :--- |
| Demonstrate autonomous updating | Completed batch-to-update logs | Two successful updates between three batches without manual approval |
| Improve later diagnosis | Batch 3 paired Diagnosis Accuracy | At least one more correct case than static RAG |
| Reduce repeated mistakes | Repeated Diagnostic Error Rate | At least one fewer repeated-error case than static RAG |
| Improve retrieval | Evidence Hit Rate | Final-batch rate higher than static RAG |
| Control generated memory | Memory Acceptance and Contamination | Acceptance ≥ 80%; detected contamination = 0 |
| Preserve grounding | RAGAS Faithfulness | No more than 0.05 below static RAG in Batch 3 |

## Diagnostic Counts and Learning Curve

The report includes:

- helped, harmed, and unchanged cases for each batch;
- generated, accepted, duplicate, and quarantined memory counts;
- counts by retrieval-gap, reasoning-failure, and grounded-success route;
- memory collection size after each update; and
- a learning-curve chart of static versus self-improving accuracy across Batches 1–3.

The experiment remains valid if performance stays flat or declines. Such a result identifies failure modes of autonomous memory construction rather than invalidating the study.
