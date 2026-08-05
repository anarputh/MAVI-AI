---
name: deal-ranking
description: Apply the Lean v10.2 ranking algorithm to a list of enriched companies and add Rank / Band columns. Use this whenever the user wants to score or rank a company or batch of companies against the Lean algorithm, re-rank the pipeline after new companies are added, or asks for a company's Final Score, Band, or Final Rank. Requires each company to already have the 11 enrichment fields (sector, sub-sector, funding stage, year founded, total equity funding, latest round amount, ARR/revenue, last round valuation, lead investor, AI flag, agentic flag) — use the deal-enrichment skill first if those aren't populated yet. This skill does not source or enrich companies itself.
---

# Deal Ranking

Apply the Lean v10.2 scoring formula to a batch of already-enriched companies, producing a Final Score, Reranked Band, and Final Combined Rank for each — computed relative to the full eligible peer population, not each company in isolation.

## Weights live in weights_config.json — always read it fresh

This skill's directory bundles `weights_config.json`, which holds every tunable number referenced below (component weights, stage benchmarks, investor tier scores, sector base scores, multiplier tables, band cutoffs, etc.). **Always read this file at the start of a ranking run — never rely on the values written inline in this document**, since the whole point of this file is that someone on the team may have edited it since this SKILL.md was last touched. Treat the numbers in the sections below as illustrative/historical defaults only; the JSON file is the actual source of truth.

If someone asks you to change a weight, edit `weights_config.json` directly (plain-English instructions like "set Commercial Quality to 30%" map straight onto `component_weights.series_b_plus_baseline_weights.commercial_quality`). After editing, optionally run `python3 validate_weights.py weights_config.json` from the skill folder to sanity-check the math still adds up — it just checks things like "does each stage's weights still sum to 100%," nothing more. There's no versioning or changelog to maintain; just edit the file.

## Prerequisite

Every company must already have these 11 fields populated (blank is fine where genuinely unresolved, but the field must have been *attempted* — this skill does not go fetch data itself):

Sector, Sub Sector, Funding Stage, Year Founded, Total Equity Funding Raised, Latest Round Funding Amount, ARR/Revenue, Last Round Valuation, Lead Investor, AI Flag, Agentic Flag.

If any of these are missing across the batch, hand off to `deal-enrichment` first rather than guessing values here.

## Explicitly out of scope for this version

- **Serial Founder / Prior Exit signal** — not collected upstream. The Founder Track Record Multiplier (Section 4.2 below) therefore always defaults to **1.00 (first-time founder baseline)** for every company scored by this skill, rather than being left unset. This is consistent with how the algorithm's own spec already describes this default behavior when the signal isn't available (most companies land at 1.00 simply because the information isn't present, not because it's confirmed absent) — flag this to the user in the report-back if a company's true founder history is known to differ, since the multiplier is being applied uniformly rather than researched per company.
- **`revenue_is_estimated` flag** — not consumed anywhere in this formula; ignore even if present on the input data.

## A note on Strategic Technology Fit (3.7) input

This component scores on text signals (e.g. "proprietary," "patent," "novel," "hardware," "foundation model," "edge computing," "deep tech") found in a company's product/technology description. The `deal-enrichment` skill's 11-field target does **not** include a company description field. If a description or product-summary is available from upstream context (e.g. the original source article, or a Tracxn `shortDescription` carried along informally), use it here. If no such text is available for a company, do not fabricate signals — apply the neutral base score of 40 and flag the company's Strategic Technology Fit as "no description available" in the output notes, consistent with the algorithm's own caveat (L10) that this component is directional, not authoritative.

---

## 1. Score structure

