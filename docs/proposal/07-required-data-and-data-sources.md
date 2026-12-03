# Required Data and Data Sources

## Data Requirements

| Data Component | Planned Size | Purpose |
| :--- | :---: | :--- |
| Official source pages | One Tuya Support Center page per KB row | Authoritative basis for KB evidence and gold diagnoses |
| Official KB entries | 271 prepared Tuya FAQ rows, unchanged | Fixed factual corpus shared by both conditions. Expected evidence comes only from the 127 reviewed and approved rows |
| Synthetic support cases | 30 multi-turn cases | 8 Batch 1 sources; 8 linked and 4 control Batch 2 cases; 8 linked and 2 control Batch 3 cases |
| Diagnostic labels | Catalog of 8 | Provide deterministic outcome feedback |
| Problem families | Selected from 3 candidate families | Bound the smart-camera domain |
| Turns per case | 2–4 | Reveal diagnostic information progressively |

## Selected Domain and Problem Families

The benchmark uses selected patterns from three Tuya/Smart Life smart-camera problem families.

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
| `CAMERA_WIFI_PAIRING_FAILED` | Adding the camera fails because of the Wi-Fi band, password, or pairing setup |
| `CAMERA_APP_OR_FIRMWARE_OUTDATED` | The app or camera firmware is outdated, or the app is not the one the camera requires |

The table is the frozen label catalog. The benchmark also covers camera pairing and app-version patterns. The KB is built from the Customer Support Agent prepared FAQ file, with its source revision and hash recorded in the private benchmark manifest. Eleven rows mention a rebranded app name from that source and are kept unchanged.

## Authoritative Sources

The KB uses public official Tuya pages rather than customer transcripts:

- camera-offline troubleshooting (Tuya, 2026a);
- motion detection, playback, SD-card recording, and cloud storage (Tuya, 2024a);
- missing video-recording data (Tuya, 2024b);
- network requirements for live view and playback (Tuya, 2024c); and
- notification settings and cloud-event troubleshooting (Tuya, 2023; Tuya, 2025).

Only short factual passages and source URLs are retained. Full pages, images, logos, and manuals are not redistributed. The generated dataset remains for private educational evaluation unless the source terms permit broader sharing.

## Synthetic Conversation Generation

The researcher acts as the technician for each case and records the gold diagnosis, applicable evidence IDs, and exact supporting spans from the official KB. The researcher may draft the dialogue directly or use a Customer Simulator and a separate Support Interviewer, then checks and freezes the transcript before the run.

```text
[Official evidence] → [Technician reference] → [Validated synthetic dialogue] → [Frozen case]
```

## Case Schema

| Field | Description |
| :--- | :--- |
| `case_id` | Unique identifier |
| `batch_id` | `batch_1` or `batch_2` |
| `problem_family` | One of three frozen families |
| `pattern_id` | Diagnostic pattern shared by related but non-identical cases |
| `source_case_id` | Earlier related case, when predefined |
| `scenario_seed` | Allowed facts and distractors |
| `key_cues` | Distinguishing facts for memory generation |
| `turns` | Two to four customer/interviewer messages |
| `gold_diagnosis_id` | Correct diagnosis from the frozen set |
| `expected_evidence_ids` | Official KB passages that support the diagnosis |
| `gold_evidence_spans` | Exact supporting text keyed by expected evidence ID |
| `generation_metadata` | Authoring method and model, prompts, timestamp, and seed where applicable |

## Sequential Split and Leakage Prevention

- All 30 conversations, batch assignments, roles (source, linked, control), links, and expected evidence are created and frozen before the first benchmark call.
- Static and self-improving conditions process identical batches in identical order.
- Memory written after a batch becomes available only from the next batch. The writer sees only references of batches already scored, and Batch 3 references are for evaluation only.
- Later linked cases use different wording, surface details, and distractors from their source cases.
- The simulator roles never receive collective memory.

## Generated-Memory Records

Each candidate stores its source case, route, generated query variation, evidence ID and span, validator decision, quarantine reason where applicable, creation batch, and availability batch. This supports a full audit of how the system changed itself.

## Data Quality Checks

- Every case has one gold diagnosis and at least one official supporting passage.
- Preflight confirms every expected passage exists in the fixed KB and every reference span occurs exactly in its passage.
- Every later `source_case_id` points only to an earlier batch.
- When using simulated dialogues, check that the interviewer asks neutral questions and the customer stays within the scenario facts.
- Duplicate and near-identical transcripts across batches are removed.
- All prompts, model versions, source URLs, and generation metadata are retained.
- The researcher validates the frozen dataset before Batch 1 but does not approve or edit individual memory updates during the experiment.
