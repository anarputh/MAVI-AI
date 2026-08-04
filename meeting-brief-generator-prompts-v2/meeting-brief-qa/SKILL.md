---
name: meeting-brief-qa
description: Independently verify a just-generated meeting brief against its source Notion pages before it's logged as ready to send. Use this as an isolated second pass — never as a continuation of the same call that generated the brief — immediately after meeting-brief produces a brief and before it's written to the Meeting Briefs database. Checks fact-traceability, completeness, window logic, and provenance-label accuracy. Does not judge writing quality or prioritization — that's a separate, human-scored dimension.
---

# Meeting Brief QA

## What this is for

`meeting-brief` is trusted to follow its own Sourcing rules while writing. This skill checks whether it actually did — a second, independent pass over the same source material, run by a call that never saw the brief being written and has no stake in defending it.

This skill checks **source correctness only**: did the brief say things that are actually in the source pages, and did it cover everything material that's there. It does not evaluate whether the brief is well-organized, well-prioritized, or well-written — that's output quality, and it needs human judgment (or a separately-designed check), not this one.

## Isolation rule — read first, this is the point of the skill

This must run as a fresh call with no visibility into the generation step:

- **Do not** run this as a follow-up turn in the same conversation/session that produced the brief.
- **Do not** pass along the generation step's reasoning, draft history, or chain-of-thought "for context."
- **Do not** frame the input as "your brief" or "the brief you wrote." It is simply a document to check, with no author identified.
- This skill re-fetches every source page itself, from scratch. It never reuses source content that was fetched by the generation step — a stale or selectively-fetched copy defeats the point of an independent check.

If this ever runs inside the same trajectory as `meeting-brief` — same session, same context window — treat that as a setup bug, not a variant. The value of this skill is entirely in the isolation; without it, this becomes the generating model reviewing its own homework.

## Inputs

- The finished brief (full text, as it will be logged to Notion)
- The company name it's for

Nothing else. No draft history, no explanation of how it was produced.

## Step 1: Independently fetch the source pages

Same four sources `meeting-brief` is scoped to — fetch them fresh:
- The company's **Meeting Notes** page
- The company's **Other Notes** page
- The company's **Expert Calls** page — every card, in full
- **Company-hub flags** referencing this company in Internal Team Meetings notes

## Step 2: Fact-traceability check

Go through the brief claim by claim. A "claim" is anything specific: a number, a date, a quote, a named commitment, a stated fact attributed to a person or call. For each one, check whether it's actually present in the source pages fetched in Step 1.

- **Traces cleanly** — fine, move on.
- **Doesn't trace to anything on file** — flag as a fabrication risk. This is the highest-severity finding: content in the brief that isn't grounded in the hub at all.
- **Traces, but is distorted** — the source says one thing and the brief states it differently (wrong number, wrong direction, wrong attribution). Flag as a distortion, separate from a clean fabrication, since the root cause and fix differ.

Be literal here — paraphrase is fine, invention is not. The bar is "does the source support this," not "does this sound plausible."

## Step 3: Completeness check

Independently determine what the brief *should* have covered, then diff against what it did.

- **Expert Calls**: go card by card — count them. Does the brief reference material from every card, or only some? Check specifically whether each card's Gaps and Uncertainties section and every row of any Inconsistencies table made it in if material.
- **Meeting Notes / Other Notes**: any open Follow-ups, open Asks (ours or theirs), or red flags in the window the brief claims to cover that aren't reflected anywhere in the brief.
- **Internal Team Meetings**: any company-hub flag in the window that's absent from the brief.

List anything material that's missing. "Material" means it would plausibly change what someone should ask or know walking into the meeting — not every passing mention needs to appear.

## Step 4: Window logic check

Check the brief's stated "window covered" against what Meeting Notes actually shows:
- If Meeting Notes has prior entries, does the brief correctly anchor to the most recent one?
- If Meeting Notes is empty, does the brief correctly fall back to the earliest Expert Calls entry and say so, rather than silently picking an arbitrary start point?

## Step 5: Provenance-label check

For every claim in the brief labeled with a signal-strength framing, verify the label matches what's actually true of the sources:
- **"Independently corroborated" / "raised in N sources"** — confirm there really are 2+ separate external sources landing on this without referencing each other. If it's actually one source restated internally, this is an inflated label — flag it.
- **"Internally discussed"** — confirm it traces to exactly one external source, later discussed internally, not treated as external corroboration.
- **Single source / unconfirmed** — should be the default whenever the above two don't clearly apply.

Inflated provenance is a specific, high-value thing to catch — it changes how much weight a founder conversation should give an "open item."

## Step 6: Output verdict

Return a structured result:

```
Overall: PASS | FLAGGED
Source correctness: [1-5]

Fabrications (claims with no source support):
- ...

Distortions (claims that trace but are stated incorrectly):
- ...

Missed items (material content from source pages absent from the brief):
- ...

Window logic: OK | INCORRECT — [explain]

Provenance issues (inflated or understated signal-strength labels):
- ...

Summary: [one line]
```

Score of 5 = clean traceability, full coverage, correct window, accurate provenance. Deduct for each category of issue found; a single fabrication should cap the score well below "passing" regardless of how good everything else is — a hallucinated fact is a different order of problem than a missed minor detail.

`PASS` only if there are zero fabrications, zero window-logic errors, and no more than minor/low-materiality missed items. Anything else is `FLAGGED`.

## Integration note

This runs as Step 4.5 in the meeting-brief-generator scheduled task, between brief generation and the Notion write. No database schema changes — the verdict isn't persisted as a property.

- **PASS** → proceed straight to the Notion write (Step 5), unchanged.
- **FLAGGED** → do not write to Notion yet. Hand the brief and this verdict to `meeting-brief-repair` (Step 4.6). Once repaired, the brief proceeds to Step 5 as normal — the Notion row looks like any other generated brief, with no visible trace that it needed a fix.

The structured verdict (score + issue list) is still useful to keep around for your own reference (e.g. logged in the task's run output or your Loop Lab), even though it isn't written into Notion.
