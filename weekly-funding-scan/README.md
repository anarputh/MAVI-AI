# Weekly Funding Scan — Scheduled Task Package

Every Monday at ~9:00 AM, this pipeline scans for India-based startup funding rounds (≥ ₹50 Cr) announced in the trailing 7 days, enriches each company with the fields the ranking algorithm needs, scores and bands them against the current pipeline, and pushes the ranked output to a single locked Airtable table.

## Flow

```mermaid
flowchart TD
    A["Scheduled task runs\nevery Monday ~9:00 AM"] --> B{Pre-check:\nweights-validator on\nweights_config.json}
    B -->|Fail| X["Stop before Stage 3\nreport validation errors\n(Stages 1-2 still complete)"]
    B -->|Pass| S1

    S1["Stage 1 — deal-sourcing\nRSS feeds + web fallback\n≥ ₹50 Cr, trailing 7 days"] --> S1a[Qualify, dedupe,\nresolve company website]
    S1a --> S2["Stage 2 — deal-enrichment\nmatch via Tracxn resolve_entities\n(by website, not name)"]
    S2 --> S2a["Fill 11 fields:\nsector, sub-sector, stage, year founded,\ntotal funding, latest round, ARR/revenue,\nvaluation, lead investor, AI/agentic flags"]
    S2a --> S2b{Field still empty\nafter Tracxn?}
    S2b -->|Yes| S2c[Targeted web search\nTracxn always wins on conflict]
    S2b -->|No| S3
    S2c --> S3["Stage 3 — deal-ranking\nLean v10.2 algorithm"]
    S3 --> S3a[Read weights_config.json fresh\nscore against current full pipeline]
    S3a --> S3b[Output: Final Score,\nBand, Rank]
    S3b --> S4["Stage 4 — deal-airtable-push"]
    S4 --> S4a{Destination base/table\nconfigured?}
    S4a -->|No| Y[Skip Stage 4 only\nreport Stages 1-3]
    S4a -->|Yes| S4b[Map fields, infer Sector/Sub Sector,\nconvert $M units, dedupe]
    S4b --> S4c["Write rows to locked base/table\n(hard-blocked from 6 other bases)"]
    S4c --> R[Post one consolidated\nchat summary, all stages]
```

## Contents

- `scheduled-task/weekly-company-scan/SKILL.md` — the scheduled task definition. Runs the pre-check, then Stages 1–4 in strict order, each stage's output feeding the next with no re-derivation. Posts one consolidated report at the end (counts, match/coverage rates, band distribution, dedup/skip decisions, and the final ranked table).
- `skills/deal-sourcing/SKILL.md` — Stage 1: pulls India startup funding news from a fixed set of RSS feeds (Inc42, Entrackr, YourStory, TechCrunch India, VCCircle, ET Startups) with web-search fallback when a feed fails, qualifies rounds against the ≥ ₹50 Cr threshold, dedupes, and resolves each company's official website. Deliberately produces only name + website — no other fields.
- `skills/deal-enrichment/SKILL.md` — Stage 2: matches each sourced company against Tracxn by website (more reliable than name matching), pulls the 11 fields the ranking algorithm needs wherever Tracxn has them, and falls back to targeted web search only for fields still empty — Tracxn values always take precedence on conflict.
- `skills/deal-ranking/SKILL.md` — Stage 3: applies the Lean v10.2 ranking algorithm to the enriched batch using `weights_config.json`, scoring against the current full pipeline (not a recompute) to produce Final Score, Band, and Rank per company.
- `skills/deal-airtable-push/SKILL.md` — Stage 4: pushes the ranked rows into the one Airtable base/table hard-locked into its own config, with field mapping, Sector/Sub Sector inference, unit conversion, and dedup — hard-blocked from writing to six other known bases (including the master "Privates Pipeline") regardless of config.
- `skills/weights-validator/SKILL.md` — pre-check run before Stage 3: confirms `weights_config.json` has all required keys, no negative weights, and that each stage's component weights sum to 100%. A failure here halts Stages 3–4 for the run but not Stages 1–2.

## Guardrails baked into the pipeline

Every stage leaves a field blank rather than fabricating a number, investor, website, or score. Only Stage 4 is permitted to write anywhere external, and only to the single base/table locked into `deal-airtable-push`'s config — that skill additionally hard-blocks six specific bases (including the master Privates Pipeline table) no matter what its config is ever set to. A failed pre-check or an unconfigured Airtable destination degrades the run gracefully (skips only the affected stage) rather than failing the whole pipeline.

Note: the outputs/ folder in this session doesn't support deletion — an extra
weekly-company-scan-SKILL.md copy may appear alongside the zip; only the zip is needed.
