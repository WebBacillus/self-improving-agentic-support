# Repository Guidelines

The repository-wide instructions in `../AGENTS.md` apply first. Read `../PROJECT_CONTEXT.md` at the beginning of a new device or agent session. This file adds documentation-specific guidance for `docs/`.

## Project Structure & Module Organization

This repository currently contains proposal and presentation documentation for Self-Improving Agentic Support, a university research project. Application source code, tests, generated datasets, assets, and dependency manifests have not been added.

- `docs/proposal/`: authoritative source for the current proposal. Edit its numbered sections directly.
- `docs/archive/proposal.md`: historical NotebookLM-derived note, retained for reference only.
- `docs/proposal/README.md`: section index and unresolved editorial notes.
- `docs/proposal/01-*.md` through `10-*.md`: formatted sections covering objectives, architecture, data, evaluation, governance, and delivery.
- `docs/presentation-outline.md`: authoritative presentation structure and timing.
- `docs/presentation-prompt.md`: prompt for a slide-generation service.
- `docs/presentation-visual-prompts.md`: standalone prompts for non-text visual assets.
- `docs/presentation-speaker-notes-th.md`: Thai speaker notes.

This guide lives in `docs/AGENTS.md` and applies to documentation in this directory.

## Development & Validation Commands

Run these commands from the repository root:

- `rg --files docs`: list documentation files.
- `rg -n '^#{1,6} ' docs/proposal`: inspect heading structure.
- `git diff --check`: check tracked changes for whitespace errors.
- `git diff -- docs`: review documentation changes before committing.

There are currently no build, application startup, test, or lint commands configured. Review newly created files directly because unstaged, untracked files do not appear in `git diff`. Run `git status --short` during handoff so another device can distinguish tracked work from local-only files.

## Markdown Style & Naming Conventions

Use one descriptive H1 per file and sequential H2/H3 levels. Separate headings, paragraphs, and lists with blank lines. Indent nested list items to align with their parent content. Use fenced `text` blocks for ASCII diagrams and relative links for navigation.

Preserve numbered, lowercase, hyphenated section filenames, such as `07-required-data-and-data-sources.md`. Update the index when adding or renaming sections. No automatic formatter is configured.

## Documentation Checks

For proposal edits, use `docs/proposal/` as the source of truth and keep related sections consistent. Presentation files must follow the proposal rather than introduce a conflicting scope, result, metric, or schedule. Leave `docs/archive/proposal.md` as historical reference; it does not need to mirror current edits. Check local links, table alignment, balanced code fences, and Markdown previews. No testing framework or coverage threshold exists yet.

Keep schedules consistent with the confirmed **October 3–November 14, 2026** project period. Record unresolved factual or dataset discrepancies in the index’s editorial notes; distinguish proposed targets from measured results. Verify references before presenting them as validated sources.

## Context, Commit, and Pull Request Guidelines

If documentation changes affect the project direction, current phase, unresolved decisions, or immediate next actions, update `../PROJECT_CONTEXT.md` in the same handoff. Do not duplicate full proposal content in that context file.

Use concise, imperative commit subjects, for example `docs: align proposal milestones`.

Pull requests should identify affected sections, explain substantive changes, link relevant issues when available, and state validation performed. Include preview screenshots only when they clarify layout changes.
