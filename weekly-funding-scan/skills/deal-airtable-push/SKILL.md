---
name: deal-airtable-push
description: Push a ranked deal-ranking output (Rank, Sector, Sub Sector, ARR/Revenue, Last Round Valuation, Lead Investor, Website, Primary URL, Week Of, Company) into the single configured Airtable staging table. Use this whenever the user wants to push, sync, or write scheduled-task/deal-ranking output rows into Airtable. Do NOT use this skill for any other Airtable base or table — it is hard-locked to one destination, configured below. If that destination is not yet configured, this skill's only job is to ask the user for it and stop.
---

# Deal → Airtable Push

Writes rows from the deal-ranking pipeline's final output into one, and only one, Airtable base + table. This skill does not source, enrich, or rank companies — it assumes a completed ranked output (per the `deal-ranking` skill) is already available in the conversation.

## 0. Locked destination (must be configured before this skill does anything else)

```
ALLOWED_BASE_ID:  appJ5mvoSOWkcF16J   (Weekly Funding Scan - New Deals V2)
ALLOWED_TABLE_ID: tblaPpJp5KzqAIzad   (Weekly Funding Scan)
```

**Hard rule — read this before anything else:**
This skill may only read from or write to the exact `ALLOWED_BASE_ID` / `ALLOWED_TABLE_ID` pair configured above. Not "a base like this one," not "a base with a similar name," not any other base in the user's Airtable account — only this exact pair, once it has been filled in by the user.

- If `ALLOWED_BASE_ID` or `ALLOWED_TABLE_ID` is still `<NOT SET>`: do not call `list_bases`, `list_tables_for_base`, `get_table_schema`, `list_records_for_table`, `search_records`, or any other Airtable tool. Ask the user for the base and table (or a base/table name to resolve), tell them you'll only ever touch that one destination, and stop. Do not proceed with a push, a schema check, or a "let me just look around first."
- Once configured, every Airtable tool call in this skill must pass exactly this `baseId` / `tableId`. Before every write, re-confirm the `baseId` in the call matches `ALLOWED_BASE_ID` exactly — never pass a different base ID even if the user pastes one mid-conversation without you having updated this file first.
- If the user gives you a *different* base or table than what's configured here (whether by name, ID, or URL), do not write to it. Tell them this skill is locked to the configured destination and that changing it means editing this file's config block first — do not silently redirect the write.
- This restriction applies even to read-only calls (dedup checks, schema checks) — the lock is on the base, not just on writes.

**Explicit blocklist — never write to any of these, regardless of what `ALLOWED_BASE_ID` is ever set to:**

| Base Name | Base ID |
|---|---|
| Privates Pipeline | `appFEBp6wdrNob7eJ` |
| Investors Pipeline | `appiIU5lMJABhyvHI` |
| Untitled Base | `appAKa3pcCDG1pcTw` |
| Untitled Base | `appKG2QAfg21ur4XF` |
| Weekly Funding Scan — New Deals (exact) | `appj9YulYS8ZPcJO8` |
| Weekly Funding Scan — New Deals | `apprwRmwZMCjnDaIV` |

This list is a hard-coded belt-and-suspenders check on top of the allowlist above, not a substitute for it — the allowlist (only `ALLOWED_BASE_ID`/`ALLOWED_TABLE_ID` may be written to) is the actual permission model. This blocklist exists so that even a mistaken or malicious edit to `ALLOWED_BASE_ID` that happens to match one of these known-bad bases is caught by a second, independent check before any write executes. If `ALLOWED_BASE_ID` is ever set to a value on this list, refuse the write, do not proceed, and tell the user this base is explicitly blocked — most notably `appFEBp6wdrNob7eJ` ("Privates Pipeline"), the master pipeline table that must never be written to under any circumstances per the scheduled task's own guardrails, and `appj9YulYS8ZPcJO8`, a known stale duplicate flagged for deletion.

Any base created after this skill was written (i.e. not in the table above) is still covered by the allowlist rule — it's only writable if it's the one, exact base explicitly set as `ALLOWED_BASE_ID`.

## 1. Inputs

This skill expects a completed ranked output — one row per company — with these fields available:

- Company (Name)
- Website
- Sector
- Sub Sector
- Lead Investor
- ARR / Revenue (whole USD)
- Last Round Valuation (whole USD)
- Primary URL
- Week Of (DD-MMM-YYYY)
- Rank

If any of these are missing from the conversation, ask the user to run (or paste the output of) the deal-ranking pipeline first — do not fabricate or guess missing values.

