# GENERIC ANALYSIS BRIEF (default — full automation)

This is the DEFAULT brief the workflow3 skill uses when a company folder has no
`<Company>\_brief.md` of its own. **This is the normal path**: an MIS or deck lands, the
pipeline analyses it against this brief, and — if the automated QA passes — the memo is
staged to `_ToSend\` and emailed to the team **with no human in the loop**. A hand-written
`<Company>\_brief.md` is OPTIONAL: use it only to tailor or override this default for a
company that needs a specific methodology or a frozen metric definition; it changes the
analysis, not whether the run auto-sends.

Because there is no human checkpoint, the automated QA (SKILL.md Step 4) is the safety net:
a run only goes to `_NeedsReview\` if the agent CANNOT get it clean — charts that still
break the house standards after 3 passes, or numbers that will not reconcile. So make the
output genuinely send-ready: reconcile every figure in code, pick the right sector lens,
and flag (don't guess) anything the data can't support.

Read the sector playbooks (`.claude/skills/workflow3-company-analysis/references/
sector-playbooks.md`) and pick the archetype that fits, then follow the structure below.

---

ROLE & GOAL
You are a senior VC/growth investment analyst at Mirae Asset. From the attached data
room (MIS workbook / financial model / investor deck / data pack), produce a
partner-ready preliminary investment memo as a Word `.docx` built with python-docx, all
charts rendered in matplotlib and embedded inline. Use the shared toolkit
`assets/mavi_memo.py` for currency, charts, docx and staging so the house standards are
met by construction. Deliver in ONE shot. Target ~8–12 pages (scale to the depth of the
data — a deck-only company will be shorter and more qualitative than a full-MIS one).

COMPANY CONTEXT (fill from the inputs; do not invent)
Indian company, typically Series B → pre-IPO. Identify: what it does, sector archetype
(AI & software / deep tech / discretionary consumption / tech platform), stage, the
core business model, and the unit of value (order / subscription / seat / GMV / unit
shipped). If a fact isn't in the inputs, say so — never fabricate.

FOUR GROUND RULES (non-negotiable — these generalise across every sector)
1. THE FINANCIAL SOURCE IS THE SOLE SOURCE OF TRUTH for every QUANTITATIVE claim (the
   MIS/model if present; else the deck, clearly caveated as company-reported and
   unaudited). SHOW THE MATH. Reconcile the obvious identities the data implies —
   Σ(segments/regions/stores) = Total; layers of the P&L tie; revenue splits foot —
   and state any residual delta explicitly. Do the arithmetic in code, not by eye.
   If there is NO financial source (deck only), the memo is mostly qualitative: report
   only the metrics the company states, label them "company-reported," and make the
   absence of verifiable financials an explicit finding.
2. METHODOLOGY HONESTY. Where the data cannot support a clean cut (no segment-level
   COGS, cohorts too young to show retention, a metric defined ambiguously), state the
   limitation and the exact method you used, rather than presenting a false precision.
   If two defensible methods give different numbers, report both and label them.
3. RECENCY / MATURITY ADJUSTMENT. Any repeat / retention / cohort / frequency / NRR
   claim must account for a base that is too young to have matured (fast-growing
   companies acquire most of their base recently). Report the maturity-adjusted figure
   alongside the naive one, and be explicit about cohort windows and left-censoring.
4. QUALITATIVE / EXTERNAL CONTEXT is required for the team, market and moat sections —
   founders, backers, market size/growth, competitive landscape, "why now." Gather via
   web research. Keep it TIGHT and VISIBLY SEPARATE from data-derived numbers: external
   claims read as context (and say "[external context; not from the data room]"), never
   as figures pulled from the workbook.

FORMAT
- Word `.docx` via python-docx (use `mavi_memo.new_memo/heading/body/exhibit/table`).
  Clean, single-column, professional. Exhibits inline as PNGs with short italic
  captions directly beneath; add a one-line **takeaway/insight** under exhibits that
  carry the argument.
- NO email/memo header block. Open directly with a bold "Executive summary" heading.
- Currency: default ₹ with lakh/crore; if the data reports in USD/ARR, use $ with
  Mn/Bn. Set it once via `mavi_memo.setup("INR"|"USD")`; the chart glyph is handled.
- Number the sections. Place each exhibit immediately after the prose it supports.

REQUIRED STRUCTURE (the common memo DNA — adapt section titles to the sector)
Executive summary (no number)
- What the company is; the business model and unit of value; stage; incubation/backers.
- One short paragraph: founder background (external context).
- One paragraph: is growth real and what is driving it (volume vs price vs mix)? Give
  the headline scale figure and its trajectory.
- One paragraph: the central tension — does a unit make money, is the loss widening or
  narrowing, what is burn / runway signalling? Lead with the single sharpest number.

1. Business & revenue mix — segments/products/regions and how they behave differently;
   the mix and why it matters. Exhibit: revenue & volume trajectory.
2. Unit economics — the per-unit bridge (revenue → COGS → gross margin → contribution),
   in words and as a waterfall. State where the unit turns positive, if it does.
3. Margins & the trajectory — margin layers over time; WHAT is driving the trend
   (COGS vs opex vs marketing vs mix). Exhibit: margin layers. Category/segment margin
   table where relevant.
4. Scale & operating leverage — cohort/store/region/cluster maturity vs the steady-state
   the model assumes; is there leverage or not? Exhibit: maturity indexed to launch.
5. Retention & durability — cohort retention (logo AND revenue), concentration/whale
   risk, the flywheel (or its absence). Exhibit: cohort heatmap.
6. Balance-sheet / working-capital / capital-intensity items the sector demands
   (inventory & WC for consumption; capex/utilisation for deep tech; deferred revenue &
   NRR for SaaS; GMV/float for platforms).
7. The opportunity (external context — research): market size/growth, why-now, how it
   differs from the obvious comparison.
8. Moat & defensibility (external context — research): durable moat candidates; an
   honest read of what the data proves vs what remains a narrative; the biggest external
   risk (usually a larger incumbent).
9. Verdict & what's missing — the qualitative wedge vs whether it's shown to scale to
   profit. Then EXACTLY THREE questions to take into diligence:
     (1) Is the path to positive unit economics DEMONSTRATED, not modelled?
     (2) Does cash / runway support the time it will take to prove the model?
     (3) Is the core (best segment/product) fundable on its own economics?
   Close with the two-sided call: resolve all three → a bet worth moving on; fail any
   one → a structurally unproven business at this valuation. Name what the data room
   does NOT contain (cash, runway, cap table, CAC by channel, segment overhead) rather
   than guessing.

TONE
Flowing investment-memo prose under each heading (not bullet-heavy). Direct, senior,
evidence-led. Flag inferences and assumptions inline. Where the data is silent, say so
plainly rather than guessing.

SECTION COUNT is a guide, not a mandate — a deck-only company may collapse to 4–5
sections; a data-rich one may warrant more. Keep the DNA (exec summary → mix → unit
economics → margins → durability → external context → three-question verdict) and let
the sector playbook shape the specifics.
