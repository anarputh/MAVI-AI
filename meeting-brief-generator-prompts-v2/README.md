# Meeting Brief Generator — Prompt Package (v2)

A scheduled task that runs every 6 hours, finds upcoming meetings with tracked companies on the calendar, compiles a prioritized pre-meeting brief grounded strictly in Notion (no web search), independently verifies that brief, repairs it if flagged, and logs it to the "Meeting Briefs" Notion database as a pending-send item.

## Flow

```mermaid
flowchart TD
    A["Scheduled task runs 4x/day\n(8am, 2pm, 8pm, 2am)"] --> B[Check Google Calendar\nfor events in next 6 hours]
    B --> C[Fetch tracked company list\nfrom Notion 'Companies' page]
    C --> D{Event matches a\ntracked company?\ntitle or attendee domain}
    D -->|No| E[Do nothing this run]
    D -->|Yes| F{Already in\nMeeting Briefs DB\nsame Company + time?}
    F -->|Yes| G[Skip]
    F -->|No| H[meeting-brief skill:\ncompile brief from\nMeeting Notes, Other Notes,\nExpert Calls, Internal flags]
    H --> I[meeting-brief-qa skill:\nisolated re-check against\nsource Notion pages]
    I --> J{PASS or FLAGGED?}
    J -->|PASS| K[Proceed with brief as-is]
    J -->|FLAGGED| L[meeting-brief-repair skill:\nfix exactly the issues QA named]
    L --> M[Re-run meeting-brief-qa once\non the repaired brief]
    M --> K
    K --> N["Write row to Meeting Briefs DB\nStatus = Pending send"]
```

## Contents

- `generate-meeting-briefs---6-hrs/SKILL.md` — the scheduled task. Runs 4x daily, checks the next 6 hours of calendar events, matches against the tracked-company list (Notion "Companies" page, excluding the template), dedupes against existing brief rows, then calls the skills below in sequence for each new match.
- `meeting-brief/SKILL.md` — compiles the actual brief: confirms the meeting, pulls all Granola calls (company meetings + expert/channel calls) since the last touchpoint, and produces a prioritized list of open items — grounded only in that company's own Notion pages, never web search or general knowledge.
- `meeting-brief-qa/SKILL.md` — an isolated second pass that verifies a just-generated brief against its source Notion pages before it's logged: checks fact-traceability, completeness, window logic, and provenance-label accuracy (independently corroborated vs. internally discussed vs. single source). Always run as a fresh call, never a continuation of the brief-generation call.
- `meeting-brief-repair/SKILL.md` — only invoked when QA returns FLAGGED. Fixes exactly the issues QA itemized, nothing more, then hands back to a fresh QA re-run to confirm the fix.
- `expert-call-synthesis/SKILL.md` — used indirectly: the source material `meeting-brief` draws "Expert Calls" content from is produced by this skill (see the meeting-notes pipelines), which turns one raw expert/channel-check transcript into a diligence-ready insight card.

## Why QA and repair are separate calls

`meeting-brief-qa` never runs as a continuation of the same call that wrote the brief — it re-fetches the source pages itself, so it can't inherit a mistaken assumption from the drafting step. `meeting-brief-repair` only ever fixes what QA explicitly flagged (never invents additional fixes), and its output always goes back through one more isolated QA pass before being treated as final. This three-step check keeps a single bad grounding assumption from silently making it into the logged brief.
