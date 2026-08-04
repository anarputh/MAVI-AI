---
name: "meeting-brief"
description: "Prepare a pre-meeting brief for an upcoming company meeting — confirms the meeting on Google Calendar, pulls all Granola calls (company meetings and expert/channel calls) with that company since the last touchpoint, and compiles a prioritized list of open items to raise. Use this whenever the user asks to be briefed, prepped, or given open items/questions ahead of a meeting with a specific company — e.g. \"brief me for my meeting with Atomberg\", \"what should I ask Skylark next call\", \"prep me for the Ideaforge meeting.\""
---


# Meeting Brief

## What this is for

Walking into a meeting cold means re-asking questions that were already answered, or missing threads that were left open last time. This skill compiles everything unresolved across every call touching a company — not just the last meeting with them, but expert/channel calls in between — into one short, prioritized list.

## Sourcing rules — read first

This skill is grounded strictly in the company's own Notion hub. It draws from exactly these pages and nothing else:
- The company's **Meeting Notes** page
- The company's **Other Notes** page
- The company's **Expert Calls** page — every card, in full, not a subset judged most relevant
- **Company-hub flags** referencing this company in Internal Team Meetings notes

**Never use web search or general/model knowledge to fill in, contextualize, or supplement anything in this brief.** If something isn't in the four sources above, it doesn't go in the brief — say the gap exists rather than reaching outside the hub to fill it.

**Coverage must be exhaustive, not judgment-selected.** Go through every card on the Expert Calls page individually — every Advantages/Disadvantages list, every Gaps and Uncertainties section — and every row of the Inconsistencies table. Do not stop once you have "enough" good items; a partial pass that feels sufficient is exactly the failure mode this skill needs to avoid. If the page has 10 cards, the brief-writing pass touches 10 cards, not the 3-4 that seem most material at a glance.

**Label provenance precisely — don't inflate signal strength.** These are different things and must be described differently:
- *Independently corroborated*: two or more separate external sources (different calls, different people) landing on the same fact without referencing each other — e.g. two experts independently estimating similar breakeven scale. Only this case gets "raised in N sources" framing, since it's a genuine strength-of-signal marker.
- *Internally discussed*: a fact from one external source (a founder call, an expert call) that your own team later discussed in an internal team meeting. This is still one source, restated — say so plainly ("from the Jul 6 founder call, also discussed internally on Jul 13"), never as if it were independently confirmed.
- *Single source, unconfirmed*: exactly what it says — flag as coming from one place, no corroboration.

Every item in the brief should carry its specific source (which page, which card/entry, which date) so provenance is checkable at a glance, not just asserted.

## Step 1: Confirm the meeting

Search Google Calendar (`list_events` with `fullText` matching the company name, or search by attendee domain if known) for the upcoming meeting. Confirm date, attendees, and company name/spelling. If nothing matches, ask the user to confirm the company name or point you to the right event rather than guessing.

## Step 2: Find the last touchpoint

Fetch the company's **Meeting Notes** page (reverse chronological — most recent entry is first) to find the most recent company meeting. This anchors the "since when" window. If the page is empty, use the earliest available Expert Calls entry instead and say so in the brief rather than silently assuming a window.

## Step 3: Collect open items since that touchpoint

Everything needed should already be on file — this skill reads existing synthesized content, it does not re-synthesize calls itself (that's handled by the daily team-meeting-synthesis, company-meeting-synthesis, and misc-meeting-synthesis scheduled tasks, and the daily expert-call processing pipeline). Per the Sourcing rules above, work through each of the four sources completely, not selectively:

- From the company's **Meeting Notes** page: unresolved Follow-ups, open Asks from the company, and — importantly — open Asks from us (commitments made that haven't been closed out), from every entry since the last touchpoint
- From the company's **Other Notes** page: any red flags, contradiction checks, or notable points from miscellaneous company-relevant calls since the last touchpoint — weighted per the Sourcing rules above, since this page skews toward more secondhand/informal sources
- From the company's **Expert Calls** page: every card's Gaps and Uncertainties section, and every row of the Inconsistencies Flagged Across Calls table — the full page, not a subset
- Any **Company-hub flags** raised in Internal Team Meetings notes since the last touchpoint that reference this company — labeled per the Sourcing rules as "internally discussed," not treated as independent corroboration
- Any **Contradiction check** flags from Meeting Notes or Other Notes entries, since these specifically need to be raised with the founder to resolve

If a transcript from the last day or two hasn't been processed into the hub yet (the daily tasks run EOD), note that explicitly rather than presenting the brief as fully current.

## Step 4: Compile the brief

Produce a short brief with:

1. **Header**: company name, meeting date/attendees, window covered ("since your [date] meeting with [company]").
2. **What's changed**: 2-4 sentence summary of the most material new information since the last touchpoint, in your own words.
3. **Open items to raise**, grouped by source:
   - From meetings with the company itself (including any commitments *we* owe *them*, flagged separately so they don't get missed)
   - From expert/channel calls (full pass per Sourcing rules — every card)
   - From Other Notes (miscellaneous/informal sources)
   - Any unresolved contradictions between what the founder has said and other sources on file

   Deduplicate near-identical items, but only collapse genuinely independent corroboration into "raised in N sources" — see the provenance rules above. Don't merge a single fact with its internal discussion into a false multi-source signal.
4. Skip items already answered by a later entry in the same window — an open item from an earlier call that a subsequent one resolved shouldn't appear.
5. Before finalizing, re-check against the Sourcing rules: did this pass touch every card on the Expert Calls page, not just the ones that seemed most relevant? Is every "raised in N sources" claim actually independent corroboration, not a single fact restated internally?

## Output

Plain markdown, matching whatever the user has asked for elsewhere in the conversation, or sent directly (chat/email) when run as part of the pre-meeting scheduled task. Keep it scannable — this is meant to be read in under a minute right before walking into a meeting, not a full memo.
