# News Tracker Package (v2) — Portable / Dynamic-Root Edition

The same daily company/competitor news tracker and self-auditing eval task as `company-news-tracker-prompts`, repackaged as a portable bundle: instead of a hardcoded Notion database ID, every run resolves the shared **"MAVI team notes"** root by exact-title search first, so the same unmodified prompts work in any installer's own Notion workspace. Bundles in the two structural skills the tracker depends on to make that root — and the "Portfolio news tracker" database under it — exist in the first place.

## Flow

```mermaid
flowchart TD
    A[Scheduled task runs daily] --> R[Resolve 'MAVI team notes' root\nby exact-title search\ncreate if missing]
    R --> B[For each portfolio company\nand each named competitor]
    B --> C[Run 6 targeted searches per entity:\nnews, cap table, M&A,\nleadership, legal, business metrics]
    C --> D{Sub-brand exists?}
    D -->|Yes| E[Run 2 extra searches\non sub-brand name]
    D -->|No| F[Continue]
    E --> F
    F --> G[Filter to qualifying categories\n+ dedupe vs existing rows]
    G --> H["Log row to Portfolio news tracker DB\n(under the resolved root)"]

    I[news-tracker-prompt-eval\nruns separately] --> J[Pull rows logged\nin last 26 hours]
    J --> K[Recall check: lag_days > 2]
    J --> L[Precision check: is entity\nthe real subject?]
    K --> M[Classify into fixed\nfailure-mode taxonomy]
    M --> N{Pattern recurs >= 2x\nand unpatched?}
    N -->|Yes| O[Append ONE recall-only bullet\nto daily-company-news-tracker]
    N -->|No| P[No patch this run]

    Q[notion-notes-structure skill] -.provides root +.-> R
    S[notionmavi /command] -.reads same root\nfor ad-hoc Q&A.-> R
```

## Contents

- `scheduled-tasks/daily-company-news-tracker/SKILL.md` — the daily scan (portfolio companies + named competitors, 6 targeted search categories each, sub-brand rule, dedup against Notion). Same search logic as the v1 package, but resolves the "Portfolio news tracker" database via the "MAVI team notes" root rather than a hardcoded ID.
- `scheduled-tasks/news-tracker-prompt-eval/SKILL.md` — the recall/precision auditor described in `company-news-tracker-prompts`: reads rows logged in the last 26 hours, classifies misses into a fixed taxonomy, and self-patches the tracker's search strategy (recall side only, never the relevance filter) once a pattern recurs.
- `skills/notion-notes-structure/SKILL.md` — bootstraps the "MAVI team notes" root and everything under it (see the meeting-notes pipelines for the full structure it creates). The news tracker depends on this only for the root + "Portfolio news tracker" database existing; it doesn't touch the company-hub / meeting-notes side of that structure.
- `skills/notionmavi/SKILL.md` — the `/notionmavi` chat command for grounded, citation-backed Q&A over the same Notion workspace (including the Portfolio news tracker this package writes to). Not called by the scheduled tasks; it's a standalone, on-demand query tool that happens to read the same root and data.

## How this differs from `company-news-tracker-prompts`

Functionally the search strategy, categories, and eval/self-patch loop are identical. The difference is entirely in how the Notion destination is found: this package never references a fixed page/database ID, resolving "MAVI team notes" (and creating it if absent) the same way the meeting-notes pipelines do, which is what makes it safe to hand to a different installer's workspace unmodified.
