---
name: team-meeting-task-routing-defaults
description: Reference skill listing standing default-owner rules for routing tasks to team members by company or topic, for use when a task has no explicit named owner in the source transcript. Consulted by meeting-synthesis skills (currently team-meeting-synthesis) when populating an "Assigned Tasks" subsection. Use this whenever a task needs a default owner assigned based on which company or topic it concerns, or when the user asks to view, add, or edit the routing rules themselves.
---

# Task Routing Defaults

## What this is for

Not every task in a meeting names an owner, but many are predictable anyway — a Snabbit-specific task is going to land with whoever owns Snabbit, regardless of who happened to raise it. This skill is a standing lookup table of those defaults, so synthesis skills can assign an owner without guessing and without re-deriving "who usually handles this" every time.

This is a reference skill, not a standalone workflow — it doesn't run on its own. It's consulted by another skill (e.g. team-meeting-synthesis) partway through building its own note.

## Current rules

| # | Scope | Default owner |
|---|-------|----------------|
| 1 | Snabbit | Shikha |
| 2 | Atomberg (Atomberg Technologies / Atomberg Innovations — same hub) | Shikha |
| 3 | The Pant Project | Ashish |
| 4 | Legal / regulatory / compliance topics (any company) | Vaidehi |

More rules will be added over time — this table is expected to grow, not to be exhaustive as-is.

## How to apply

1. **Explicit naming always wins.** Only consult this table for a task that has no named owner in the transcript itself.
2. **Match on substance, not passing mention.** The task has to actually concern the company/topic — a task that only tangentially name-drops Snabbit while being about something else isn't a match.
3. **One clean match** → assign that owner, tag the task `(default routing)`.
4. **Multiple matches, same owner** → assign normally, no conflict.
5. **Multiple matches, different owners** (e.g. a legal task specifically about Atomberg matches both rule 2 → Shikha and rule 4 → Vaidehi) → do not guess. Write it as a flagged line: *"Routing conflict — [task] — matches [rule → Person] and [rule → Person], needs manual assignment."*
6. **No match at all** → leave the task unassigned; it goes in the calling skill's regular unattributed task list, not here.

## Extending these rules

New rules follow the same shape: `[company or topic] → [default owner]`. When the user gives a new rule, add it as a new row to the table above rather than keeping a separate running list — this table is the single source of truth for routing defaults.
