---
name: meeting-brief-repair
description: Fix a meeting brief that meeting-brief-qa flagged, using QA's itemized findings as the fix list. Use this only after meeting-brief-qa returns FLAGGED — takes the flagged brief, the QA verdict, and the source pages, and repairs exactly the issues named. Never runs on a brief that passed QA, and never invents fixes beyond what QA identified. Always followed by a fresh, isolated re-run of meeting-brief-qa on the output — this skill does not certify its own fix.
---

# Meeting Brief Repair

## What this is for

`meeting-brief-qa` finds problems; it doesn't fix them, and it shouldn't — a skill that both critiques and edits the same document blurs the isolation that makes the critique trustworthy. This skill is the fix step: bounded, targeted, and scoped strictly to what QA actually flagged.

## Isolation and scope rules — read first

- This skill only runs when the prior QA pass returned `FLAGGED`. Never run it on a brief that passed.
- Fix **only** the issues QA itemized. Do not re-review the brief from scratch, do not make stylistic edits, do not "improve" sections QA didn't flag. Scope creep here reintroduces exactly the unverified-content risk QA exists to catch — anything this skill adds is, by definition, un-QA'd until the re-check.
- This skill does not certify its own output. It always hands off to a fresh, isolated re-run of `meeting-brief-qa` afterward — this skill does not mark anything as fixed or passing.
- Run once per flagged brief. If the re-QA pass still flags it, do not run repair again automatically — that's an escalation to a human, not another repair attempt (see Integration note).

## Inputs

- The flagged brief (full text)
- The QA verdict from `meeting-brief-qa` — fabrications, distortions, missed items, window-logic errors, provenance issues, verbatim as QA reported them
- The company's source pages: Meeting Notes, Other Notes, Expert Calls, Internal Team Meeting company-hub flags (fetch fresh, same as QA did — don't assume QA's fetch is still accurate/available)

## Step 1: Work through the QA findings one category at a time

**Fabrications (claims with no source support):** Remove the claim entirely. Do not attempt to reformulate it into something "close enough" that might be supportable — if it wasn't grounded, cut it. Check whether removing it leaves a section with a gap that needs a "no data on this" note instead of just vanishing silently.

**Distortions (claims that trace but are stated incorrectly):** Correct the specific number, date, attribution, or direction to match what the source page actually says. Don't rewrite the surrounding sentence beyond what's needed to fix the distortion.

**Missed items (material content absent from the brief):** Add them, in the same style/section structure as the rest of the brief (open item, contradiction, gap — whichever category QA identified it as). Cite the same source/date convention the rest of the brief uses.

**Window logic errors:** Correct the stated "window covered" line to match what Meeting Notes actually shows, per the same rule `meeting-brief` uses (most recent entry, or earliest Expert Calls entry with an explicit fallback note if Meeting Notes is empty).

**Provenance issues:** Relabel the claim's signal-strength framing to match reality — downgrade an inflated "independently corroborated" claim to "internally discussed" or "single source" as QA determined, or correct an understated label if QA found the opposite case.

## Step 2: Leave everything else untouched

Anything not named in the QA verdict stays exactly as generated. Resist editing adjacent sentences for flow after a fix — a slightly awkward transition is a smaller problem than an unreviewed edit slipping through.

## Step 3: Output

The repaired brief, full text, same format as the original. Note internally (for the log, not the brief body) which specific fixes were applied, mapped to which QA finding — this is useful for the loop/scoring history even after the brief itself is clean.

## Integration note

This is Step 4.6 in the meeting-brief-generator scheduled task:

- **Step 4.5:** `meeting-brief-qa` runs fresh/isolated on the generated brief. If Passed, skip straight to Step 5 (the Notion write) — nothing else changes.
- **Step 4.6 (this skill, only if Flagged):** repair the named issues. Once done, the brief proceeds to Step 5 as usual — same fields, same write, no schema changes, no visible marker that a fix happened.
- Run repair once per flagged brief, not in a loop. If you want a safety net for the case where the fix itself is incomplete, the cheapest option is a second silent `meeting-brief-qa` pass right after repair (Step 4.7) that only decides whether to proceed to Step 5 or notify the user directly — it doesn't have to write anything to Notion to be useful. Worth adding once the basic flag → repair path is running, even if it's skipped for now.
