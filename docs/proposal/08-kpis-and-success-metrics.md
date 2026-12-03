# Key Performance Indicators and Success Metrics

## Evaluation

Report exact counts with denominators and case-level results for both conditions in each batch. Batches 2 and 3 are the comparisons of interest because memory is available only then. Linked cases carry the comparison and control cases carry the harm check. The metrics were fixed in the benchmark manifest before the freeze.

| Metric | Case-level rule |
| :--- | :--- |
| Evidence Hit@2 (primary) | At least one frozen expected evidence ID appears in the two official passages supplied to the diagnostic model |
| Evidence Hit@5 | At least one expected evidence ID appears among the top five ranked official passages |
| Best expected rank | The rank of the highest-ranked expected passage among all 271 KB passages. The mean reciprocal rank (MRR) averages its reciprocal |
| Harm | A control case whose Hit@2 or diagnosis is worse with memory than without |

Ranks come from the same shared vectors that produce retrieval, so they need no extra provider calls.

Show each Batch 2 case side by side, including the expected evidence IDs, actual retrieved IDs, predicted diagnosis, and any memory item that contributed. Mark cases where memory availability accompanies a gain, loss, or no change, separately for each metric. Keep invalid or missing predictions visible and report an incomplete run explicitly.

## Memory Audit

Report the number of eligible Batch 1 retrieval misses, writer attempts and failures, generated anchors, accepted anchors, and quarantined candidates. Include validation reasons and links from accepted anchors to their source cases and official passages. These counts document the operation of the loop.

## Interpretation

The expected direction is more evidence hits on linked cases with no harm to controls. The diagnosis label is recorded but not used as an outcome, because a closed-set label can be guessed and does not show whether the problem is fixed. Report any linked case where memory lowers the expected passage's rank, even when Hit@2 is unchanged. Flat and negative results remain valid. With 16 linked later cases, report this as a small offline demonstration and limit conclusions to the selected cases, KB, and configuration.
