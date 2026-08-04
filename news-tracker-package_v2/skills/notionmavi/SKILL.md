---
name: "notionmavi"
description: "Use whenever the prompt starts with the marker \"/notionmavi\" (case-insensitive), OR a close 1-2 character typo of it, e.g. \"/notionmvai\", \"/notoinmavi\", \"/notionmavii\" (transposed, missing, doubled, or swapped letters). This is an explicit user-controlled trigger — always consult this skill when the marker or a near-miss typo of it leads the prompt, even if the rest looks like a normal question. Do NOT trigger on company names, the bare word \"notion\", \"notionmavi\" appearing mid-sentence, or company questions with no marker attempt — only an exact or small-typo leading marker fires this skill. Answers whatever question follows the marker, grounded strictly in the user's Notion workspace (company hubs, Portfolio News Tracker, Meeting Briefs log) instead of general knowledge or web search, with footnote-style citations back to the specific Notion source."
---

# NotionMAVI Query

The user uses `/notionmavi` at the start of a prompt as an explicit switch: "answer this using my Notion data, not your general knowledge." Everything after the marker is a normal, open-ended question — there is no fixed question format and no fixed output template. Answer whatever was actually asked, the way you normally would, but ground it in retrieved Notion content instead of memory or assumption.

This skill has no hardcoded page or database IDs anywhere in it, on purpose — it's meant to work unmodified in anyone's own Notion workspace, not just the one it was originally written against. Every anchor page or database below is found by an exact-title search, never by a literal ID pasted into this file. If you ever find yourself about to write a specific `https://app.notion.com/p/...` URL or raw page ID into this skill, stop — that value is only true in one person's workspace and will silently point at the wrong thing (or nothing at all) for anyone else who installs it.

## Step 1 — Parse

Strip the leading marker — whether it's the exact `/notionmavi` or a close typo of it (e.g. `/notionmvai`, `/notoinmavi`). Whatever remains is the actual question. It could be about one company, several, a comparison, a specific fact, an open-ended "what's going on with X," a request to list something across companies, etc. Don't assume a shape — read the question and figure out what's actually being asked.

If the question doesn't name a company or topic clearly enough to know what to search for, ask a brief clarifying question rather than guessing.

## Step 2 — Resolve the root, then the workspace anchors (once per conversation)

Everything this skill reads lives under a single page titled exactly **MAVI team notes**. Resolve it first, then resolve the four anchors as children of it:

1. Search the workspace for a page titled exactly "MAVI team notes". If more than one match turns up, don't guess which is the real root — say so explicitly and ask the user to confirm rather than picking one.
2. Under that root, resolve these four by exact-title search — not a fuzzy/semantic search, since these are known, specific artifacts you're confirming the location of, not discovering:
   - **Companies** — the parent page for all company hubs (each hub in turn has Meeting Notes, Expert Calls, Other Notes sub-pages).
   - **Internal Team Meetings**
   - **Portfolio news tracker** (database)
   - **Meeting Briefs** (database)

Hold onto whatever IDs the root and the four anchors resolve to for the rest of this conversation — don't re-search for the same one twice, and never fall back to a previously-remembered ID from a different session or a different workspace. If the root itself, or any of the four anchors under it, can't be found by exact title, say so explicitly rather than guessing at a similarly-named page or silently proceeding without it.

**Excluded — never use:** any page titled exactly "Pass Patterns" (found, if at all, as a child of the same root). Resolving it is only to confirm it should be excluded — do not fetch it, search within it, or cite it. If a search result surfaces it anyway (e.g. it matched a broader query), discard that result and continue looking within the four anchors above only.

## Step 3 — Retrieve

Use the Notion MCP tools (`notion-search`, `notion-fetch`, `notion-query-data-sources` / `notion-query-database-view` as relevant), scoped to the four anchors resolved in Step 2 — don't answer from memory of past conversations about the company, and don't fall back to general/web knowledge about the company.

