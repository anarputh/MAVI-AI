---
name: expert-call-synthesis
description: Turn one raw expert call / channel check / KOL call transcript into a single structured, diligence-ready insight card — a stance-led TL;DR plus topic-organized findings, matching the density and shape to what that specific call actually contains. Use this whenever the user uploads or pastes an expert call transcript (PDF or text) and asks to summarize it, pull out insights, write it up for an IC memo, or turn it into diligence notes — even if they just say "summarize this call" or "what did this expert say." Works on one call at a time; if a file contains several experts, apply the same single-call procedure to each one independently.
---

# Expert Call Synthesis

## What this is for

A channel check is only useful if a partner or IC member can scan it in under two minutes and walk away knowing how bullish or skeptical this expert actually was, why, and what's still unverified. A verbatim transcript summary doesn't do that — it pushes the analytical work onto the reader. This skill does that work up front: it reorganizes the call by topic instead of chronology and leads with a stance-based synthesis.

**Unit of work: one call.** Every run of this skill takes a single expert's transcript and produces a single card. If a source file happens to contain several experts, run the procedure below once per expert — don't try to build cross-referencing infrastructure across them unless the user has separately given you notes from other calls to compare against (see the last section).

## Accuracy and fidelity — non-negotiable

This skill produces a diligence card, not narrative. Every card must be strictly derived from what's actually in the transcript:

- **No smoothing over.** If the expert was vague, hedged, contradicted themselves, or trailed off, the card reflects that — don't tidy it into a cleaner, more confident story than the call actually supports.
- **No estimating or guessing.** If a number, date, or figure wasn't stated, it doesn't appear in the card. Never fill a gap with a plausible-sounding value, even a rounded or approximate one.
- **No exaggerating.** Don't upgrade a hedged or lukewarm comment into a strong bullish/bearish stance, or a passing remark into a headline finding, to make the card feel more decisive than the call actually was.
- **No inferring or assuming.** Capture only what the expert actually said. Don't attribute motivation, unstated conclusions, or industry-standard assumptions to them, however plausible it seems.
- **Numbers and figures preserved exactly as stated** — no rounding, no rephrasing that shifts meaning.
- **When in doubt, flag it as a gap or uncertainty rather than resolving it.** An unresolved question is more useful to the reader than a confidently wrong answer.

## Before you write anything: read `references/example-output.md`

That file holds 8 real, finished expert cards from one diligence process, and they are deliberately not uniform — a rich technical operator call runs 7+ topic sections with a highlights block, a sell-side analyst call might run 3 sections with no product/customer content at all because that's not what was discussed, and the shortest call is little more than a TL;DR and two bullet lists. Skim it before writing so you're calibrated on the *range* of legitimate shapes, then actively pick the shape that fits the call in front of you. The most common failure mode is forcing a new, sparse call into a template built for a rich one (padding sections that have nothing real in them), or the reverse — compressing a genuinely dense call down to match a shorter example you happened to read most recently. Match the card to the content, not to whichever example is freshest in mind.

## Step 1: Identify the expert

Capture whatever identifying context the transcript gives you — former or current employer, division, title. If the transcript only labels someone generically ("public market analyst covering EMS"), use that as-is rather than inventing more specific detail. If there's no bio at all, just use "Expert" or whatever the user calls them.

## Step 2: Read the whole call before writing the TL;DR

Experts often open with pleasantries or neutral scene-setting and only reveal their real view once they get into specifics. Read the full call first, then write a 2-4 sentence TL;DR that:

