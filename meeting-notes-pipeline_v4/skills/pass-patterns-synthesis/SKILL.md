---
name: "pass-patterns-synthesis"
description: "Read the Passed Companies database and synthesize a living \"Pass Patterns\" page showing how the team evaluates and declines companies — factor frequency, co-occurrence, trends over time, and qualitative themes. Use this when the person explicitly asks to refresh, update, or generate the pass patterns page. Do NOT run this on a schedule or as part of any other task — this is on-demand only, triggered by an explicit request."
---

# Pass Patterns Synthesis

## What this is for

The Passed Companies database captures every company the team has passed on, declined, deprioritized, or lost, with structured factors and free-text reasoning. On its own, that database is a log — useful for looking up one company, but not for seeing the shape of the team's decision-making across all of them. This skill reads across the whole database and writes a single synthesized page describing the patterns in *why the team says no* — not a log of individual entries, and not a claim about why the team says yes (this database has no equivalent record of investments made, so this skill cannot and should not speak to that).

**Scope is deliberately narrow: pass decisions only.** Don't extend this into general "how we evaluate companies" — that would overclaim what a database of declines can support.

## Row count

No minimum threshold — always produce the full synthesis, regardless of how many rows exist. State the row count and date range covered (earliest to latest Date decided) at the very top of the page every time, so the reader can judge reliability themselves rather than the skill deciding for them. If a section has too little data to say anything meaningful (e.g. co-occurrence with only 2-3 rows), say so briefly in that section rather than skipping the section or manufacturing a pattern.

## Sources

**Primary: Passed Companies database.** All quantitative sections below come from this database alone — treat this as arithmetic over structured fields, not judgment.

**Secondary: Internal Team Meetings.** Needed only for the Standing Exclusions section. Category-level rules the team has stated (e.g. "no further financial services investments in the current pipeline") are never tied to one company, so they never become a row in Passed Companies — they only exist in the meeting notes themselves. Search Internal Team Meetings for explicit standing rules or exclusions stated as team-wide direction, not individual company passes. Keep this section clearly separated from the database-derived sections, since it comes from unstructured text, not counted fields.

## Sections to produce

1. **Row count** — number of entries and date range covered (earliest to latest Date decided). Always first, always present, regardless of volume.

2. **Factor frequency** — count of how often each `Primary factors` tag appears across all rows (e.g. "Valuation: 8/22 · Founder responsiveness: 3/22"). Pure counting.

3. **Factor co-occurrence** — which factor tags tend to appear together on the same row. Call out any pairing that shows up disproportionately often, since that's often more informative than any single factor alone.

4. **Status split** — breakdown across Passed / Deprioritized / Ignoring for now / Lost / not selected, and whether particular factors skew toward one status over another (e.g. does Valuation tend to produce a hard Passed, or does it show up more with Deprioritized). Keep "Lost / not selected" visually and analytically separate from the others — this is not a decision the team made, and folding it in with Passed would misrepresent decision-making as an outcome the team chose.

5. **Tracked vs. new-company split** — using the `Tracked company` field, whether passes are mostly happening on fresh inbound or on companies that were already being actively evaluated.

6. **Trend over time** — factor frequency bucketed by quarter using `Date decided`. This is the section most likely to show drift (e.g. rising valuation sensitivity, a factor that mattered a year ago no longer appearing).

7. **Reiteration patterns** — companies with more than one row where `Decision type` = Reiteration, meaning the team has revisited and re-confirmed a pass on the same company more than once.

8. **Revisit conditions on file** — a simple roll-up of every non-blank `Revisit conditions` entry, as a scannable list of "things worth rechecking" the team has already flagged for itself.

9. **Qualitative themes from Reasoning** — read across the `Reasoning` field (not just the tags) for recurring specific logic the tags are too coarse to capture — e.g. multiple rows tagged "Founder responsiveness" but the actual text in most of them is specifically about non-response during diligence follow-up, not general communication style. This section should surface texture the counts above can't show, grounded in what rows actually say, not inferred.

10. **Standing exclusions** — category-level rules pulled from Internal Team Meetings per the Sources section above, presented separately from the database-derived sections with a note on where each one came from (meeting date).

## What NOT to include

- No recommendation about what criteria should change going forward. This page describes what the data shows about past behavior; it does not prescribe future behavior. That conclusion is the person's to draw, not this skill's to assert.
- No claims about why the team said *yes* to anything — there's no data source for that here.
- Don't pad thin sections. If a section has nothing meaningful to say at the current sample size (e.g. co-occurrence is meaningless with 10 rows), say so briefly rather than manufacturing a pattern from too little data.

## Output

Write to the page titled exactly **Pass Patterns**, which lives under the team's "MAVI team notes" root page (resolve both by exact-title search — see the `notion-notes-structure` skill for how the root and this page get found or created; no hardcoded ID for either). This page is **fully overwritten on every run** — unlike the append-only meeting notes and expert call logs, this page represents the current state of the pattern, not a history of every time it was generated. Do not preserve prior versions in the page content; the database itself is the historical record, this page is a current snapshot derived from it.

## When to run

On-demand only, triggered by an explicit request to refresh or generate the pass patterns page. Never run automatically as part of another skill or scheduled task. At low row counts, re-running this frequently will produce noisy churn rather than a stable signal — that's expected and fine, since the row count at the top of the page makes that visible rather than hidden.