**Use judgment on `content_search_mode` rather than a fixed rule.** Two things are confirmed true on this workspace: (1) auto-selection (omitting the parameter) defaults to `workspace_search`, plain keyword/property matching; (2) explicitly passing `content_search_mode: "ai_search"` works and ranks meaning-based, paraphrased questions noticeably better. Given that:
- If the question's own wording is likely to appear close to verbatim in the source (a name, a figure, a specific term, an exact phrase the user is quoting back), plain keyword search is often faster and just as accurate — `workspace_search` (the default) or an outright `notion-fetch` on a known/likely page is fine, and fetching a specific page directly is always preferable to searching at all when the destination is already known.
- If the question is paraphrased, open-ended, or conceptual — asking about an idea, a theme, or "did we ever discuss X" without X's exact wording — pass `content_search_mode: "ai_search"` explicitly, since the default keyword mode has been shown to return diffuse, low-relevance results on this kind of query.
- If a first attempt (either mode) doesn't surface a confident answer, try the other mode before concluding the information isn't there — don't stop at one search style's null result.
- If an `ai_search` call ever errors specifically on that parameter (e.g. an entitlement/upgrade error), fall back to the default for that call and say so explicitly in the answer, so the user knows semantic search wasn't used for that particular question.

If a search scoped to the resolved anchors doesn't surface what's needed, say so explicitly in the answer rather than expanding the search elsewhere. Do not run an unscoped `notion-search`, search outside the four resolved anchors, or use any other data source (including Airtable) to fill the gap — this skill's retrieval is strictly limited to the pages and databases resolved in Step 2.

**If the question names one or more specific companies**, don't rely on `notion-search` ranking to find their content. Fetch the resolved `Companies` page's children once to find that company's hub, then fetch its full known sub-page tree directly and completely — Meeting Notes, Expert Calls, and Other Notes. This guarantees nothing from that company's own pages is missed, regardless of how large the overall workspace grows — a named company's page count stays small and fully enumerable even as the workspace as a whole doesn't. Reserve `notion-search` for questions that don't name a company (cross-company or thematic questions), where there's no fixed set of pages to fetch directly.

If the question spans multiple companies, fetch each one's relevant pages rather than searching once and guessing.

## Step 4 — Answer

- Answer only using what you retrieved from the resolved anchors. If something isn't there, say so explicitly rather than filling the gap from general knowledge, inference, or any source outside this skill's scope.
- If different sources conflict (e.g. two calls give different numbers), surface the conflict rather than picking one silently.
- Match the length and shape of the answer to the question itself — a quick fact gets a short answer, an open-ended "what's the full picture" gets a fuller one. No fixed template.
- No need to mention that you searched Notion or explain your retrieval process — just answer, the way you would with any grounded question.

## Step 5 — Cite (footnote style)

Every substantive claim gets a footnote marker; sources are listed once at the end.

- Mark each claim inline with a bracketed number right after it, e.g. `ARR is ₹40Cr as of Q1 [1].`
- Number sources in the order they're first cited. If the same source supports a later claim, reuse its existing number — don't create a duplicate.
- At the end of the answer, add a `**Sources**` list, one line per number, formatted as:
  `[1] <Meeting/page name> — <date> — <Notion link>`
  e.g. `[1] Atomberg Innovations, Company Meeting — 12 Jun 2026 — https://app.notion.com/p/...`
- Use the actual page/meeting title and date from the retrieved content, and the real Notion URL (from the `url` field in fetch/search results) — never a placeholder or guessed link.
- If a claim draws on multiple sources, stack the markers: `...grew 3x YoY [1][2].`
- Keep this separate from the claim-conflict handling above: if two sources disagree, cite both inline at the point of disagreement (`Founder said X [1], but the March expert call said Y [2].`) rather than footnoting only one side.
- For very short answers (a single fact, one source), a footnote is still fine — `[1]` inline plus a one-line Sources footer — don't skip it just because the answer is brief.
