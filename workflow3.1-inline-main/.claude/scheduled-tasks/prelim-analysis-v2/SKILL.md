---
name: prelim-analysis-v2
description: Check if anything new has been dropped in and analyze
---

Check the Workflow 3.1 folder (C:\Users\Nikhil\OneDrive\MiraeHBS\workflow3.1-inline) for the
next company to process, using the workflow3-company-analysis skill's own Step 0 selection
logic (settle window is 5 minutes). A company is eligible if EITHER:

- NEW company — input files present, no `output\` folder yet, newest input file >5 min old; OR
- AUTO-REFRESH of an already-processed company — it has an `output\` folder and a loose input
  file newer than the last run has settled >5 min. Two modes, decided by `mm.refresh_mode`:
    - SUPPLEMENT (no `_archive` folder) — re-analyse ALL loose inputs (old + new), work out the
      latest info, and add a "What changed since last analysis" page (delta table + narrative)
      versus the previous run.
    - REPLACE (a `_archive` / `_archive-<label>` folder was created, old data room moved into it)
      — analyse ONLY the new loose files; no "What changed" page.
  Before analysing a refresh, call `mm.prepare_refresh` (it preserves the prior run under
  `_archived-<date>\` and returns the mode).

If one is eligible, run the workflow3-company-analysis skill on it end to end and stage the
results (CLEAN → `_ToSend` for Power Automate; NEEDS REVIEW → `_NeedsReview`). If nothing is
eligible, do nothing.