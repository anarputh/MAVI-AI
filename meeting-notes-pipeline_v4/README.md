# Meeting notes pipeline — Notion note-taking system

This bundle is the full set of skills and the scheduled task prompt that turn
recorded meetings (Granola/Zoom) into structured Notion notes, filed under a
per-company hub, an Internal Team Meetings log, and a Passed Companies
database. None of it depends on a specific person's Notion workspace — every
page/database is found by exact-title search, not a hardcoded ID, so it's
safe to install as-is.

## Flow

```mermaid
flowchart TD
    Z[Scheduled task runs] --> R["Resolve 'MAVI team notes' root\nby exact-title search\n(notion-notes-structure creates\nit + everything below if missing)"]
    R --> A[Pull today's meetings\nGranola + Zoom transcripts + notes]
    A --> B[Normalize into\ntranscript + notes package]
    B --> C{Classify meeting}
    C -->|"EC | prefix / diligence-depth\n3rd party call"| D[Expert call]
    C -->|"MTG | prefix / founder,\nexec, operational"| E[Company meeting]
    C -->|"INT | prefix / 'Team meeting' /\ninternal-only"| F[Internal team meeting]
    C -->|Company-relevant,\ndoesn't fit above| G[Misc]
    C -->|Ambiguous| H[Flag for manual review]

    B --> I["Archive raw transcript + notes\nto Raw Meeting Notes Log\n(under the root)"]

    C --> J{Company hub exists?\nfuzzy match under Companies}
    J -->|New company| K[notion-notes-structure creates\nnew hub from template]
    J -->|Matched| L[Proceed with hub]
    K --> L

    D --> M[expert-call-synthesis]
    E --> N[company-meeting-synthesis]
    F --> O[team-meeting-synthesis]
    G --> P[misc-meeting-synthesis]

    M --> Q[File card on company's\nExpert Calls page + contradiction table]
    N --> S[File note on company's\nMeeting Notes page]
    O --> T[File note on\nInternal Team Meetings page]
    O --> U[Pass-tracking:\nlog to Passed Companies DB]
    P --> V[File note on company's\nOther Notes page]

    W["/notionmavi command\n(on-demand, separate from scheduled task)"] -.reads same root.-> R
    X["pass-patterns-synthesis\n(on-demand only)"] -.reads Passed Companies DB.-> U
```

## The one thing every installer needs to know: "MAVI team notes"

Everything this system manages lives under a single page titled exactly
**MAVI team notes**, in *your own* Notion workspace. You don't need to
create it yourself — the first time any of these skills or the scheduled
task runs, it searches for a page with that exact title and creates it
(as a new top-level page) if it isn't there yet. Every other piece
(Companies, Internal Team Meetings, Passed Companies, Pass Patterns, Raw
Meeting Notes Log, and each company's hub) is then found or created
underneath that root — never at the top level directly, and never by a
hardcoded page ID.

Two people installing this bundle in two separate Notion workspaces will
each end up with their own "MAVI team notes" page, and the two systems
never interact — this is what makes the same, unmodified skills safe to
hand to a whole team.

If a workspace ever ends up with more than one page titled exactly "MAVI
team notes" (e.g. created by hand before running this pipeline, then
again automatically), the skills will stop and flag it rather than
guessing which one is the real root — that has to be resolved manually
(rename or delete the duplicate) before continuing.

## What's in here

`skills/` — install each of these as a skill (via "Save skill" or your
platform's equivalent):

- **notion-notes-structure** — bootstraps the Notion structure itself,
  starting with the "MAVI team notes" root (Companies page, a new
  company's hub + sub-pages, Internal Team Meetings + Passed Companies +
  Pass Patterns, Raw Meeting Notes Log). Has bundled asset files
  (`skills/notion-notes-structure/assets/`) with the exact page templates
  and database schemas — keep that folder together with its SKILL.md.
- **expert-call-synthesis** — turns one expert/channel-check call into a
  diligence card.
- **company-meeting-synthesis** — turns one routine company touchpoint into
  a lightweight note.
- **team-meeting-synthesis** — turns one internal team meeting into a
  structured note (decisions, tasks, pass-tracking, etc.). Files to the
  Internal Team Meetings page under the "MAVI team notes" root.
- **misc-meeting-synthesis** — catch-all for company-relevant meetings that
  don't fit the other three (banker calls, co-investor chats, etc.).
- **pass-patterns-synthesis** — on-demand only; synthesizes the Pass
  Patterns page (under the root) from the Passed Companies database. Never
  run automatically.
- **notionmavi** — the `/notionmavi` chat command for grounded Q&A over your
  Notion workspace. Not called by the scheduled task, but part of the same
  system, resolves the same "MAVI team notes" root, and uses the same
  page/database anchors underneath it.
- **team-meeting-task-routing-defaults** — standing default-owner rules
  `team-meeting-synthesis` consults when a task has no named owner. You'll
  likely want to edit this one to reflect your own team's names/rules before
  relying on it — the version included here reflects one specific team's
  routing, not a generic default.

`scheduled-tasks/daily-meeting-notes-push-to-notion.md` — the prompt for a
scheduled task that pulls each day's meetings and files them via the skills
above, starting by resolving the "MAVI team notes" root. Set this up as a
scheduled/recurring task in your own environment (see the frontmatter in
that file for the suggested cadence). One line in it is workspace-specific
— a company-name alias rule — edit that to your own team's known aliases
(or remove it) before running.

## Setup order for a brand-new workspace

1. Install all the skills in `skills/`.
2. Set up the scheduled task from `scheduled-tasks/daily-meeting-notes-push-to-notion.md`,
   adjusting the alias-rule line and cadence to your own team.
3. Run it once (or trigger it manually) against a day that has at least one
   meeting. The first run will create "MAVI team notes" and everything else
   it needs underneath it, the first time each piece is actually required —
   you don't need to pre-create any pages or databases in Notion yourself.
