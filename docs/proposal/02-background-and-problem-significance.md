# Background and Problem Significance

## Background

Retrieval-Augmented Generation (RAG) gives a language model access to an external knowledge base rather than relying only on information stored in model parameters. This is useful for smart-security-camera support, where answers should be grounded in product documentation and troubleshooting procedures for camera connectivity, live viewing, recording, playback, and motion alerts. Security and access controls represented the largest revenue-generating segment of Thailand's smart-home market in 2024, providing a practical reason to focus the proof of concept on this category rather than several unrelated device types (Grand View Research, 2026).

However, a conventional RAG system does not automatically retain lessons from earlier interactions. If two cases describe the same underlying problem using different wording, the system may fail to retrieve the right passage or repeat the same incorrect diagnosis even when a related case was resolved earlier.

In this project, **collective experience memory** is a shared set of validated query anchors learned from earlier cases. Each anchor links an alternative way a customer might describe a symptom to an existing official KB passage. For example, wording about a working live view and missing event clips could be linked to a verified passage explaining motion detection in event-recording mode.

After Batch 1 and Batch 2, the evaluator compares the diagnoses and retrieved passage IDs with technician-verified references. A valid diagnosis with no expected passage retrieved triggers query generation, whatever the label, because the study measures retrieval. The validator checks the anchors against the official KB. Accepted anchors can help retrieve the original passages for unseen cases in later batches.

## Problem Statement

Although language-based memory and document expansion can help agents reuse experience and bridge query-document mismatch, an autonomous loop can also amplify its own errors. A generated anchor may link broad customer wording to an unsuitable passage, and an incorrect reference may send a case down the wrong route.

Prior work provides evidence for both the opportunity and the risk. Reflexion and ExpeL report that natural-language feedback and retrieved experience can improve later task performance without parameter updates (Shinn et al., 2023; Zhao et al., 2024). However, a critical survey of LLM self-correction concludes that intrinsic self-correction is generally unreliable without dependable external feedback (Kamoi et al., 2024). The project therefore uses gold diagnoses and passage references verified by the researcher before the experiment.

This project therefore investigates the complete loop: whether an automatic update can turn confirmed retrieval misses into validated anchors, and whether those anchors change evidence retrieval and diagnosis on unseen cases compared with Static RAG.

The practical motivation comes from the researcher's experience with two contrasting support channels: a human-operated channel that responded slowly and did not resolve the reported smart-home problem, and a chatbot-supported channel that produced a more useful resolution. This experience does not establish a general performance difference between humans and chatbots, but it identifies response quality and repeated diagnostic failure as a relevant problem for controlled investigation.

## Significance of the Study

The study provides an inspectable test of memory-based retrieval adaptation with fixed model weights. It records whether the automated update creates valid anchors, which Batch 2 cases retrieve expected passages, and whether the diagnoses change. Report gains, losses, and ties separately for retrieval and diagnosis.

The 20-case benchmark is intentionally small and offline. The findings apply to the studied cases and configuration.

The baseline run will establish which benchmark cases miss expected evidence. The proposal does not treat the researcher's experience as quantitative evidence and does not introduce unsupported operational statistics.