Six of seven component weights are fixed at every Funding Stage. Commercial Quality is stage-conditional; the weight it gives up at earlier stages flows proportionally into Momentum & Stage Velocity, External Validation, and Strategic Technology Fit (the three components that don't read Sector).

| Component | Unfunded / Seed | Series A | Series B+ |
|---|---|---|---|
| Commercial Quality | 7% | 17.5% | 27% |
| Momentum & Stage Velocity | 31.8% | 26.6% | 22% |
| External Validation | 26.0% | 21.8% | 18% |
| Entry & Return Attractiveness | 13% | 13% | 13% |
| Sector / Mandate Fit (general) | 5% | 5% | 5% |
| AI/Software Priority | 10% | 10% | 10% |
| Strategic Technology Fit | 7.2% | 6.1% | 5% |
| **Total** | **100%** | **100%** | **100%** |

```
Base Score =
  CQ_Weight(Stage) × Commercial Quality
+ Momentum_Weight(Stage) × Momentum & Stage Velocity
+ ExtVal_Weight(Stage) × External Validation
+ 0.13 × Entry & Return Attractiveness
+ 0.05 × Sector / Mandate Fit (general)
+ 0.10 × AI/Software Priority
+ StratTech_Weight(Stage) × Strategic Technology Fit

Final Score = Base Score × Stage Fit Multiplier × Founder Track Record Multiplier
  (combination capped — see Section 4)
```

## 2. Component formulas

### 2.1 Commercial Quality (stage-conditional weight: 7% / 17.5% / 27%)

```
Commercial Quality =
  ROUND( 100 × COUNT(peers at same Funding Stage with lower ARR/Revenue)
         ÷ (COUNT(peers at same Funding Stage) − 1) , 1 )

Missing ARR/Revenue is treated as 0.
If fewer than 2 peers exist at that stage, fall back to full-pipeline percentile.
```

**Stage-conditional weight mechanism:**
```
Commercial Quality Weight: Unfunded/Seed → 7% | Series A → 17.5% | Series B+ → 27%
Freed Weight = 27% − Stage Commercial Quality Weight

Redistributed proportionally (ratio 22:18:5, the v10.1 baseline of the three
sector-blind components):
  Momentum weight            = 22% + Freed Weight × (22/45)
  External Validation weight = 18% + Freed Weight × (18/45)
  Strategic Tech Fit weight  = 5%  + Freed Weight × (5/45)

Entry & Return Attractiveness (13%), Sector/Mandate Fit (5%), and
AI/Software Priority (10%) remain fixed at every stage.
```

### 2.2 Momentum & Stage Velocity (baseline 22%, stage-adjusted per 2.1)

```
Company Age = Current Year − Year Founded

Stage Velocity Score:
  100 if Company Age falls inside the stage's typical founding-age range
  50  if within that range extended by ±50% of its span
  20  otherwise (including missing Year Founded)

Round Size Score = percentile of Latest Round Funding among peers at same
  Funding Stage (same method as Commercial Quality)

Momentum & Stage Velocity = 0.6 × Stage Velocity Score + 0.4 × Round Size Score
```

| Funding Stage | Typical years from Founding |
|---|---|
| Unfunded | 0–1 |
| Seed | 1–2 |
| Series A | 2–4 |
| Series B | 3–6 |
| Series C | 5–8 |
| Series D+ | 7+ |
| Unknown / Funding Raised | 2–6 (neutral default) |

### 2.3 External Validation (baseline 18%, stage-adjusted per 2.1)

```
Lead investor extraction:
  1. Explicitly marked "(lead)" → use it.
  2. Otherwise, first-listed investor.
  3. Blank / undisclosed / not identified → Unlisted.

Investor Tier Score = 100 (Tier 1) / 65 (Tier 2) / 35 (Tier 3) / 15 (Unlisted / Undisclosed / Not Found)

External Validation = Investor Tier Score of Lead Investor
```
The named tier lists live in `weights_config.json` under `investor_tier_scores` — read them fresh, don't rely on names memorized from a prior run. Match the lead investor's name against `tier_1.investors`, then `tier_2.investors`, then `tier_3_named_examples.investors` (case-insensitive, ignoring legal suffixes like "Capital," "Partners," "Ventures" where it's unambiguous). **If the lead investor isn't found in any of those three lists, default to `unlisted_undisclosed` (15) — the lowest tier.** Do not guess a middle tier for a name you don't recognize, and do not treat "not on the list" as equivalent to Tier 3 — Tier 3's named list is illustrative, not exhaustive, but an unlisted name still defaults to the lowest score, not Tier 3's.

### 2.4 Entry & Return Attractiveness (13%, fixed)

```
Entry Multiple = Last Round Valuation ÷ ARR/Revenue
Capital Efficiency = Last Round Valuation ÷ Total Equity Funding Raised
Return Headroom = 100 × (1 − Last Round Valuation ÷ $500M), floored at 0

Entry Multiple Percentile / Capital Efficiency Percentile computed against
same-Sector peers.

Entry & Return Attractiveness =
  0.333 × (100 − Entry Multiple Percentile)
+ 0.333 × Capital Efficiency Percentile
+ 0.334 × Return Headroom

If one or more of the three pricing inputs is missing, reweight the
remaining term(s) proportionally. If all three are missing, use 30.
```

### 2.5 Sector / Mandate Fit — general (5%, fixed)

```
Sector / Mandate Fit (general) = Sector base score × Sub Sector adjustment
```
| Sector | Base score |
|---|---|
| AI and Software | 100 |
| Consumer AI | 95 |
| Deep Tech | 85 |
| Technology Platforms | 70 |
| Consumer Discretionary | 55 |
| Other | 30 |

### 2.6 AI/Software Priority (10%, fixed)

```
Evaluated top to bottom against Sector, Sub Sector, and AI/Agentic flag — first match wins:
  Sector = "AI and Software"                                    → 100
  Sector = "Consumer AI"                                          → 95
  Sub Sector contains "AI", "SaaS", "ML", or "Software"           → 85
  Sector = "Deep Tech" AND an AI/software signal is present       → 65
  Sector = "Technology Platforms" (no AI/software sub-signal)     → 45
  No AI/software signal found anywhere                            → 15

Bonus: an explicit "AI-native" signal adds +10, capped at 100.
```

### 2.7 Strategic Technology Fit (baseline 5%, stage-adjusted per 2.1)

```
Strategic Technology Fit = 40 (base)
  + 15 if "proprietary"
  + 15 if "patent" / "patented"
  + 10 if "novel"
  + 10 if "hardware"
  + 10 if "foundation model"
  +  8–10 if an in-house / own model is referenced
  + 10 if "edge computing" / "edge AI"
  + 10 if "deep tech"
  +  5 if defensibility, a unique algorithm/technology, or R&D depth is referenced
  − 10 if the product reads as a thin wrapper on someone else's technology
  −  8 if the product reads as commoditized
  clipped to [0, 100]
```
See the note above on missing description text — default to 40 (base, no adjustments) when no product/technology text is available, and say so in the output notes.

## 3. Multipliers (applied after the 7 components combine)

### 3.1 Stage Fit Multiplier

| Stage | Multiplier |
|---|---|
| Unfunded | 0.55 |
| Seed | 0.70 |
| Series A | 0.95 |
| Series B | 1.00 |
| Series C | 1.00 |
| Series D+ | 0.90 |
| Funding Raised (unlabeled) | 0.85 (neutral default) |
| Unknown | 0.75 (neutral default) |
| Public / Acquired | 0 — hard exclusion (see Section 4) |

### 3.2 Founder Track Record Multiplier

**Always 1.00 in this skill** (first-time founder baseline) — see "Explicitly out of scope" above. Do not attempt to infer 1.05 or 1.15 without an explicit, sourced founder-history signal; if one happens to be available in context, flag it to the user rather than applying it silently, since this skill's default assumes it's uniformly unavailable.

**Cap:** Both multipliers combined are capped so a company can't be pushed into a top band on multiplier effects alone. Compute each company's band both from the unmultiplied Base Score and from the multiplied Final Score; clamp the multiplied band to within ±1 of the unmultiplied band.

## 4. Final Rank Mapping

```
Hard exclusion (Final Rank 11 / Band 7, bypasses percentile ranking) when:
  Funding Stage = Public or Acquired, OR
  Last Round Valuation > $500M

All other companies are percentiled against each other (the "eligible
population") on Final Score, then banded:
```

| Reranked Band | Eligible-score percentile | Final Combined Rank |
|---|---|---|
| 1 | Top 5% (≥95) | 5 |
| 2 | 85th–95th percentile | 6 |
| 3 | 70th–85th percentile | 7 |
| 4 | 50th–70th percentile | 8 |
| 5 | 30th–50th percentile | 9 |
| 6 | 15th–30th percentile | 10 |
| 7 | Bottom 15%, hard exclusion, or confirmed low fit | 11 |

## 5. Ranking scope — full pipeline vs. new batch only

Percentiling is relative to the whole eligible population (Section 4). Ranking a small new batch of companies **in isolation** produces invalid percentiles. Before running this skill, confirm with the user whether to:

- **(a)** Re-rank the new batch against the full existing pipeline (requires the existing pipeline's current field values — pull them rather than re-deriving), or
- **(b)** Recompute the full pipeline's ranks from scratch (more expensive, but the only way existing companies' ranks stay correct too, per the algorithm's own limitation L1).

Default to (a) if the user doesn't specify, but say explicitly in the output that scores for the rest of the pipeline were not recomputed this run.

## 6. Output

One row per company with all 7 component scores, Base Score, Stage Fit Multiplier, Founder Track Record Multiplier (always 1.00), Final Score, Reranked Band, and Final Combined Rank. Sort by Final Combined Rank (best first) unless told otherwise.

## 7. Report back

- Count of companies ranked, and how many hit hard exclusion
- Band distribution across the batch
- Any component that fell back to a default (missing pricing inputs, missing Strategic Tech Fit text, fewer than 2 stage peers, etc.) — list which companies and which component
- Confirm which ranking scope (5a or 5b above) was used

## Notes

- Never invent an investor tier, a sector base score, or a peer percentile — if the investor tier list or peer set isn't available, ask rather than assume.
- This skill computes scores; it does not source or enrich companies. Use `deal-sourcing` and `deal-enrichment` first.
