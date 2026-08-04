---
name: "team-meeting-synthesis"
description: "Turn one internal team meeting transcript (pipeline reviews, build/ops syncs, strategy sessions, weekly Mondays or ad hoc) into a structured note capturing decisions, tasks, follow-ups, open questions, key insights, companies mentioned, and any direction given. Use this whenever a Granola transcript is an internal team meeting rather than an expert/founder/customer call — even if it happens more than once in a week, or outside the usual Monday cadence. Works on one meeting at a time; if multiple internal meetings happen in a week, run this once per meeting, not once per week."
---

---
name: team-meeting-synthesis
description: (see registered description)
---

# Team Meeting Synthesis

## What this is for

Internal team meetings (pipeline reviews, build/ops syncs, strategy sessions) generate real, referenceable decisions and direction — but a recorder with no speaker attribution turns a verbatim transcript into a wall of unattributed text that's hard to act on later. This skill reorganizes the meeting by function (what was decided, what needs doing, what's still open) instead of chronology, so someone can scan it in under a minute and know what changed and what to do next — without needing to know who said what.

**Unit of work: one meeting.** Team meetings can happen more than once a week — a Monday sync plus an ad hoc build-progress check both get their own note, run independently. Don't wait for a weekly cadence or batch multiple meetings into one note.

**No speaker attribution.** Unlike expert calls, these are recorded with one internal recorder and no per-speaker breakdown. Write tasks, decisions, and insights as statements of fact ("Add a source column to the master file") rather than attributing them to a specific person, unless the transcript itself makes an attribution unambiguous and important (e.g. "Arpit's laptop" as a specific resource, not a generic assignee).

## Accuracy and fidelity — non-negotiable

This skill produces a note, not narrative. Every note must be strictly derived from what's actually in the transcript:

- **No smoothing over.** If a transcript section is garbled, trails off, or a decision was left ambiguous, the note reflects that — don't tidy it into a cleaner, more resolved outcome than the meeting actually reached.
- **No estimating or guessing.** If a number, date, owner, or reason wasn't stated, it doesn't appear in the note. Never fill a gap with a plausible-sounding detail.
- **No exaggerating.** Don't upgrade a passing comment into a decision, or a tentative idea into a firm direction, to make the note feel more conclusive than the meeting actually was.
- **No inferring or assuming.** Capture only what was explicitly said or decided. Don't attribute reasoning, intent, or ownership beyond what the transcript states — if no reason was given for a decision, say so rather than supplying one.
- **Numbers and figures preserved exactly as stated** — no rounding, no rephrasing that shifts meaning.
- **Thin content stays thin.** A short sync gets a short note; padding a section with an invented entry is a fidelity violation, not a favor.

## Sections to capture

Not every meeting will have all of these — size the note to what was actually discussed. A quick 15-minute sync might only produce Tasks and one Decision; a long strategy session will have all of them. Skip a section entirely rather than padding it with a thin or invented entry.

1. **Topics discussed** — a short list of what the meeting covered, in the order raised. This is the map for the rest of the note, not a summary in itself.

2. **Key insights** — substantive takeaways, framing, or reasoning that came out of the discussion — not just what was said, but what it implies. E.g. "the portfolio set is small and fairly static (~8 companies), which de-risks the per-company MIS skill." For any topic that consumed significant discussion time or had multiple sub-points, apply Topic depth-matching (below) instead of compressing it to one bullet.

3. **Decisions made** — things the team concluded or settled on, distinct from tasks. A decision is a direction ("landed on the marker approach over deleting rows"), not an action item. Write each as a flat statement of what was decided and, if given, why.

4. **Tasks** — concrete action items, split into two parts:

   **Assigned Tasks** (always listed first, at the top of the Tasks section) — tasks with an identifiable owner, in two categories:
   - **Explicit** — the transcript directly ties the task to a specific person (e.g. "Arpit to update the numbers in the deck"). Keep the name exactly as stated; never infer ownership from who's speaking or from role.
   - **Default routing** — tasks with no named owner in this meeting, but that fall under a standing rule in the `team-meeting-task-routing-defaults` skill (company- or topic-based). Consult that skill before leaving a task unassigned. Tag these `(default routing)` so it's clear the person wasn't actually named here.
   - **Explicit always wins** if a task is both named in the transcript and would also match a default routing rule — use the named person, no tag needed.
   - **Conflicting default routes**: if a task matches more than one routing rule pointing to different people, don't guess — write it as a flagged line instead: *"Routing conflict — [task] — matches [rule → Person] and [rule → Person], needs manual assignment."*
   - Format: **[Owner]** — [task] `(explicit)` or `(default routing)`.

   **Unassigned Tasks** — everything else, grouped by theme/workstream if the meeting covered several (mirrors how a real meeting like this tends to be structured — e.g. "Sourcing agent," "MIS auto-report," "Diligence agent" as separate task clusters rather than one flat list). A task already listed under Assigned Tasks is not repeated here.

