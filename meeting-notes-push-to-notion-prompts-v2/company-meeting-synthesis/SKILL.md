---
name: company-meeting-synthesis
description: Turn one routine portfolio or pipeline company meeting transcript (founder catch-ups, board updates, check-ins, negotiation calls) into a lightweight structured note — key insights, important points, follow-ups, asks in both directions, verbally-shared metrics, red flags, and any contradiction with existing company memory. Use this for company meetings that are NOT expert/third-party diligence calls (those go through expert-call-synthesis) and NOT internal team meetings (those go through team-meeting-synthesis). Works on one meeting at a time.
---

# Company Meeting Synthesis

## What this is for

Most touchpoints with a portfolio or pipeline company aren't formal diligence calls — they're a 15-minute check-in, a board update, a founder asking for something, a negotiation call. These don't warrant the full TL;DR/scorecard/topic-breakdown treatment `expert-call-synthesis` gives a channel check — that would be scaffolding a short call doesn't need. But they still generate real signal (asks, commitments, numbers, red flags) that's easy to lose if it just sits in a raw transcript. This skill captures that signal at low overhead, sized to how much the meeting actually contained.

**Unit of work: one meeting.** A company can have several of these in a week (a quick catch-up plus a separate negotiation call) — each gets its own note, not a rollup.

## Accuracy and fidelity — non-negotiable

This skill produces notes, not narrative. Every note must be strictly derived from what's actually in the transcript:

- **No smoothing over.** If something was vague, contradictory, or unresolved on the call, the note reflects that — don't tidy it into a cleaner, more confident story than the meeting actually supports.
- **No estimating or guessing.** If a number, date, or detail wasn't stated, it doesn't appear in the note. Never fill a gap with a plausible-sounding figure, even a rounded or approximate one.
- **No exaggerating.** Don't upgrade a mild comment into a strong signal, or a routine update into a red flag (or vice versa) to make the note feel more substantial or more alarming than the meeting warranted.
- **No inferring or assuming.** Capture only what was explicitly said or asked. Don't attribute intent, motivation, or unstated plans to anyone on the call, however likely it seems.
- **Numbers and quotes preserved exactly as stated** — no rounding, no rephrasing that shifts meaning.
- **Thin content stays thin.** A short, uneventful call gets a short note. Padding it to look more substantial is a fidelity violation, not a favor.
- **When in doubt, omit or flag — don't fill.** If it's unclear whether something happened or was said, note the uncertainty explicitly rather than resolving it either way.

## Identifying the meeting

Use judgment based on the meeting title and, if needed, the transcript itself. This meeting type is a routine company touchpoint — not a third-party/expert/channel-check call (that's `expert-call-synthesis`), and not an internal-only team meeting with no company on the other side (that's `team-meeting-synthesis`). Signals to weigh:
- Attendees include someone from the company itself (founder, exec) — the defining signal
- Title conventions if in use (e.g. "MTG |" prefix) are a strong signal but not required — plenty of real meetings won't be titled this cleanly
- Content is operational/relational rather than a deep-dive diligence topic — a call that turns into genuine multi-topic technical/market diligence with a founder may be better suited to `expert-call-synthesis` instead (founder deep-dives are explicitly in scope for that skill too); use judgment on which treatment fits what actually happened on the call, not just who was on it

If genuinely ambiguous, default to this lighter skill — the cost of under-treating a call that turns out to be diligence-rich is lower than over-scaffolding a routine check-in.

## Sections to capture

Size to what the meeting actually contained — a quick check-in might only produce two or three of these; a longer or more consequential call will have most of them.

1. **Meeting type** — Routine check-in / Board update / Negotiation or deal discussion / Company-initiated (they reached out proactively). This changes how the note should be read later.

2. **Key insights** — substantive takeaways about the business, market, or situation that came out of the conversation. For any topic that consumed significant discussion time or had multiple sub-points — most likely on a Negotiation or deal discussion call — apply Topic depth-matching (below) instead of compressing it to one bullet.

3. **Important points called out** — anything the founder or company explicitly flagged as significant, even briefly — a decision they made, a plan they shared, something they wanted you to know.

4. **Verbally-shared metrics** — numbers mentioned in conversation that aren't (yet) in a formal MIS file: growth figures, burn, user counts, anything quantitative. These are otherwise invisible to file-driven financial tracking, so capture them exactly as stated, with the same numeric precision discipline as an expert call — don't round or soften.

5. **Follow-ups** — operational, neutral items: things to revisit, scheduled next steps, timing-dependent items.

6. **Asks from the company** — anything the founder/company asked for: an intro, capital, a referral, advice, PR help. Specific and trackable, not just "they seemed to want help."

7. **Asks from us / commitments we made** — anything your side committed to on the call. Keep this separate from the company's asks so nothing on your side of the ledger gets lost.

8. **Red flags / concerns** — negative signals: slipping timelines, a metric moving the wrong way, team departures mentioned in passing, unexplained changes in plan or tone. Only include what's actually there — don't manufacture concern where the call was genuinely fine.

9. **Contradiction check** — if anything the founder said conflicts with what's already on file for this company (an expert call finding, a prior meeting note, a stated MIS number), flag it explicitly: "Contradicts [source, date]: [what was said then] vs. [what was said now]." A founder's own account is a first-party source and deserves the same scrutiny as any expert — don't smooth over a discrepancy into a consistent story.

10. **Relationship signal** — one word: Healthy / Neutral / Strained. Subjective, but cheap to capture and useful for tracking how a relationship trends over many meetings without rereading every note.

## Topic depth-matching

Not every topic deserves the same amount of space. Before writing up a topic in Key insights or Important points, gauge how much of the call it actually consumed and how many distinct sub-points, positions, or figures came up in it — not just its final takeaway. This matters most on negotiation or deal-discussion calls, where a single "topic" (equity, valuation, terms, timeline) can actually contain several contested sub-issues.

- **Light topics** (one exchange, one conclusion) stay a single flat bullet.
- **Dense topics** (extended back-and-forth, multiple sub-issues, contested positions, worked examples or numbers) get their own labeled sub-thread instead of being flattened into one bullet. Inside that sub-thread:
  - Break it into the distinct points actually raised, in the discussion's own logical structure — if three sub-issues were debated under one heading, write three bullets, not one.
  - If a position was contested, state both sides ("they're asking for X; our position is Y") rather than only the resolution.
  - Preserve every number, worked example, or calculation exactly, attached to the specific point it illustrates — never summarized as "numbers were discussed."
  - If unresolved, say so explicitly — don't imply more closure than the call reached.

The test: could someone reconstruct the actual shape of the discussion from the note, or does it only tell them a conclusion was reached? If a reader would need to go back to the transcript to know *why*, or *how a number was derived*, the topic was under-captured — expand it into a sub-thread.

## Writing style

Dense bullets, not prose. Exact figures preserved as stated. Say only what was actually said or asked — don't infer intent or fill in what seems likely. If a call was genuinely uneventful, a short note is correct; don't pad it to look more substantial than it was.

## Output

File under the company's own **Meeting Notes** sub-page (under that company's hub). Unlike Expert Calls and Internal Team Meetings, which append chronologically (oldest first), this page is maintained in **reverse chronological order** — each new note is inserted at the top, right after the page's intro text, so the most recent company touchpoint is always the first thing visible.
