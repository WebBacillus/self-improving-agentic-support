# Background and Problem Significance

## Background

Retrieval-Augmented Generation (RAG) gives a language model access to an external knowledge base rather than relying only on information stored in model parameters. This is useful for smart-security-camera support, where answers should be grounded in product documentation and troubleshooting procedures for camera connectivity, live viewing, recording, playback, and motion alerts. Security and access controls represented the largest revenue-generating segment of Thailand's smart-home market in 2024, providing a practical reason to focus the proof of concept on this category rather than several unrelated device types (Grand View Research, 2026).

However, a conventional RAG system does not automatically retain lessons from earlier interactions. If two cases describe the same underlying problem using different wording, the system may fail to retrieve the right passage or repeat the same incorrect diagnosis even when a related case was resolved earlier.

In this project, **collective experience memory** is the operational name for a shared collection accumulated from evaluated interactions across multiple support cases. It contains two layers:

1. **Retrieval memory:** grounded synthetic Q&A anchors and query variations linked to an existing official KB passage. These help later customer wording match the appropriate evidence.
2. **Corrective memory:** evidence-backed instructions describing a misleading cue, an earlier wrong diagnosis, and the preferred diagnosis.

It is collective because later cases can retrieve knowledge distilled from many earlier interactions. It is not merely stored conversation history. For example, a corrective item may state:

> When a camera has no event recordings, do not diagnose an SD-card failure solely from the missing video; first check whether motion detection and event recording are enabled.

After each batch, deterministic outcome checks and selected RAGAS metrics provide feedback signals. A feedback router chooses an improvement action: generate grounded query variations when retrieval should be strengthened, generate a corrective instruction when the right evidence was retrieved but the diagnosis was wrong, or quarantine unsupported outputs. Automated validators check schemas, label and evidence identifiers, exact evidence spans, and near-duplicates before accepted items enter the shared vector collection. At inference time, the next batch can retrieve both official KB passages and relevant experience memory without fine-tuning model parameters.

## Problem Statement

Although language-based memory and document expansion can help agents reuse experience and bridge query-document mismatch, an autonomous loop can also amplify its own errors. A generated Q&A pair may contain unsupported information, a corrective instruction may overgeneralize, and an automated evaluator may route the case incorrectly.

Prior work provides evidence for both the opportunity and the risk. Reflexion and ExpeL report that natural-language feedback and retrieved experience can improve later task performance without parameter updates (Shinn et al., 2023; Zhao et al., 2024). However, a critical survey of LLM self-correction concludes that intrinsic self-correction is generally unreliable without dependable external feedback (Kamoi et al., 2024). This motivates the project's use of gold diagnosis labels and cited KB evidence when constructing corrective instructions.

This project therefore investigates the complete loop: whether evaluated interactions can be routed automatically into valid, evidence-backed memory actions, and whether memory accumulated after one batch improves performance on later unseen batches compared with an otherwise identical static RAG system.

The practical motivation comes from the researcher's experience with two contrasting support channels: a human-operated channel that responded slowly and did not resolve the reported smart-home problem, and a chatbot-supported channel that produced a more useful resolution. This experience does not establish a general performance difference between humans and chatbots, but it identifies response quality and repeated diagnostic failure as a relevant problem for controlled investigation.

## Significance of the Study

The study provides a focused test of memory-based adaptation without model fine-tuning. Its contribution is an inspectable comparison rather than a production deployment claim. The result will show:

- whether the autonomous router and validators can create grounded retrieval and corrective memory without human approval during the loop;
- whether accumulated memory produces a learning trend across successive unseen batches;
- whether retrieval improvements and corrective instructions reduce repeated errors without degrading diagnosis accuracy or faithfulness; and
- which automatically generated memory items help, have no effect, or introduce new errors.

The experiment is intentionally small and offline so that it can be completed within approximately 30 working hours over six weeks.

Evidence about the frequency of repeated errors in the synthetic Tuya support dataset will be established through the baseline run. The proposal does not treat the researcher's experience as quantitative evidence and does not introduce unsupported operational statistics.
