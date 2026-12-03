# Project Proposal

This directory is the authoritative source for the research proposal. The offline comparison tests whether validated retrieval memory from earlier Tuya smart-camera cases changes evidence retrieval or diagnosis on unseen cases. See the [revised submission scope](10-work-plan-expected-outcomes-and-references.md#revised-submission-scope) and the [archived NotebookLM note](../archive/proposal.md) for historical context.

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
- [Public project report](../final-project.md)

## Confirmed Project Constraints

- Submission deadline is **November 29, 2026 at 11:00 ICT (Bangkok)**. The original plan was six weeks and approximately 30 hours. The API cap remains USD 20.
- Thirty frozen synthetic cases in three batches run offline in both conditions: eight Batch 1 sources, eight linked and four control Batch 2 cases, and eight linked and two control Batch 3 cases, over a fixed 271-row official Tuya FAQ KB.
- A researcher acting as technician verifies each gold diagnosis and expected official passage before the run. The fixed KB contains all expected evidence.
- After Batch 1 and Batch 2, a valid diagnosis with every expected passage missed triggers memory, whether or not the label is correct. Memory is cumulative, and validated anchors affect only the self-improving condition from the next batch, through a match threshold calibrated on development data.
- The primary metric is paired Evidence Hit@2 on linked later-batch cases. Secondary metrics are Hit@5, expected-passage rank, and MRR, plus a harm check on control cases. Audit logs track memory creation, validation, and later use.
- Deliverables are the presentation and offline back-office demo. Selected code may be adapted from Customer Support Agent.
- Live customer feedback, corrective memory, RAGAS, prompt tuning, fine-tuning, and production deployment are outside the submission scope.

## Items to Confirm Before Implementation

- Submission upload channel. The final report follows the midterm topics and will be prepared as HTML with PDF export.
- Tuya documentation reuse terms before any public distribution.
