---
name: deal-enrichment
description: Enrich a list of companies (with name + website) with the fields needed for the Lean ranking algorithm — sector, sub-sector, funding stage, year founded, total equity funding, latest round amount, ARR/revenue, last round valuation, lead investor, AI flag, and agentic-AI flag — using Tracxn as the primary source and targeted web search to fill remaining gaps. Use this whenever the user wants to enrich a sourced company list, fill in missing fields ahead of ranking, or run gap-fill research on a batch of companies that already have names and websites. Always use this skill instead of ad hoc searching when populating these specific fields, since it encodes strict rules against false Tracxn matches, guessed values, and unreliable extractions. This skill assumes company + website are already available (e.g. from deal-sourcing) — it does not source companies itself, and it does not apply the ranking algorithm (use deal-ranking for that).
---

# Deal Enrichment

Take a list of companies (name + website) and populate the 11 fields the ranking algorithm needs, in two passes: Tracxn first (authoritative, matched via website), then targeted web search only for whatever Tracxn didn't resolve.

## Target fields

1. Sector
2. Sub-sector
3. Funding stage
4. Year founded
5. Total equity funding raised
6. Latest round amount
7. ARR / Revenue
8. Last round valuation
9. Lead investor
10. AI flag
11. Agentic-AI flag

Do not additionally track a `revenue_is_estimated` flag for this pipeline — it isn't consumed by the ranking algorithm, so skip it to keep the field set lean. (If this skill is ever reused for a different deliverable that does want it, that's a separate call — flag it to the user rather than adding it silently.)

Do not attempt to populate a "Serial Founder / Prior Exit" or "Strategic Technology Fit" field. Those are out of scope for this skill — they are judgment calls inferred from description/meeting-note text, not facts to be enriched, and are handled (if at all) downstream or manually.

## Precedence rule

**Tracxn runs first and wins.** Any field Tracxn successfully populates is final — do not re-search or second-guess it. Web search in Step 3 below only touches fields still empty after the Tracxn pass. Never overwrite a Tracxn-sourced value with a web search result.

---

## Step 1 — Match each company against Tracxn

Apply this matching procedure to every company before pulling any data.

### 1.1 Resolve by URL first

Since every input company already has a website (required — this skill does not look up websites; that happens upstream in `deal-sourcing`), use Tracxn's `resolve_entities` tool, which accepts up to 100 URLs per request and matches on domain rather than name string. This is the most reliable method and should always be tried first.

### 1.2 Fall back to name search only if URL resolution fails

Use `search_companies` with `filter.name`. Never search by name alone without a country filter — a single common name can return dozens of unrelated global companies. Always add `filter.country: ["India"]` (or the relevant country). This reduces but does not eliminate collisions.

### 1.3 Apply the corroboration rule before accepting any match

- **Single candidate:** Do not accept blindly. Sanity-check the candidate's sector and description against whatever context is available (source article, deck, website).
- **Multiple candidates:** Only accept if corroborated by an independent signal already available — matching investor, funding stage, description, location, website/domain, founder, or product category.
- **No candidate corroborated:** Mark **Ambiguous**, leave unmatched. Do not guess.
- **Description mismatch:** If the best/only candidate's description clearly contradicts what's known (wrong industry, wrong business model), mark **Rejected** and record why. Do not accept merely because it's the only result.

### 1.4 Handle stale IDs

If a URL resolves to a Tracxn ID that returns empty via `search_companies` with `filter.id`, the record is likely stale/merged/superseded:
1. Fall back to name search (1.2).
2. Identify the currently queryable ID.
3. Re-verify using the corroboration rules (1.3).
4. Accept only after corroboration.

### 1.5 Record a match status for every company

Every company gets exactly one status — never leave a company without one:

| Status | Meaning |
|---|---|
| Matched | Candidate accepted under 1.3; enrichment data pulled |
| Ambiguous | Multiple candidates, none corroborated |
| Rejected | Candidate found but contradicted by evidence |
| No match | No candidates returned |
| Not attempted | Skipped this pass — should be rare, flag for follow-up |

## Step 2 — Pull fields from matched companies

For every **Matched** company, pull as many of the 11 target fields as Tracxn has available. These are final values — do not re-verify against web search afterward.

## Step 3 — Targeted web search for remaining gaps

For every field still empty after Steps 1–2 (whether the company was Matched-but-partial, Ambiguous, Rejected, or No match), run focused searches. Only search for the specific empty fields — do not blanket-research a company that Tracxn already mostly covered.

### 3.1 Founded year
```
"[Company Name]" founded year
"[Company Name]" founded in
site:linkedin.com/company "[Company Name]" founded
```
Capture the founding year, not product launch year. Use launch year only as a clearly-labeled proxy if that's all that's available. Avoid subsidiary incorporation dates unless they match the relevant operating company.

### 3.2 Funding stage, total funding, latest round, lead investor
```
"[Company Name]" latest funding round amount date
"[Company Name]" raised funding led by
"[Company Name]" Series A OR Series B OR seed funding
```
- Exclude debt from total equity funding.
- Do not treat acquisition consideration, grants, IPO proceeds, or secondary transactions as equity funding.
- Do not treat rumored/planned rounds as completed.
- Prefer the latest completed, publicly announced transaction.
- If the amount is undisclosed, retain round name/date and leave amount unresolved.