1. Leads with their overall stance (bullish, skeptical, mixed, dismissive, cautiously positive, contrarian relative to what you'd expect, etc.)
2. Gives the core reason(s) for that stance, specific to this call
3. Flags anything that makes this vantage point distinctive (e.g. "the only actual customer we spoke to," "visited the facility directly," "a sell-side analyst with no operational view")

This is a synthesis in your own words, never a quoted excerpt. If a couple of points are so material they deserve to be seen before the reader gets into the full topic breakdown, add a short unlabeled or "SP notes:" bullet list directly under the TL;DR — but only when something genuinely stands out this way, not as a mandatory section. Plenty of good cards go straight from the TL;DR into the topic sections.

## Step 3: List advantages and disadvantages

Right after the TL;DR (and any highlights block), add a short two-column-style scorecard — an **Advantages** list and a **Disadvantages** list — pulled specifically from what *this* expert said about the target company. This is the fastest thing on the page for a reader to scan, so it needs to earn that position: every bullet should be a specific, attributable point ("only Indian company manufacturing both BLDC motors and control cards in-house"), not a vague gesture ("strong team", "some risks exist").

A few things to keep honest here:

- **Don't force balance.** A call that was overwhelmingly dismissive should produce a short or thin Advantages list and a long Disadvantages one, and vice versa — padding either side to make the card look "fair" misrepresents what the expert actually said. It's fine, and common, for one list to be much shorter than the other.
- **Draw only from this call.** Don't pull in advantages or disadvantages from other experts or outside knowledge — this scorecard is what *this* transcript supports, nothing more.
- If a call genuinely gives you almost nothing on one side (e.g. a market-sizing call with no view on the company itself), it's fine to write a single line like "Not addressed in this call" rather than manufacturing content.

## Step 4: Reorganize the call by topic, not chronology

Give each topic cluster a short bolded header naming the subject, driven entirely by what this call actually covered. Don't force a fixed checklist of sections — a market analyst call might never touch "product offering," and that's correct, not a gap to fill. Recurring categories worth having in mind as possibilities, not requirements:

- The target's product/technology offering and what differentiates it
- Customer adoption journey, market share, or wallet share with named accounts
- Competitive landscape — named players, and concretely *why* they do or don't compete (vague "they're a competitor" is much less useful than "they can't do X because of Y")
- Pricing, cost structure, BOM or unit economics
- Regulatory and policy environment
- Stated timeline/roadmap for future plans
- Technical or structural risks, reasons for skepticism
- Valuation or market-sizing framework (common in analyst calls specifically)

If genuine open threads remain after covering everything the expert said, close with a **Gaps and Uncertainties** section naming the specific unresolved questions. Only include this when there's something real to put in it.

## Step 5: Write dense, hierarchical bullets, not prose

Use `•` for a top-level point, `o` for a supporting detail, `▪` for a third level if a detail needs its own sub-point. Prefer terse sub-clauses over full sentences. Preserve every number the expert gave — percentages, currency figures, unit volumes, dates — exactly as stated. Never round, soften, or drop a figure for readability; the specific numbers are usually the entire value of the call.

**Say only what the expert said — nothing filled in.** A bullet earns its place by pointing back to something the expert actually stated, not by being a reasonable-sounding extension of it. Concretely:

- Don't generalize a specific claim into a broader one — if the expert said Godrej takes 70% of controller cards, that's a Godrej-specific figure, not evidence about "the industry" or "most customers" unless the expert said that too.
- Don't carry a claim across time, product, or geography that the expert didn't. If they described the current state, don't extend it into a trend or a forecast on their behalf.
- Don't resolve a gap or contradiction in the call by smoothing it into a clean, consistent story. If the expert was vague, contradicted themselves, or trailed off, the card should reflect that rather than paper over it — write what's actually there, or flag it as an open question in Gaps and Uncertainties.
- Don't add context from outside knowledge (things you know about the industry, the company, or other calls) to round out a bullet. If it didn't come from this transcript, it doesn't belong in this card.
- When you notice yourself writing something because it's *probably* true or *implied* rather than because the expert said it, that's the signal to cut it or soften it back to only what's actually on the page.

**Anchor every bullet to a line before it goes in the card.** For each bullet you draft, locate the specific sentence or fragment in the transcript that it's coming from — not as a citation to show the reader, but as a check you do for yourself in the moment. If you can't point to the line, the bullet doesn't survive: either cut it, or rewrite it to match only what that line actually supports. This is more reliable than writing the bullet first and reviewing later, because it catches drift at the point it happens instead of asking you to notice your own overreach after the fact.

## Before finishing

Before handing back the card, reread it against the transcript once more and check for the specific ways this kind of synthesis tends to go wrong:

- **Every number traces back to the transcript.** Spot-check the percentages, currency figures, unit volumes, and dates in the card against what the expert actually said — nothing rounded, softened, or invented in the retelling.
- **Every claim traces back to the transcript, not just the numbers.** Reread the transcript itself, fresh — not the card you just wrote — and go bullet by bullet checking each one against it. This has to be a re-derivation from the source, not a self-review of your own draft: rereading your own bullets and asking "does this feel right?" will mostly reconfirm whatever you already believed while writing them. If you can't point to the line that supports a bullet, cut it or rewrite it to match what that line actually says.
- **Nothing got smoothed over.** If the expert was vague, hedged, contradicted themselves, or left something unresolved, that should still be visible in the card — not tidied into a cleaner, more confident story than the call actually supports.
- **The scorecard isn't padded.** If Advantages or Disadvantages came out lopsided, that's fine and expected — go back and cut anything added just to make the two columns look more even.
- **The card's shape matches this call, not a template.** If a section reads thin or generic, ask whether the expert actually said enough to support it, or whether it's there because the example cards had a section like it.
- **Nothing is presented as more certain than the expert was.** Hedged or speculative statements from the expert should still read as hedged in the card, not tightened into flat assertions.

If any of these turn up a problem, fix it before handing the card back rather than leaving it for the reader to catch.

## Filing as memory: metadata and cross-call checks

Everything above produces the card itself. When this skill is being run as part of the daily memory pipeline (rather than a one-off "summarize this call" request in chat), two additional things are needed alongside the card:

**Filing metadata.** Capture these as structured fields, not just prose inside the card:
- Company (which tracked portfolio/pipeline company)
- Expert affiliation (same identifying line used in Step 1, but as its own field)
- Call type — Founder / Customer-channel-check / Co-investor / Sell-side analyst / Internal working session
- Date of the call
- Signal strength (High/Medium/Low) — based on how direct and credible the source is (a direct customer or founder is High; a co-investor with no firsthand diligence, or a secondhand/thesis-level view, is Low)
- Relationship disclosure — any personal/professional closeness between the expert and the company's founders that the call itself surfaces (leave blank if none). This should already be visible in the TL;DR per Step 2, but it also needs to be a filterable field, not just a caveat buried in prose.
- Source link — the underlying transcript/recording

This skill always produces the card and this metadata regardless of what else exists for the company — it does not compare against other calls or maintain any cross-call artifact. Cross-call reconciliation (e.g. an inconsistency table) is handled separately, outside this skill.

## Output

Default to matching whatever document type the user has been working in during this conversation (Word doc, markdown, plain chat). If nothing's been established yet, plain markdown in chat is a fine default — ask only if the destination genuinely isn't clear (e.g. they mention it's going into an IC memo, which might mean docx). Title the card with the expert's identifying line as the header, the same way the examples do.
