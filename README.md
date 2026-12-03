# Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

This university research project tests whether a diagnostic RAG system can use earlier retrieval misses to find relevant evidence for new support cases. The experiment compares Static RAG and retrieval-only Self-Improving RAG on 30 frozen synthetic Tuya-compatible smart-camera cases across three batches. Both conditions use the same official FAQ collection, model, and retrieval budget. After Batches 1 and 2, validated query anchors link alternative customer phrasings to existing FAQ passages and become available to Self-Improving RAG in the following batch.

## Explore the project

- [Research proposal](docs/proposal/README.md) covers the research questions and protocol.
- [Public report](docs/final-project.md) describes the method, aggregate results, and limitations.
- [Project context](PROJECT_CONTEXT.md) records the project handoff.

The benchmark cases, FAQ corpus, raw run artifacts, and rendered materials that contain case evidence are held in the private evaluation bundle.

## Measured results

| Metric on the 16 linked cases in Batches 2 and 3 | Static RAG | Self-Improving RAG |
| --- | ---: | ---: |
| Evidence Hit@2 (primary) | 4/16 | 12/16 |
| Evidence Hit@5 | 8/16 | 14/16 |
| Mean reciprocal rank | 0.276 | 0.705 |

The run recorded zero harm events across six controls under the benchmark’s harm rule. One control’s expected passage fell from rank 4 to 5, with no change in Hit@2. These results describe one run on a small synthetic benchmark.

## Verify and reproduce

Run the public checks from the repository root:

```sh
python3 -m unittest discover -s tests
```

Tests that need the private evaluation bundle skip when their inputs are absent. With authorized access to the bundle, place its `data/`, `artifacts/`, and presentation assets in their original locations. Run benchmark preflight, then use `uv` with `OPENAI_API_KEY` set to run both conditions. The run makes paid API calls, and generated anchors can vary between runs.

```sh
python3 preflight.py --benchmark data/benchmark-v4
uv run --python 3.12 --with openai==2.8.1 python paired_run.py run \
  --benchmark data/benchmark-v4 --output-dir artifacts/paired-run-v4-reproduction
```
