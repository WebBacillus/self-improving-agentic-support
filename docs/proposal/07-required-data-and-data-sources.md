# Required Data and Data Sources

## Data Requirements

| Data Component | Planned Size | Purpose |
| :--- | :---: | :--- |
| Official source pages | 4–6 Tuya Support Center or Developer Platform pages | Authoritative basis for KB evidence and gold diagnoses |
| Official KB entries | 10–20 short attributed passages | Fixed factual corpus shared by both conditions |
| Synthetic support cases | 24 multi-turn cases | Three sequential unseen batches of eight cases |
| Diagnostic labels | 6 | Provide deterministic outcome feedback |
| Problem families | 3 | Bound the smart-camera domain |
| Turns per case | 2–4 | Reveal diagnostic information progressively |

## Selected Domain and Problem Families

The benchmark covers Tuya/Smart Life-compatible smart security cameras in three symptom-oriented families:

1. **Camera offline:** router or Internet failure, changed Wi-Fi credentials, router overload, or weak signal (Tuya, 2026a).
2. **Live-view, recording, or playback failure:** insufficient bandwidth, incompatible or incorrectly formatted SD card, or cloud-storage account mismatch (Tuya, 2024a; Tuya, 2024b; Tuya, 2024c).
3. **Missing motion alert or event recording:** disabled motion detection, unsuitable sensitivity, or disabled app and phone notification permissions (Tuya, 2023; Tuya, 2024a; Tuya, 2025).

| Diagnosis ID | Meaning |
| :--- | :--- |
| `CAMERA_NETWORK_CHANGED` | Router, Wi-Fi name, or password changed and the camera must be added again |
| `CAMERA_WEAK_OR_UNSTABLE_NETWORK` | Weak signal, router overload, or insufficient bandwidth prevents stable access |
| `SD_CARD_FORMAT_OR_FAILURE` | The SD card is unsupported, not FAT32, unrecognized, or faulty |
| `CLOUD_STORAGE_ACCOUNT_MISMATCH` | Cloud storage is inactive, bound to another account, or not assigned to this camera |
| `MOTION_DETECTION_DISABLED` | Event recording or motion alerts fail because motion detection is disabled |
| `NOTIFICATION_PERMISSION_DISABLED` | Camera, app, or phone notification settings prevent alerts |

The label set is frozen before Batch 1.

## Authoritative Sources

The KB uses public official Tuya pages rather than customer transcripts:

- camera-offline troubleshooting (Tuya, 2026a);
- motion detection, playback, SD-card recording, and cloud storage (Tuya, 2024a);
- missing video-recording data (Tuya, 2024b);
- network requirements for live view and playback (Tuya, 2024c); and
- notification settings and cloud-event troubleshooting (Tuya, 2023; Tuya, 2025).

Only short factual passages and source URLs are retained. Full pages, images, logos, and manuals are not redistributed. The generated dataset remains for private educational evaluation unless the source terms permit broader sharing.

## Synthetic Conversation Generation

Each researcher-defined scenario card is grounded in one or more official KB entries. A Customer Simulator and an isolated Support Interviewer generate a short dialogue, which is checked before being frozen.

```text
[Official evidence] → [Scenario card] → [Two-agent dialogue] → [Frozen case]
```

## Case Schema

| Field | Description |
| :--- | :--- |
| `case_id` | Unique identifier |
| `batch_id` | `batch_1`, `batch_2`, or `batch_3` |
| `problem_family` | One of three frozen families |
| `pattern_id` | Diagnostic pattern shared by related but non-identical cases |
| `source_case_id` | Earlier related case, when predefined |
| `scenario_seed` | Allowed facts and distractors |
| `key_cues` | Distinguishing facts for memory generation |
| `turns` | Two to four customer/interviewer messages |
| `gold_diagnosis_id` | Correct diagnosis from the frozen set |
| `expected_evidence_ids` | Official KB passages that support the diagnosis |
| `gold_evidence_span` | Exact supporting text used by the validator |
| `reference_answer` | Short evidence-grounded answer supplied to RAGAS where required |
| `generation_metadata` | Model version, prompts, timestamp, and seed where supported |

## Sequential Split and Leakage Prevention

- All 24 scenario cards, conversations, batch assignments, links, and expected evidence are created and frozen before the first run.
- Static and self-improving conditions process identical batches in identical order.
- Memory created from Batch 1 can be used only in Batches 2 and 3; memory created from Batch 2 can be used only in Batch 3.
- Batch 3 is never used to trigger a measured future batch; its generated memory is retained only as an output artifact.
- Later linked cases use different wording, surface details, and distractors from their source cases.
- The simulator roles never receive collective memory.

## Generated-Memory Records

Each candidate stores its source case, route, memory type, generated fields, evidence identifiers and span, schema result, duplicate score, validator decision, quarantine reason where applicable, creation batch, and availability batch. This supports a full audit of how the system changed itself.

## Data Quality Checks

- Every case has one gold diagnosis and at least one official supporting passage.
- Every `gold_evidence_span` exactly occurs in the referenced KB entry.
- Every later `source_case_id` points only to an earlier batch.
- The Support Interviewer does not reveal a diagnosis or solution.
- The Customer Simulator does not add facts outside the scenario card.
- Duplicate and near-identical transcripts across batches are removed.
- All prompts, model versions, source URLs, and generation metadata are retained.
- The researcher validates the frozen dataset before Batch 1 but does not approve or edit individual memory updates during the experiment.
