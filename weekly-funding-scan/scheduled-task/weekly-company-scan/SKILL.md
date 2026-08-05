---
name: weekly-company-scan
description: Looks for recently funded companies form the previous week
---

Weekly India Funding Scan → Enrichment → Ranking → Airtable Push

Every Monday at ~9:00 AM, run the following pipeline in order. Each stage's output feeds directly into the next — do not skip a stage or re-derive its output by hand.

Pre-check
Before Stage 3, run the weights-validator skill against deal-ranking's bundled weights_config.json. If it fails, stop before Stage 3, report the validation errors in the chat summary, and do not produce a ranking output — Stages 1 and 2 can still complete and be reported.

Stage 1 — Source (deal-sourcing skill)
Find every disclosed India-based (or India-focused) funding round announced in the trailing 7 days meeting the ≥ ₹50 Cr threshold, per that skill's window/qualification/dedup rules. For each qualifying company, resolve its official website. Output: company name + website, plus qualification metadata (Week Of, round identifier, sources, primary URL).

Stage 2 — Enrich (deal-enrichment skill)
Pass the Stage 1 output in. Match each company against Tracxn (via website), pull the 11 target fields wherever Tracxn has them, then run targeted web search only for fields still empty afterward. Tracxn values always win — never let web search overwrite a Tracxn-sourced value. Every company ends this stage with a Match Status (Matched / Ambiguous / Rejected / No match / Not attempted).

Stage 3 — Rank (deal-ranking skill)
Pass the Stage 2 output in. Read weights_config.json fresh (don't assume prior values). Rank this batch against the current full pipeline — do not attempt a full pipeline recompute unless explicitly asked. Output: Final Score, Reranked Band, and Rank per company.

Stage 4 — Push to Airtable (deal-airtable-push skill)
Pass the Stage 3 output in. Push each ranked company into the Airtable base + table locked into the deal-airtable-push skill's config (currently appJ5mvoSOWkcF16J / tblaPpJp5KzqAIzad — "Weekly Funding Scan - New Deals V2"), using that skill's field mapping, Sector/Sub Sector closest-match inference (fallback: Other/Others), $M unit conversion for ARR/Revenue and Last Round Valuation, and that skill's own deduplication rules. If the skill's destination config is ever unset, stop this stage, report that the Airtable push was skipped for that reason, and do not attempt to write anywhere else — Stages 1–3 can still complete and be reported.

Reporting
Post one consolidated chat summary covering all stages:
- Stage 1: count of qualifying companies, count with resolved websites, feed failures, ambiguous qualification calls
- Stage 2: match status breakdown, field-by-field coverage %, any manual-review flags
- Stage 3: band distribution, any hard exclusions, any components that fell back to a default (missing pricing inputs, missing Strategic Tech Fit description text, fewer than 2 stage peers, etc.) — list which companies and which component
- Stage 4: rows created vs. updated vs. failed, any Sector/Sub Sector fallbacks to Other/Others, any companies skipped, any dedup merges or borderline matches flagged
- Pre-check: pass/fail, and validation errors if it failed
- The final ranked table, sorted by Rank (best first)

Guardrails
- Never fabricate a number, investor, website, or field value at any stage — leave blank rather than guess, per each skill's own rules.
- Stage 4 is the only stage permitted to write anywhere external, and only to the single base + table locked into deal-airtable-push's config — no other write destination, in Airtable or elsewhere, is permitted at any stage.
- deal-airtable-push additionally hard-blocks writes to six known bases regardless of its config: Privates Pipeline (appFEBp6wdrNob7eJ), Investors Pipeline (appiIU5lMJABhyvHI), two Untitled Bases (appAKa3pcCDG1pcTw, appKG2QAfg21ur4XF), Weekly Funding Scan — New Deals (exact) (appj9YulYS8ZPcJO8), and Weekly Funding Scan — New Deals (apprwRmwZMCjnDaIV).
- Do not write to the master "Privates Pipeline" table under any circumstances, regardless of what deal-airtable-push's config is ever set to.

Repeats: Every Monday at ~9:00 AM
