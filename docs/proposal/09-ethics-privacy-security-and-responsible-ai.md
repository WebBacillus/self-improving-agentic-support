# Ethics, Privacy, Security, and Responsible AI

## Research Context

This is an offline proof of concept using synthetic Tuya smart-camera support conversations. It does not access camera feeds, interact with customers, execute device or account actions, or replace support staff. The autonomous update loop operates only on the frozen educational benchmark.

## Risk and Mitigation Summary

| Risk | Mitigation |
| :--- | :--- |
| Personal or confidential information enters the experiment | Use only public documentation and synthetic cases without identifiers, credentials, images, or camera feeds |
| Source material is reused outside its permitted terms | Store short attributed passages and URLs; keep the generated dataset private unless reuse terms are confirmed |
| Simulator invents unsupported symptoms | Constrain it to scenario-card facts and validate every case before Batch 1 |
| Batch leakage creates false improvement | Freeze cases and references before Batch 1 and activate accepted memory only from the batch after it is written |
| Feedback router misclassifies a failure | Base diagnosis and retrieval decisions on gold labels and evidence IDs; retain the full route log |
| Generated anchors link customer wording to the wrong evidence | Restrict anchors to technician-verified passage IDs, check exact spans, and report mismatches on Batch 2 cases |
| Autonomous memory becomes polluted | Enforce schema, evidence membership, exact-span, and duplicate checks and quarantine failed candidates |
| A bad memory harms later cases | Report harmed cases and retrieved memory IDs; do not hide or rerun negative outcomes |
| Prototype output is treated as security advice | Label all output experimental and prohibit live device, account, or safety decisions |
| Small synthetic results are overgeneralized | Limit conclusions to the selected model, prompts, cases, and Tuya camera problem families |

## Privacy and Security Controls

- Store API keys outside notebooks and version control.
- Send only non-sensitive synthetic text to external APIs.
- Store raw outputs, retrieved IDs, routing decisions, and memory updates locally.
- Do not include passwords, account numbers, names, email addresses, camera images, or live streams.
- Separate the immutable official KB from the automatically updated experience-memory collection.

## Accountability

The student researcher is responsible for the frozen gold labels, KB evidence, predefined routing policy and honest reporting. The loop runs without per-item human approval so that autonomous behavior can be studied, but generated memory is not trusted as an authoritative product document. Any operational deployment would require verified customer outcomes, independent domain review, rollback controls, and human responsibility; those features are outside scope.

## Transparency and Reproducibility

The final report will disclose:

- model and embedding versions;
- prompts, schemas, routing rules, thresholds, and retrieval settings;
- frozen batch assignments and pattern links;
- every generated, accepted, duplicated, and quarantined memory item;
- token usage and API cost;
- helped, harmed, and unchanged cases; and
- limitations from fixed reference assumptions, synthetic data, small sample size, and nondeterminism.