**Lead investor specifically:**
```
"[Company Name]" funding "led by"
"[Company Name]" latest round lead investor
```
- Populate only when a source explicitly says "led by" / "co-led by," or an official announcement clearly identifies the sole investor.
- Do not confuse with: all participating investors, existing investors, anchor IPO investors, book-running lead managers, board members, founders/executives.
- Preserve multiple co-leads with a consistent delimiter (semicolons).

### 3.3 ARR / Revenue
```
"[Company Name]" annual revenue
"[Company Name]" ARR
"[Company Name]" FY2025 revenue
"[Company Name]" FY2024 revenue
"[Company Name]" financial statements revenue
```
- Prefer audited/filed annual revenue.
- Distinguish revenue from ARR, annualized run rate, GMV, bookings, customer revenue generated, funding received.
- Only search for this field when at least one is true: meaningful institutional funding, later-stage, has statutory filings, is a scaled consumer/enterprise business, or press explicitly mentions ARR/financial performance. Revenue is often private — don't burn searches chasing it for early-stage companies with no signal it's disclosed anywhere.

### 3.4 Last round valuation
```
"[Company Name]" valuation latest funding round
"[Company Name]" post-money valuation
"[Company Name]" valued at funding
```
- Prefer post-money valuation from the latest priced round.
- Use press-reported valuation only if company identity and transaction are clear.
- Never infer valuation from funding raised or from a revenue multiple.
- Never convert a valuation range into a point estimate.
- Treat rumored/proposed valuations cautiously — this field can drive a hard exclusion in the ranking algorithm (>$500M), so accuracy matters more here than for most fields.
- Only search when: a recent priced round is known, the company is late-stage, it's a known unicorn, or a funding article explicitly discusses valuation.

### 3.5 AI flag
Set **YES** when AI/ML is fundamental to the product or operating model — evidence: artificial intelligence, machine learning, generative AI, large language models, computer vision, speech/voice AI, AI-native software, model training/inference/evaluation.
Set **NO** when AI is not a meaningful product component.
Set **DEBATABLE** or **Unknown** when AI appears to be incidental marketing language or evidence is insufficient.

### 3.6 Agentic-AI flag
Set **YES** only when the product autonomously plans, decides, executes actions, or operates as an AI agent — evidence: AI agents, agentic workflows, autonomous agents, multi-agent systems, autonomous task execution, systems taking actions across applications/workflows.
Do not mark ordinary chatbots, analytics software, generative content tools, or basic automation as agentic without evidence of autonomous action.

### 3.7 Sector / Sub-sector
If Tracxn didn't resolve these (only likely for Ambiguous/No-match companies), infer from the general search pass and company description. Use an existing/standard sector taxonomy rather than inventing new labels.

## Step 4 — Extract, normalize, quality-control

**Require company-specific evidence.** Only extract a fact when the result clearly refers to the target company (domain, founders, product, or geography corroborates identity) and appears in company-specific context. Don't extract a number merely because it appears on a page containing the company's name.

**Rank competing evidence** when sources disagree: source authority → explicitness of statement → transaction/reporting date → entity-match confidence → actual vs. estimated. Source quality matters most for cumulative funding and founded year; recency matters most for latest-round fields.

**Normalize formats:**
```
Founded year: YYYY
Dates: YYYY-MM-DD
Monetary values: whole USD amounts without symbols or commas
Flags: YES / NO / DEBATABLE / Unknown
```
Examples: `$5.3M → 5300000`, `$125 million → 125000000`, `$1.4B → 1400000000`.

**Currency conversion:** if a defensible non-USD figure is available, convert using a documented exchange rate, record the rate source/date, and note the conversion. Never silently mix currencies within a USD-designated field.

**Protect existing values** (applies to the web-search pass on top of Tracxn, and to any re-run of this skill on a partially-enriched list):
```
If the baseline value is usable: keep it.
If the baseline value is unresolved and a reliable new value exists: insert it.
Otherwise: leave unresolved.
```
Never let a later, weaker search result overwrite a stronger earlier value — Tracxn values in particular are never overwritten by search.

**Handle duplicates/aliases:** propagate a trusted value only when rows clearly represent the same company. Don't merge unrelated companies sharing a short name. Flag ambiguous matches.

## Step 5 — Manual-review flags

Flag for review any extraction that produces: implausibly large/small values, a completely different sector than expected, a new value for a short/ambiguous company name, an investor name that's really a sentence fragment, total funding lower than the latest round amount, a valuation inconsistent with known funding history, or a description from another geography/industry. Reject collisions rather than letting them inflate the nominal fill rate.

## Step 6 — Output

One row per company with all 11 target fields, plus a **Match Status** column (from Step 1.5) and a brief **Enrichment Note** capturing anything worth flagging (estimates, conversions, ambiguity, what remains unresolved and why).

## Step 7 — Report back

- Count of companies by match status (Matched / Ambiguous / Rejected / No match / Not attempted)
- Field-by-field coverage (% populated) across the batch
- Any manual-review flags raised in Step 5
- Fields still blank after both passes, with reason where known

## Notes

- Never fabricate a number or an investor. Leave blank rather than guess.
- Do not touch the Serial Founder/Prior Exit or Strategic Technology Fit signals — out of scope for this skill.
