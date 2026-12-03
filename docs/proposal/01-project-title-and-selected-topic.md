# Project Title and Selected Topic

## Project Title

**Thai:** วงจรป้อนกลับอัตโนมัติและหน่วยความจำประสบการณ์ร่วมสำหรับ Diagnostic RAG ที่ปรับปรุงตนเอง

**English:** Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

## Selected Topic

Generative AI and Retrieval-Augmented Generation for smart-security-camera customer-support diagnosis.

## Rationale for Topic Selection

Conventional RAG retrieves from a largely static corpus and does not automatically turn successful or failed interactions into knowledge for later cases. This project therefore focuses on the self-improvement mechanism itself. After Batch 1 and again after Batch 2, an automated evaluator identifies cases where every reference passage was missed from the passages supplied to the model, whether or not the diagnosis was correct. The system generates alternative customer queries linked to existing official evidence, validates the anchors, and makes accepted items available from the next batch. Model weights stay fixed. The experiment focuses on Tuya-compatible smart security cameras because they provide a bounded domain with recurring issues involving connectivity, recording, playback, and motion alerts. Market evidence indicates that security and access controls were the largest revenue-generating smart-home product segment in Thailand in 2024, although this does not establish that cameras alone had the highest number of buyers (Grand View Research, 2026). The project can be implemented as an offline proof of concept within approximately 30 working hours.

## Keywords

Automated Feedback Loop, Collective Experience Memory, Evidence-Linked Query Anchors, Self-Improving RAG, Smart Security Camera, Tuya
