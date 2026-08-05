# Sector playbooks — MAVI Workflow 3

Every company is an **Indian, Series-B–pre-IPO** business, but the analytical lens
differs by sector. Pick the archetype that fits from the inputs, then use its metric
set, exhibits and verdict questions to shape the memo. The four archetypes below cover
the mandate (AI & software, deep tech, discretionary consumption, tech platforms); a
company may straddle two — blend the lenses.

The **memo DNA is constant** (exec summary → mix → unit economics → margins → durability
→ external context → three-question verdict). The playbook changes *what you measure*
inside that skeleton, not the skeleton. The three worked examples in `_adhoc-ignore\`
map to three of these archetypes — study them.

---

## A. AI & Software (SaaS / applied AI)   [ARR businesses — often report in USD]
Unit of value: a subscription / seat / API call.
**Metrics that matter:** ARR & ARR growth; Net Revenue Retention (NRR) and Gross
Retention (GRR); gross margin (and its *quality* — for AI, inference/compute COGS can
crush it); CAC payback; magic number / burn multiple; Rule of 40 (growth% + margin%);
logo vs net-dollar retention; expansion vs new-logo split; concentration.
**AI-specific:** cost-to-serve per query, model/inference cost curve, dependence on a
foundation-model provider (a margin AND moat risk), data/feedback-loop advantage.
**Exhibits:** ARR trajectory + growth overlay; NRR/GRR cohort bands; gross-margin
bridge (esp. compute COGS); Rule-of-40 / burn-multiple trend; expansion vs churn.
**Verdict lens:** Is NRR durably >100%? Is growth efficient (burn multiple, CAC
payback)? Is there defensibility beyond a thin wrapper on someone else's model?
**Currency:** frequently USD ARR — set `mavi_memo.setup("USD")`.

## B. Deep Tech / Manufacturing / Engineering   [the Atomberg archetype]
Unit of value: a unit shipped / a project / a contract.
**Metrics that matter:** material margin → contribution margin → EBITDA layers; capex &
asset utilisation; order book / backlog and its coverage of the plan; BOM cost curve and
learning-rate; captive vs merchant (internal vs external) revenue split; customer
concentration; time-to-breakeven; the credibility of a back-ended ramp.
**Exhibits:** P&L waterfall (why a positive material margin ends negative); margins by
layer, actual vs plan; revenue/backlog ramp by quarter; share-of-wallet by anchor
client; quarterly EBITDA to breakeven.
**Verdict lens:** Is the ramp contracted or hoped-for? Does the plan hinge on a few
anchor clients? Is there a real IP / process / regulatory moat, or is it a contract
manufacturer? Capex intensity vs the funding ask.
**Currency:** usually ₹ (crore).

## C. Discretionary Consumption (retail / D2C / q-commerce)   [HomeRun, Handpickd]
Unit of value: an order / a basket.
**Metrics that matter:** AOV; CM1 (after delivery) and CM2; gross margin and category
mix/margin; cohort retention & repeat/frequency (MATURITY-ADJUST — see ground rule 3);
CAC / LTV; store or dark-store or cluster economics vs a steady-state model; inventory
aging & working-capital days.
**Exhibits:** revenue & order trajectory; per-order unit-economics waterfall; margin
layers over time; category-margin table (current vs terminal); store/cluster maturity
vs target; cohort-retention heatmap; inventory aging.
**Verdict lens:** Does a unit make money at CM1, or only in a modelled steady state? Is
retention real once you strip out the too-young base? Is the best segment (e.g. the B2B
/ contractor core) fundable on its own LTV/CAC?
**Currency:** ₹ (crore/lakh).

## D. Tech Platforms (marketplace / content / consumer social)   [the EloElo archetype]
Unit of value: a transaction (GMV) or an engaged user-hour.
**Metrics that matter:** GMV/GTV & take-rate; contribution margin on GMV; engagement
(DAU/MAU, time-spent, sessions), and its trajectory; retention cohorts and super-user
concentration; content velocity / supply health (for content platforms); network
effects (do liquidity/engagement compound?); benchmark vs a named peer.
**Exhibits:** GMV/ARR trajectory + growth; revenue by app/category (stacked); engagement
& retention curves; contribution-margin trend; super-user / whale concentration;
head-to-head vs the closest comparable.
**Verdict lens:** Is monetisation (take-rate × retained engagement) proven? Are network
effects real or is growth paid? How does it stack against the category leader?
**Currency:** ₹ or USD (ARR) depending on how the company reports — check the data.

---

## Cross-sector reconciliations to always run (ground rule 1)
- Σ(segments / regions / stores / apps) == Total (state any residual delta).
- P&L layers tie top-to-bottom; revenue splits foot to the headline.
- Any per-unit figure = aggregate ÷ unit count (recompute; don't trust a stated ratio).
- Growth multiples: recompute from first vs last period; confirm price vs volume vs mix.

## The three-question verdict — generalised
Whatever the sector, close on exactly three diligence questions:
1. Is the path to positive unit economics **demonstrated, not modelled**?
2. Does **cash / runway** support the time to prove it? (Usually not in the data room —
   say so.)
3. Is the **core** (best segment / product / cohort) **fundable on its own economics**?
Resolve all three → a bet worth moving on. Fail any one → structurally unproven at this
valuation. This mirrors the HomeRun close and travels to every archetype.
