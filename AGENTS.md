# Repository Agent Guide

This file applies to the entire repository. More specific `AGENTS.md` files may add instructions for their directories but must not contradict this guide.

## Start-of-Session Context

Before making substantive changes:

1. Read `PROJECT_CONTEXT.md` for the portable project handoff.
2. Read `docs/proposal/README.md` for the authoritative proposal index and confirmed constraints.
3. Read the relevant proposal or presentation files before editing them.
4. Check `git status --short` so uncommitted work from another device or session is not overwritten.

Do not rely on chat history, local absolute paths, or device-specific state as the only source of project context. Decisions needed across devices must be recorded in tracked repository files.

## Repository Purpose

This repository contains a university research proposal and planned prototype for an autonomous feedback loop that creates evidence-grounded collective experience memory for diagnostic RAG. The controlled experiment compares static RAG with self-improving RAG on frozen synthetic smart-camera support cases.

The project is currently documentation-first. Application code, tests, dependency manifests, and generated datasets have not yet been added.

## Sources of Truth

- `PROJECT_CONTEXT.md`: concise cross-device handoff, current phase, decisions, constraints, and next actions.
- `docs/proposal/`: authoritative proposal content.
- `docs/proposal/README.md`: proposal section index and confirmed project constraints.
- `docs/presentation-outline.md`: presentation structure and timing.
- `docs/presentation-prompt.md`: self-contained prompt for generating the slide deck.
- `docs/presentation-visual-prompts.md`: standalone prompts for raster visual assets.
- `docs/presentation-speaker-notes-th.md`: Thai speaker notes for the presentation.
- `docs/archive/proposal.md`: historical reference only; do not synchronize it with the current proposal.

If two current files conflict, treat the numbered proposal sections as authoritative and update the presentation or context files to match them.

## Cross-Device Handoff Rules

- Keep shared context repository-relative. Never record local home directories or machine-specific absolute paths.
- Never commit API keys, credentials, private customer data, generated secrets, `.env` files, or local tool caches.
- Before changing devices, review the diff, update `PROJECT_CONTEXT.md` when the project state changed, then commit and push the intended files.
- On the destination device, pull the branch before editing and recheck `git status --short`.
- Do not describe uncommitted local work as available on another device.
- Use Git history for completed work and `PROJECT_CONTEXT.md` for the current handoff. Do not use the context file as a detailed changelog.
- If a handoff includes unfinished work, record the exact file, current state, and next safe action under `Current State` and `Next Actions` in `PROJECT_CONTEXT.md`.

## Context Maintenance

Update `PROJECT_CONTEXT.md` only when at least one of these changes:

- project scope, research questions, experimental protocol, metrics, budget, or schedule;
- authoritative file locations or repository structure;
- current project phase or implementation status;
- unresolved decisions, blockers, or immediate next actions.

Keep the context concise and factual. Replace stale status instead of appending a running diary. Do not copy the complete proposal into it.

Before ending a substantive work session, verify that the context does not claim work is completed when it exists only locally or remains unverified.

## Editing and Validation

- Preserve existing user changes and avoid unrelated rewrites.
- Use one descriptive H1 per Markdown file and sequential heading levels.
- Use relative links inside repository documentation.
- Distinguish proposed targets from measured results. The experiment has not yet produced results.
- Keep the project title brand-neutral. Tuya-compatible smart cameras are the bounded experimental domain, not part of the general title.
- Use the [proposal work plan](docs/proposal/10-work-plan-expected-outcomes-and-references.md) for the current deadline and milestones.
- Run `git diff --check` before handing off documentation changes.
- Review untracked files explicitly because they do not appear in a normal `git diff`.

## Commit Guidance

Use concise imperative commit subjects, for example:

- `docs: add portable project context`
- `docs: refine presentation materials`
- `feat: add static RAG baseline`

Do not commit or push merely because a file was edited. Follow the user's explicit request for Git operations and report when changes remain local.

## Agent skills

### Issue tracker

Track issues and specs as Local Markdown under `.scratch/`. See the [issue tracker guide](docs/agents/issue-tracker.md).

### Triage labels

Use the default statuses from the [triage label guide](docs/agents/triage-labels.md).

### Domain docs

Use the single-context layout described in the [domain documentation guide](docs/agents/domain.md).
