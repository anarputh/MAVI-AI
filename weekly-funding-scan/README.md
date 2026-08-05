# Weekly Funding Scan — Scheduled Task Package

Contains the "weekly-company-scan" scheduled task and all skills it uses.

## Contents
- scheduled-task/weekly-company-scan/SKILL.md — the scheduled task definition (Stage 1-4 pipeline)
- skills/deal-sourcing — Stage 1: source India funding deals
- skills/deal-enrichment — Stage 2: enrich companies via Tracxn + web search
- skills/deal-ranking — Stage 3: apply Lean ranking algorithm (includes weights_config.json)
- skills/deal-airtable-push — Stage 4: push ranked output to Airtable
- skills/weights-validator — Pre-check: validates deal-ranking's weights_config.json

Note: the outputs/ folder in this session doesn't support deletion — an extra
weekly-company-scan-SKILL.md copy may appear alongside the zip; only the zip is needed.
