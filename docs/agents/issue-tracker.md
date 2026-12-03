# Issue Tracker

Use Local Markdown in `.scratch/<effort>/` for this repository's issues and specs.

## Issues and Specs

- Put the spec in `.scratch/<effort>/spec.md`.
- Put each implementation issue in its own file at `.scratch/<effort>/issues/<NN>-<slug>.md`. Number issues from `01`.
- Record triage in the issue's `Status:` line using the [triage labels](triage-labels.md).
- Append issue discussion under `## Comments`.

When a skill publishes an issue, write its Markdown file in the effort directory. When a skill fetches an issue, read the specified file.

## Wayfinding Operations

- **Map.** Use `.scratch/<effort>/map.md` with label `wayfinder:map`. Keep one child file per decision under `issues/`.
- **Child ticket.** Record `Type:`, the matching `wayfinder:<type>` label, and `Status: open`, `claimed`, or `resolved`. Use the Wayfinder status vocabulary for these tickets.
- **Blocking.** List prerequisite issue numbers as `Blocked by: NN, NN`. A child is unblocked when every prerequisite is resolved.
- **Frontier.** Scan open, unblocked, unclaimed children in numeric order.
- **Claim.** Save `Status: claimed` and the assignee before working the ticket.
- **Resolve.** Record the decision under `## Answer`, set `Status: resolved`, and add a linked summary to the map's *Decisions so far*.
