# Project Proposal

This directory (`docs/proposal/`) is the authoritative source for the current proposal. The proposal defines a 30-hour offline experiment on an autonomous feedback loop that converts evaluated Tuya smart-camera support interactions into collective experience memory and measures whether performance changes across successive unseen batches. The [archived NotebookLM note](../archive/proposal.md) is retained for historical reference and is not maintained alongside these sections.

1. [Project Title and Selected Topic](01-project-title-and-selected-topic.md)
2. [Background and Problem Significance](02-background-and-problem-significance.md)
3. [Project Objectives and Research Questions](03-project-objectives-and-research-questions.md)
4. [Scope, Target Users, and Stakeholders](04-scope-target-users-and-stakeholders.md)
5. [Related Work and Literature Review](05-related-work-and-literature-review.md)
6. [AI Application Approach and System Development Framework](06-ai-application-approach-and-system-development-framework.md)
7. [Required Data and Data Sources](07-required-data-and-data-sources.md)
8. [Key Performance Indicators and Success Metrics](08-kpis-and-success-metrics.md)
9. [Ethics, Privacy, Security, and Responsible AI](09-ethics-privacy-security-and-responsible-ai.md)
10. [Work Plan, Expected Outcomes, and References](10-work-plan-expected-outcomes-and-references.md)

## Supporting Document

- [Project Glossary](glossary.md)

## Confirmed Project Constraints

- Project period: **October 3–November 14, 2026**.
- Available effort: approximately **5 hours per week for six weeks (30 hours total)**.
- Evaluation mode: controlled offline comparison with no live users.
- Data source: synthetic two-agent conversations grounded in official Tuya support and developer documentation.
- Primary system contribution: an autonomous feedback router, grounded Q&A generator, corrective-memory writer, validator, and shared vector collection.
- Primary comparison: static RAG versus self-improving RAG over the same three sequential case batches.
- Dataset size: 24 frozen cases in three batches of eight, with later cases containing unseen variants of earlier diagnostic patterns.
- Evaluation: exact diagnosis scoring, evidence retrieval checks, and selected RAGAS metrics.
- Planned work: 27 hours with 3 hours of reserve time.
- Resources: personal computer, existing OpenAI API access, and a USD 20 API budget cap.
- Required submission artifacts: proposal/report and offline demo; no packaged source-code repository is currently required.
- No DSPy, prompt optimization, fine-tuning, live-user feedback, production deployment, or secondary experiment.

## Items to Confirm Before Implementation

- Evidence supporting the practical problem statement.
- Confirmation that the OpenAI API account can access the proposed pinned model.
- Confirmation of Tuya documentation terms before any generated dataset is shared publicly.
