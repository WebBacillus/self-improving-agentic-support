# Static RAG Development Smoke

The development fixtures and saved smoke records are in the private evaluation bundle.

## Run from the repository root

With `uv` and `OPENAI_API_KEY` available in the shell, run:

```sh
uv run --python 3.12 --with openai==2.8.1 python static_rag.py \
  --case data/development/case.json \
  --kb data/development/kb.json \
  --output artifacts/static-rag-smoke.json
```

The command exits with status 0 on a validated diagnosis and 1 on a saved case failure. It atomically replaces the specified output, so use a distinct path to keep each attempt.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

## Data contract for the paired run

- A case is a JSON object with `case_id` and an ordered `turns` array. Each turn uses `role` and `content`. Other case fields remain outside both provider requests.
- The KB is an array of passages with unique `passage_id`, `text`, and `source_url`. The diagnostic request contains the transcript and the ranked passage IDs and texts. The artifact also records passage scores and source URLs.
- Keep `gold_diagnosis_id`, `expected_evidence_ids`, and `gold_evidence_spans` in a separate record keyed by `case_id`. The development reference is used after the run.
- The paired driver can call `static_rag.run_case(case, kb)` for the static condition. Use the artifact's ordered `retrieved_ids` for Evidence Hit Rate and `diagnosis.diagnosis_id` for Diagnosis Accuracy. A failure carries its stage and status and has no `diagnosis`.

## Runtime and provenance

The runner uses the OpenAI Responses API with `gpt-4.1-mini-2025-04-14`, temperature 0, and a 256-token output limit. One embedding request sends the passage texts and a role-prefixed transcript query to `text-embedding-3-small` at 1,536 dimensions. Python ranks the small corpus by exact cosine similarity, breaks ties by ascending passage ID, and sends the two highest-ranked passages. This implements the proposal's local vector retrieval with an in-process search. The planned ChromaDB index would add setup for the 10–20 passage corpus. The embedding endpoint uses the provider's unversioned model name.

The runner adapts embedding shape checks from `poc/tuya_faq/retrieval.py` and strict structured output from `poc/multi_turn/providers.py` at Customer Support Agent revision `8b39f8ca106dfde627e55aba50454bde5373360c`. The runner has no runtime dependency on that checkout.

The development KB contains short paraphrases checked against Tuya Help Center copies collected on October 5, 2026 and stored at the same sibling revision. The public URLs redirected during this check. [Camera offline](https://support.tuya.com/en/help/_detail/K9hw4ev2789ai), [video and playback](https://support.tuya.com/en/help/_detail/K9hw4cytgledx), [missing recordings](https://support.tuya.com/en/help/_detail/Kd0x8ulfpgqpa).

## Verification

- The live OpenAI artifact records a correct `CAMERA_NETWORK_CHANGED` diagnosis for `DEV-WIFI-01`. The model cited `DEV-TUYA-ROUTER-CHANGE`, which was ranked first, followed by `DEV-TUYA-VIDEO-BANDWIDTH`. The two requests used 164 embedding tokens and 540 diagnosis tokens. The artifact includes the input and runner hashes and the models returned by the provider.
- The failed invocation was run with `OPENAI_API_KEY` removed from the environment. It exited 1, saved the failure at provider setup, and emitted no diagnosis.
- Four fixture checks cover ordered retrieval and reference isolation, an embedding dimension error, an out-of-context citation, and a diagnosis-stage provider failure after retrieval.

Both artifacts are development evidence. The measured results for the frozen 20-case benchmark are in the [final report draft](final-project.md#8-evaluation-and-experimental-results).