## 2. Field mapping

| Airtable Field | Type | Source | Transform |
|---|---|---|---|
| Name | multilineText | Company | direct |
| Website | multilineText | Website | direct |
| Sector | singleSelect | Sector | infer closest match against Airtable's existing option list; if no reasonable match, use `Other` |
| Sub sector | singleSelect | Sub Sector | infer closest match against Airtable's existing option list; if no reasonable match, use `Others` |
| Investors | multilineText | Lead Investor | direct (lead investor only — do not attempt to synthesize participants/existing investors, the pipeline doesn't produce them) |
| FY 26 - ARR / Revenue | multilineText | ARR / Revenue | divide by 1,000,000 (pipeline is whole USD; this field expects $M) |
| Last round valuation $M | multilineText | Last Round Valuation | divide by 1,000,000 (pipeline is whole USD; this field expects $M) |
| Article URL | url | Primary URL | direct |
| Week Added | singleLineText | Week Of | direct (already DD-MMM-YYYY) |
| Rank | number | Rank | direct — pushed as-is, including its native 5–11 band-bucket range and any ties across companies in the same band; do not attempt to convert this into a unique sequential rank |

**Left blank, always** — the pipeline has no source data for these, do not guess or infer:
What does the company do?, Last meeting date, Notes / Comments, Valuation Range, New age v/s Traditional, Founder location, Lead banker / Advocating fund, Priority, Banker / Prop, Last fund raised.

## 3. Sector / Sub Sector inference

1. Read the target table's live singleSelect options for `Sector` and `Sub sector` via `get_table_schema` (scoped to `ALLOWED_BASE_ID` / `ALLOWED_TABLE_ID` only).
2. For each company, compare its pipeline Sector/Sub Sector value against the existing option list and pick the closest reasonable match.
3. If nothing is a reasonable match, use the fallback: `Other` for Sector, `Others` for Sub Sector.
4. Never write a value that isn't already one of the existing options — this table is meant to stay an exact mirror of another base's schema, and adding options would break that.

## 4. Write discipline

- Always use `typecast: false`. Never let Airtable auto-create a new singleSelect option.
- Never fabricate a number, investor, website, or field value. If a mapped source field is empty, leave the destination blank.
- Retry transient failures (network error, 5xx, 429) up to 3 times with backoff; re-check whether the record already landed before each retry so retries never create duplicates.

## 5. Deduplication (run before every write)

Do not string-compare raw company names — the same company shows up written many different ways ("WizCommerce", "Wizcommerce Technologies Pvt Ltd", "Wiz Commerce, Inc."). Normalize first, then fuzzy-match:

1. **Normalize each name**: lowercase → remove punctuation (commas, periods, hyphens/dashes, ampersands, parentheses, quotes) → collapse multiple spaces → strip leading/trailing whitespace.
2. **Strip legal suffixes and filler words** (as whole words, anywhere in the name): Pvt, Private, Ltd, Limited, LLP, LLC, Inc, Incorporated, Corp, Corporation, Co, Company, Technologies, Technology, Tech, Labs, Solutions, Systems, Software, Services, Ventures, Enterprises, Holdings, Group, Global, Digital, India, and, &. Then re-collapse whitespace.
3. **Compare the normalized strings**:
   - Exact normalized match → same company (definite duplicate).
   - Not exact → compute fuzzy string similarity (e.g. token-sort / Levenshtein ratio). ≥~85% similarity → treat as the same company. Below that → treat as distinct.
4. **Duplicate vs. new round**: a name match alone only identifies the same *company* — pair it with the round/week identifier to decide what to do:
   - Same company + same round already present → duplicate. Update the existing record (merge in any new detail) rather than creating a new one.
   - Same company + a clearly different/newer round → legitimately new. Create a new record.
5. **Borderline matches (~80–90% similarity)**, or any match that risks conflating two genuinely different firms: do not auto-collapse. Keep them as separate records and flag the borderline case in the Stage 4 / push summary for manual review, rather than guessing.

This dedup pass runs against the existing records in `ALLOWED_TABLE_ID` only — never against any other table or base, per the lock in Section 0.

## 6. Reporting

After a push, summarize in chat:
- Rows created vs. updated vs. failed (with reasons for failures)
- Any companies where Sector or Sub Sector fell back to `Other`/`Others`
- Any companies skipped due to missing required source fields
- Any dedup merges (existing record updated instead of a new one created) and any borderline (~80–90%) matches flagged for manual review