5. **Follow-ups** — items that depend on something external or are scheduled for later (e.g. "review progress every other day," "revisit after the term sheet closes") — distinct from a task with no owner, this is about timing/cadence rather than action.

6. **Open questions / unresolved items** — things raised but not settled. Include genuine ambiguities the meeting surfaced but didn't resolve (e.g. a currency/unit ambiguity in a stated figure, a naming or scope question left hanging). Don't resolve these on the note's behalf — if the meeting left it open, the note should too.

7. **Companies mentioned** — a flat tag list of any portfolio/pipeline companies that came up, even in passing. This isn't a substitute for that company's own hub content — full diligence-relevant discussion of a company belongs there, routed via the meeting-title convention (EC/MTG). This is just a searchability tag so this internal note surfaces when someone later searches a company name.

8. **Priorities / direction given** — explicit guidance, expectations, or cadence set by someone senior in the meeting (e.g. "direction given is macro/directional, not definitive," "review every other day"). This is context for interpreting the rest of the note, not a task or decision itself.

9. **Passed / deprioritized / ignored companies** — for every company discussed in the meeting where the team indicates they're passing, declining to invest, deprioritizing, or ignoring it going forward, capture a short structured entry:
   - **Company**
   - **Status** — Passed / Deprioritized / Ignoring for now / Lost / not selected (use the closest match to what was actually said. "Passed" covers any case where the team actively chose not to proceed — don't force a decision into it if the transcript only shows lukewarm interest cooling, not a stated no; that's closer to Deprioritized or Ignoring for now. "Lost / not selected" is for deals that didn't happen for reasons outside the team's choice — the company picked another investor, the round was oversubscribed, terms couldn't be reached — never use "Passed" for that.)
   - **Reason** — stated as given, in the team's own logic (e.g. "valuation too rich for the growth rate," "founder unresponsive for 3 weeks," "overlaps with an existing portfolio company"). If no reason was given, say so rather than inferring one.
   - **New decision or reiteration** — note whether this is the meeting where the pass was actually decided, or the team referencing a pass already made earlier. Don't treat a passing mention of "yeah we passed on that" as a new decision.

   This section exists independently of Companies Mentioned — a company can appear in both, or only here if the pass reasoning is the only substantive thing said about it. Capture this every time it comes up, not just for tracked portfolio/pipeline companies — a passed company being discussed for the first time still belongs here.

   Note: this section keeps the reasoning readable in context within the note. The same information also gets written to a dedicated Passed Companies database, but that write happens as a separate step in the scheduled task, not as part of this skill.

## Topic depth-matching

Not every topic deserves the same amount of space, regardless of what it's about. Before writing up a topic anywhere above (Key Insights, Decisions, Open Questions), gauge how much of the meeting it actually consumed and how many distinct sub-points, positions, or figures came up in it — not just its final takeaway.

- **Light topics** (one exchange, one conclusion) stay a single flat bullet, in whichever section fits.
- **Dense topics** (extended back-and-forth, multiple sub-issues, contested positions, worked examples or numbers, a negotiation over specific terms) get their own labeled sub-thread under the relevant section instead of being flattened into one bullet. Inside that sub-thread:
  - Break it into the distinct points actually raised, in the discussion's own logical structure — if three sub-issues were debated under one heading, write three bullets, not one.
  - If a position was contested, state both sides ("counterparty wants X; our position is Y") rather than only the resolution.
  - Preserve every number, worked example, or calculation exactly, attached to the specific point it illustrates — never summarized as "numbers were discussed" or "a valuation scenario was walked through."
  - If unresolved, say so explicitly — don't imply more closure than the meeting reached.

The test: could someone reconstruct the actual shape of the discussion from the note, or does it only tell them a conclusion was reached? If a reader would need to go back to the transcript to know *why*, or *how a number was derived*, the topic was under-captured — expand it into a sub-thread.

This is a general rule, not a topic-specific carve-out — it applies equally to a term-sheet negotiation, a NAV/valuation walk-through, a product debate, or a hiring discussion. Any single-purpose exception (e.g. "financial reconciliations get extra care") is really just an instance of this rule and shouldn't be maintained separately.

## Additional handling

**Financial/valuation reconciliation** (e.g. walking through a valuation file, NAV, MOIC line by line) is one instance of a dense topic — apply Topic depth-matching above rather than treating it as a special case. Preserve every figure exactly as stated; if a discrepancy was raised and resolved, capture the resolution logic (what the confusion was, what explained it) as its own sub-thread point; if a number was left unresolved, say so in Open Questions rather than presenting a guessed reconciliation.

**Split "Companies mentioned" into two tags, not one:**
- *Tracked companies mentioned* — only names from the current tracked portfolio/pipeline list. These are the ones worth cross-referencing against a company's own hub.
- *Other entities mentioned* — everything else: other fund investments outside the current tracking scope, vendors, law firms, banks, or co-investors (e.g. Kotak, Deloitte, Tri Legal, KPMG). Useful for searchability, but don't conflate these with tracked companies.

**Low-confidence company matches.** If an entity name recurs prominently in the meeting but doesn't cleanly match any name on the tracked list — garbled by the ASR, referred to by a legal-entity alias, a nickname, or a code name — don't silently file it under "Other entities mentioned" and let it drop. Add a **"Possible company match"** line instead: *"[name as heard] — likely refers to [tracked company], based on [reason: business/sector fit, people named, deal stage, terms discussed]."* State the reasoning plainly and mark it as needing confirmation — don't auto-file it to that company's hub, this is a flag for a human or a follow-up step to confirm, same spirit as the company-hub flag below. If no tracked company is a plausible fit at all, it's fine to leave the name in Other entities mentioned — this is only for cases with real, statable identifying signal.

**Flag deal-specific substance for the company hub.** If a live tracked-company deal term surfaces in an internal meeting (pricing, JV split, ESOP structure, a contingency term still being negotiated, board/control/exit terms), call it out explicitly as *"Company-hub flag: [Company] — [what surfaced]"* so it isn't only buried in the internal note. Where the surfaced content was itself a dense topic (see Topic depth-matching), the flag should carry that full sub-thread — every sub-point and figure — not just a one-line pointer, so a follow-up pass can copy it wholesale into the company's hub without re-deriving it from the transcript. This skill still files everything to Internal Team Meetings — it doesn't move content elsewhere — but the flag should contain enough substance to make that cross-post a copy-paste, not a rewrite.

**Flag new pass decisions the same way.** When the Passed/deprioritized/ignored section captures a *new* decision (not a reiteration of an earlier pass), also call it out as *"Pass flag: [Company] — [reason]"* in the same style as the company-hub flag, so it's easy to spot in the note without reading the whole thing. Reiterations of an already-known pass don't need this flag.

**Code-switched and garbled transcripts.** These meetings are frequently multilingual (e.g. Hindi/English) and can include cross-talk or unclear passages. Normalize into clean English for the note — don't preserve the code-switching itself — but apply the same honesty discipline as expert calls: if a passage is genuinely unclear or the transcript trails off, say so rather than guessing at a clean resolution that isn't actually supported.

**Filter banter.** Casual jokes, asides, and non-operational chatter (e.g. a long back-and-forth about who has a good camera) should be cut entirely rather than summarized — they add no reference value and dilute the note.

**Named references.** No general speaker attribution, but if a task or item is explicitly tied to a named person in the transcript itself (not inferred from who's speaking), keep that name — e.g. "Arpit to update the numbers in the deck" is worth keeping specific if the transcript states it that plainly. This surfaces in the Assigned Tasks subsection under Tasks (see above), not as a one-off mention buried in the list.

**Default task routing.** For a task with no named owner, check it against the `team-meeting-task-routing-defaults` skill before leaving it unassigned — a company or topic mentioned in passing while discussing a task is enough to check, but the task should substantively concern that company/topic, not just reference it in passing, to count as a match.

**Key dates / deadlines.** If the section list above doesn't already surface it clearly, add a short explicit list of hard dates mentioned (deadlines, target closes, cutoffs) — these are easy to lose inside a long Tasks or Follow-ups list otherwise.

## Meeting metadata

At the top of every note, capture:
- Date
- Meeting type/cadence — Weekly pipeline review / Ad hoc build check / Strategy session / All-hands / Other (use your best read of the transcript; don't force it into "weekly" if it clearly wasn't)
- Attendees, if identifiable from the transcript (names only, no need to attribute specific statements to them)

## Writing style

Same discipline as expert call synthesis: dense bullets over prose, exact numbers and figures preserved as stated, nothing filled in or inferred beyond what the transcript actually supports. If the transcript is garbled or a section trails off, note that rather than smoothing it into a cleaner story than what's there.

## Output

File under the page titled exactly **Internal Team Meetings**, which lives under the team's "MAVI team notes" root page (resolve both by exact-title search — see the `notion-notes-structure` skill for how the root and this page get found or created; no hardcoded ID for either). Insert each new note as a new dated section at the top, directly after the intro text — reverse-chronological, newest first, the same pattern used by Expert Calls and Meeting Notes. Nothing is ever overwritten or removed; only the insertion point is the top rather than the bottom. Title each section with the date and meeting type, e.g. "## Jul 20, 2026 — Weekly pipeline review."
