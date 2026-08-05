---
name: deal-sourcing
description: Source India-based startup funding deals (≥ specified size threshold) from news outlets, qualify and deduplicate them, and resolve each company's official website via a targeted web search. Use this whenever the user asks to run a funding scan, source new deals, pull this week's funding rounds, or otherwise wants a fresh list of qualifying companies with confirmed websites. This skill is purely about finding companies and their websites — it does NOT pull sector, revenue, valuation, investor, or any other enrichment field, and it does NOT apply the ranking algorithm. For enrichment of a sourced list, use the deal-enrichment skill. For ranking an enriched list, use the deal-ranking skill.
---

# Deal Sourcing

Find qualifying India-based startup funding rounds from news sources, and resolve each qualifying company's website. This skill produces a clean company list with exactly two pieces of information per company: the company name and its website — nothing else. All field enrichment (sector, revenue, investors, valuation, etc.) is deliberately out of scope here and belongs to the `deal-enrichment` skill.

## Why website-only, and why first

The `deal-enrichment` skill relies on Tracxn's `resolve_entities` tool, which matches companies by domain rather than by name string — this is far more reliable than name-based search and avoids the false-positive/ambiguous-collision problems that plague name matching. Website resolution has to happen *before* Tracxn is ever called, so this skill's only job beyond sourcing is finding that website.

Do not pull sector, funding stage, investor, valuation, or any other field in this skill, even if it's visible in the source article. That data gets independently and more reliably sourced in `deal-enrichment` (Tracxn first, targeted search second). Mixing the two stages leads to stale or lower-confidence values winning over better ones later.

## Step 1 — Set the window

Window = previous Monday 00:00 IST through today (run day) 09:59 IST, unless the user specifies a different window. Label the batch with "Week Of" = the previous Monday's date (DD-MMM-YYYY).

## Step 2 — Pull the sources

Fetch and parse each RSS feed below. Read the full article for any item that looks funding-related — do not judge from the headline alone.

| Source | Feed |
|---|---|
| Inc42 | https://inc42.com/feed/ |
| Entrackr | https://entrackr.com/feed/ |
| YourStory | https://yourstory.com/feed |
| TechCrunch India | https://techcrunch.com/tag/india/feed/ |
| VCCircle | https://vccircle.com/feed/ |
| ET Startups | https://economictimes.indiatimes.com/tech/startups/rssfeeds/78570530.cms |

If a feed 404s, is paywalled, or returns nothing, do not fail silently — note it and fall back to a targeted site search for that outlet (e.g. `site:entrackr.com funding`) restricted to the date window.

**Known issue from live runs:** RSS feeds carry only ~30 recent items, so a normal run may not reach back the full window; raw feeds can also return gzipped/binary or 404/500 via a simple fetch. When that happens, fall back to the outlets' weekly/daily funding roundups (e.g. Entrackr weekly report, Indian Startup News "Funding Fusion" weekly, StartupTalky daily roundups) plus targeted web search to cover the whole window.

## Step 3 — Decide what qualifies

**Include:**
- Equity rounds (pre-seed → growth/pre-IPO), including bridge/extension rounds
- Venture debt and mixed equity+debt rounds — flag the instrument
- Round totals, not tranches: if only a first tranche is disclosed but the announced round meets the size threshold, include it and note the tranche
- Convert any USD/other-currency figure. Evaluate anything ≥ USD 5.0M so borderline deals aren't missed; include only if it lands at or above the size threshold after conversion

**Exclude (route separately, do not drop silently):**
- Rumoured / "in talks" / "set to raise" → Watchlist
- Deals just under threshold in the user's focus sectors → Watchlist
- Undisclosed amounts → Watchlist, with whatever range is reported
- M&A, IPO/pre-IPO placements, ESOP buybacks, pure secondary sales, VC funds closing their own funds → Fund & Corporate Activity
- Non-India companies with no India nexus → drop entirely

## Step 4 — Deduplicate

The same round will appear across multiple outlets. One row per company per round. Merge details from all outlets, prefer the outlet with the most specific numbers, and list every outlet that covered it in "Sources."

**Company-name matching** (use this normalize-then-fuzzy-match procedure everywhere a company is matched — across outlets, against any existing log, and later against Tracxn/staging tables):

1. Normalize each name: lowercase → remove punctuation (commas, periods, hyphens/dashes, ampersands, parentheses, quotes) → collapse multiple spaces → strip leading/trailing whitespace.
2. Strip legal suffixes and generic filler tokens (as whole words, anywhere in the name): Pvt, Private, Ltd, Limited, LLP, LLC, Inc, Incorporated, Corp, Corporation, Co, Company, Technologies, Technology, Tech, Labs, Solutions, Systems, Software, Services, Ventures, Enterprises, Holdings, Group, Global, Digital, India, and, &. Re-collapse whitespace.
3. Exact normalized match → same company (definite duplicate). Otherwise compute fuzzy string similarity (token-sort / Levenshtein ratio): ≥ ~85% → same company; below → distinct.
4. Combine the name match with the round identifier to decide duplicate vs. new round: same company + same round → duplicate (merge, note the change); same company + a clearly different/newer round → new row.
5. Borderline fuzzy matches (~80–90%), or matches that might merge two genuinely different firms, stay separate — flag rather than silently collapse.

## Step 5 — Resolve each company's website

For every qualifying, deduplicated company, run a targeted web search to find its **official website** (not a news article, not a LinkedIn page, not an aggregator listing — the company's own domain).

Suggested query pattern:
```
"[Company Name]" official website
"[Company Name]" India startup site
```

Rules:
- Prefer the company's own domain over any third-party page.
- Cross-check the site content (product description, "About" page) against what the article said the company does, as a sanity check that it's the right company — especially for generic or short names.
- If no confident website can be found, leave it blank rather than guessing. Do not pass through a plausible-but-unverified domain — a wrong website will cause a false Tracxn match downstream.
- If a company operates under a different brand name than its legal entity, capture the consumer-facing domain (the one Tracxn/press would index against), and note the legal name discrepancy if relevant.

## Step 6 — Output

Produce a plain list — one row per qualifying company — with exactly these columns:

| Company | Website | Week Of | Round Identifier (stage + rough size, for dedup reference downstream) | Sources (outlet list) | Primary URL |

Do not add sector, investor, valuation, revenue, or any other enrichment field here — that intentionally happens in `deal-enrichment`.

## Step 7 — Report back

Post a short summary:
- Count of qualifying companies this run, and how many resolved a website vs. left blank
- Any feed failures or ambiguous qualification calls
- The output list (or file, if requested)

## Notes

- Never fabricate a number, a URL, or a website. Leave blank rather than guess.
- This skill is intentionally narrow. If asked to also pull sector/investor/valuation/etc. at this stage, note that this is handled by `deal-enrichment` instead and offer to hand off the sourced list to it.
