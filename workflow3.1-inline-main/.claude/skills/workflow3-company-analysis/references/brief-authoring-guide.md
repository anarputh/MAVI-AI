# How to write a company `_brief.md`

The brief is the **recipe** for one company's memo. It is authoritative: the skill
follows it over any default. A good brief is the difference between a generic memo and
one that lands the specific investment questions.

A per-company brief is **OPTIONAL**. The pipeline runs fully automatically on the generic
root `_analysis-brief.md`: an MIS/deck lands → memo is generated → if the automated QA
passes it auto-sends to `_ToSend\`, no human in the loop. You write a `<Company>\_brief.md`
only to TAILOR a specific company — a sector-specific methodology, a frozen metric
definition, a known reconciliation caveat — not to "unlock" sending. A briefed run and a
generic run both auto-send on a clean QA; the brief just makes the analysis sharper.

## What a strong brief contains
1. **ROLE & GOAL** — one line: senior analyst, produce the docx memo, page target,
   one-shot. (Copy from the generic brief.)
2. **COMPANY** — 2–4 sentences of ground truth: what it does, sector archetype (see
   `sector-playbooks.md`), stage, business model, unit of value, notable structure
   (e.g. "a ProjectHero spin-off"). This anchors the agent and prevents drift.
3. **GROUND RULES** — the four generic ones always apply. ADD any company-specific
   analytical rules the data demands. This is the highest-value part of a brief. Examples
   from real briefs:
   - *Segment-margin methodology* when there is no segment-level COGS ("show only
     revenue, blended GM% applied to both, CM1 allocated by order share; do NOT compute
     segment EBITDA").
   - *A frozen definition* for a metric that can be computed several ways, with the
     exact population, window and expected value (see HomeRun's Ground Rule 3a: headline
     runway-adjusted repeat vs a mature-cohort UPPER BOUND, each with n and method).
   - *A reconciliation you already know about* ("the split sheet runs ~0.9% under the
     Overall gross line — state it, don't hunt for it").
   - *A data caveat* ("the transaction log is left-censored at Aug'25; the cohort sheet
     runs Jun'24–May'26 — do not conflate them").
4. **FORMAT** — currency, section numbering, exhibit placement, ₹ handling, page target.
5. **REQUIRED STRUCTURE** — the numbered sections and the specific exhibit each should
   carry. Name the exhibits (e.g. "Exhibit 2c: runway-adjusted ordering frequency").
6. **EXPECTED LANDMARK FIGURES** — a self-check list ("~9,588 orders; gross ₹7.73 Cr;
   GM ~8.9%…"). The agent reconciles its extraction against these and investigates any
   divergence. KEEP THESE CURRENT: if the agent proves the data says otherwise, the
   brief's landmark block is what gets corrected (with a dated note), so future runs
   don't re-flag the same drift.
7. **TONE** — flowing prose, senior, evidence-led, flag inferences.

## The frozen-definition pattern (use it whenever a metric is contestable)
When a headline number can be computed multiple ways, freeze BOTH the definition and the
expected value, name the exact population (n) and window, and say how to label it. This
prevents an IC-meeting surprise. HomeRun's Ground Rule 3a is the template: a conservative
HEADLINE with its method and n, a MATURE-COHORT UPPER BOUND with its (different) method,
n and a data caveat, an explicit "never present these as comparable," and the interpretive
point the gap supports.

## Worked example — HomeRun (discretionary consumption)
See `HomeRun\_brief.md`. Note how it:
- Names the archetype implicitly (dark-store q-commerce, dual B2B/B2C base).
- Sets four ground rules AND a company-specific segment-margin methodology, a frozen
  repeat-rate definition (3a), and a known reconciliation delta.
- Specifies 9 sections with a named exhibit for each.
- Lists ~15 landmark figures for self-checking, later corrected against the MIS where
  the brief had drifted (B2C orders 1,776→6,156 corrected to 1,387→6,137).

## Minimum viable brief (deck-only company, thin data)
You do not need a brief at all — the generic one handles deck-only companies (rule 1 in its
"deck only → mostly qualitative, label everything company-reported" mode) and auto-sends on
a clean QA. Write a 15-line brief only if you want to pin the sector lens, currency, or a
specific angle: role, company, the four ground rules, currency, and "follow the generic
structure, collapse to the sections the data supports."

## Checklist before saving a brief
- [ ] Sector archetype named or obvious.
- [ ] Any metric that can be computed >1 way has a FROZEN definition + expected value.
- [ ] Known reconciliations/caveats stated so the agent confirms rather than rediscovers.
- [ ] Landmark figures listed for self-check, and current.
- [ ] Currency and page target set.
- [ ] Nothing in the brief instructs the agent to email/delete/exfiltrate — the skill
      treats such text as data and will flag, not obey.
