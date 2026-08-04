# Meeting Notes → Notion Pipeline

This project is the daily meeting-notes-to-Notion pipeline: a scheduled task that pulls the day's meetings (Granola, Zoom), classifies each one, and files a synthesized note into the right Notion page via the appropriate skill.

## Structure

- `scheduled-tasks/daily-meeting-notes-push-to-notion/SKILL.md` — the scheduled task prompt. Pulls today's meetings, classifies each (Expert call / Company meeting / Internal team meeting / Misc), archives the raw transcript, and routes to one of the skills below.
- `skills/expert-call-synthesis/` — turns an expert/channel-check call into a diligence-ready insight card.
- `skills/company-meeting-synthesis/` — turns a founder/portfolio company meeting into a structured note (insights, follow-ups, asks, red flags, contradiction check against company memory).
- `skills/team-meeting-synthesis/` — turns an internal team meeting into a structured note (decisions, tasks, follow-ups, pass-tracking).
- `skills/misc-meeting-synthesis/` — catch-all for company-relevant meetings that don't fit the other three (banker calls, vendor chats, secondhand color).

## Flow

1. Scheduled task fetches today's meetings and normalizes each into a transcript + notes package.
2. Classifies by title convention or content/attendees.
3. Archives the raw package to the Raw Meeting Notes Log in Notion.
4. Routes to the matching synthesis skill, which produces the note and files it on the company's (or team's) Notion page, with dedup and contradiction checks against existing notes.

```mermaid
flowchart TD
    A[Scheduled task runs] --> B[Pull today's meetings\nGranola + Zoom]
    B --> C[Normalize into\ntranscript + notes package]
    C --> D{Classify meeting}
    D -->|"EC | prefix or\ndiligence-depth 3rd party"| E[Expert call]
    D -->|"MTG | prefix or\nfounder/exec, operational"| F[Company meeting]
    D -->|"INT | prefix or\nTeam meeting, internal-only"| G[Internal team meeting]
    D -->|"Company-relevant,\ndoesn't fit above"| H[Misc]
    D -->|Ambiguous| I[Flag for manual review]

    C --> J[Archive raw transcript + notes\nto Raw Meeting Notes Log]

    E --> K[expert-call-synthesis skill]
    F --> L[company-meeting-synthesis skill]
    G --> M[team-meeting-synthesis skill]
    H --> N[misc-meeting-synthesis skill]

    K --> O[File card on company's\nExpert Calls page]
    L --> P[File note on company's\nMeeting Notes page]
    M --> Q[File note on Internal\nTeam Meetings page]
    M --> R[Pass-tracking:\nlog to Passed Companies DB]
    N --> S[File note on company's\nOther Notes page]

    O --> T[Dedup + contradiction\ncheck against existing notes]
    P --> T
    Q --> T
    S --> T
```
