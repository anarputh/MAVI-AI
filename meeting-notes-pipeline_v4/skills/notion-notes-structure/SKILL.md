---
name: notion-notes-structure
description: Bootstraps the Notion structure the meeting-notes pipeline depends on, all under a single root page titled exactly "MAVI team notes" — a company hub (Meeting Notes / Expert Calls / Other Notes sub-pages), the Companies parent page, the Internal Team Meetings page bundled with the Passed Companies database and Pass Patterns page, and the Raw Meeting Notes Log archive database — creating each one (including the root itself) the first time it is needed rather than requiring it to pre-exist. No hardcoded page IDs: everything is found by exact title, so it installs cleanly in any Notion workspace, as long as that workspace's own notes live under its own "MAVI team notes" page. Use whenever a meeting-processing skill or scheduled task (daily-meeting-notes-push-to-notion, weekly-company-scan, deal-sourcing, or similar) is about to archive a meeting and the log database might not exist, needs to file a note for a company with no hub yet, or is filing an internal team meeting with no Internal Team Meetings page yet.
---

# Notion Notes Structure

## What this is for

The meeting-notes pipeline (`daily-meeting-notes-push-to-notion` and the four
synthesis skills it calls) assumes a specific Notion shape already exists,
all living under one root page: a `Companies` parent page, one hub per
tracked company with three fixed sub-pages, an `Internal Team Meetings`
page, a `Passed Companies` database, a `Pass Patterns` page, and a
`Raw Meeting Notes Log` archive database. That shape used to be maintained
by hand — a live "New Company Template" page that got duplicated and
renamed for each new company, with the databases just assumed to always be
there. This skill replaces that: the structure itself is defined in this
skill's `assets/` folder, so creating it doesn't depend on any of these
pages or databases continuing to exist untouched — only the root page's
name has to be agreed on.

**This skill only creates structure. It never files a note itself** — the
calling skill/task creates whatever's missing, then proceeds with its own
filing logic (company-meeting-synthesis, expert-call-synthesis, etc.) exactly
as it would have if the structure had already existed.

## The root: "MAVI team notes"

Every artifact this skill manages lives under a single page titled exactly
**MAVI team notes**. This is a fixed, agreed-on name — not a fixed ID — so
it works the same way in anyone's own Notion workspace: each person's
workspace has its own page with this exact title, and everything scopes
under that person's own copy of it. Nothing in this skill ever references
a specific page ID or URL for the root or for anything under it.

**Resolving the root (do this once per run, before anything else):**
1. Search the workspace for a page titled exactly "MAVI team notes".
2. If found, use it for every subsequent lookup/creation this run — hold
   onto its ID, don't re-search for it.
3. If not found, create it as a new top-level, workspace-level page (no
   parent) with this content:
   ```
   Root page for the team's Notion note-taking system — company hubs, internal team meetings, and the pass-tracking database all live under here. See the notion-notes-structure skill for what's supposed to exist below this page.
   ```
   Then use the new page's ID for everything else this run.

Scoping every lookup under this one resolved root (rather than searching
the whole workspace for each of the five top-level artifacts individually)
is deliberate: it means an unrelated page elsewhere in the workspace that
happens to share a name (someone's personal "Companies" list, say) can
never be mistaken for this system's structure. The only page ever searched
for workspace-wide is "MAVI team notes" itself.

If a workspace-wide search for "MAVI team notes" turns up **more than one**
page with that exact title, don't guess which one is the real root — stop
and flag it for the person to resolve manually. A wrong guess here would
misfile everything created or found this run.

## Two different kinds of check here

This skill covers two genuinely different situations, and it matters which
one applies:

- **A universal precondition** (the archive database, below) — needed by
  literally every meeting regardless of type, so every caller that's about
  to write to it should check for it every time, not just on some specific
  kind of meeting or only from one particular scheduled task.
- **Bundled, type-scoped structure** (company hub; internal-team-meeting
  infrastructure) — created together the first time a specific *kind* of
  meeting shows up, all at once, even for pieces that aren't needed by that
  first meeting specifically (e.g. Passed Companies gets created on the
  first internal team meeting even if that meeting never mentions a pass).

Don't collapse these into one pattern — the archive database's check belongs
in every write path that touches it, while the bundled structure only needs
checking at the one moment its "first of this type" meeting appears.

## Shared precondition: the archive database

Before archiving any meeting to the Raw Meeting Notes Log database
(Step 2.5 of `daily-meeting-notes-push-to-notion`, or any other caller doing
the same kind of archiving), check whether a database titled exactly
"Raw Meeting Notes Log" exists as a child of the resolved root — every
single time, for every meeting, regardless of type. This is not gated
behind "the first meeting of a certain kind"; it's gated behind "does this
database exist yet," full stop, and in practice will only ever actually
create something once (the very first meeting ever processed in a given
workspace).

1. With the root already resolved (see "The root," above), search under it
   for a database titled exactly "Raw Meeting Notes Log" and confirm it's
   really missing before creating anything.
2. If missing, create it per `assets/raw-meeting-notes-log-schema.md`, using
   `notion-create-database` with the exact SQL DDL given there, parented
   under the resolved root — the property names and select-option names in
   that file are load-bearing, every future archive write matches against
   them by exact name.
3. Hand back the data source ID to the caller for the rest of *this run* —
   the caller should hold onto that ID and use it directly for every
   subsequent archive write this run, rather than re-searching or falling
   back to any other value.

## Trigger: A new company needs a hub

Run this when a company-matching step (in `daily-meeting-notes-push-to-notion`
or any other caller) can't find an existing hub for a company at ≥90% fuzzy
match, and has confirmed this is genuinely a new company, not an ambiguous
match to skip.

1. **Ensure `Companies` exists.** With the root already resolved, search
   under it for a page titled exactly "Companies". If found, use it. If
   not, create it per `assets/companies-parent-template.md` (parented under
   the resolved root). Don't assume it's there just because it usually is;
   a brand-new root won't have it at all yet.
2. **Create the company hub page** under `Companies`, per the "Parent page"
   section of `assets/company-hub-template.md` — title = the company name as
   matched/extracted, content = the single generic description line.
3. **Create the three sub-pages** (`Meeting Notes`, `Expert Calls`,
   `Other Notes`) under the hub page from step 2, in one batched
   create-pages call now that you have the hub's page ID — content for each
   exactly as given in `assets/company-hub-template.md`.
4. **Hand back the hub's page ID/URL to the caller.** The caller resumes its
   normal filing logic (3A/3B/3D in `daily-meeting-notes-push-to-notion`)
   against the sub-page that matches the meeting type, using this ID
   directly rather than searching again.

Do this once per new company. If two meetings in the same run reference the
same brand-new company, only the first should reach this skill — the second
should find the hub via the caller's own fuzzy-match step once it exists.

### Workspace-specific aliases

Some workspaces may have a standing rule that one company name is always
treated as an alias for an existing hub (e.g. a subsidiary or a former legal
name that shows up in meeting titles but should route to the parent
company's hub, not spawn a second one). Any such rule is specific to one
team's own tracked companies and belongs in the caller's company-matching
step for that workspace, not hardcoded into this skill — this skill has no
opinion on any particular company name and should stay that way so it works
identically for every installation.

## Trigger: The first internal team meeting

Run this when `team-meeting-synthesis` has a meeting to file and, under the
resolved root, no page titled exactly "Internal Team Meetings" is found.

**This creates three artifacts together, in the same pass** — not just the
page. Internal team meetings are where pass/deprioritize/lose decisions get
discussed and logged, so the database that captures those decisions and the
page that summarizes them should exist from the same moment the meeting
infrastructure itself does, rather than waiting for the first meeting that
happens to mention an actual pass:

1. With the root already resolved, search under it for each of the three by
   exact title and confirm which, if any, are genuinely missing — it's
   possible for one to already exist while the others don't, if someone
   created it by hand; only create the ones actually missing.
2. Create `Internal Team Meetings` per
   `assets/internal-team-meetings-template.md` (parented under the resolved
   root) if missing.
3. Create the `Passed Companies` database per
   `assets/passed-companies-schema.md` if missing, using
   `notion-create-database` with the exact SQL DDL given there (parented
   under the resolved root), including the column comments — those
   comments carry the disambiguation rules (e.g. Passed vs. Lost/not
   selected, Valuation vs. Deal terms/structure) that `team-meeting-synthesis`
   and the pass-tracking sub-step rely on to tag rows correctly. It's
   expected to sit empty until a meeting actually discusses a pass — that's
   the correct state, not a sign something's wrong.
4. Create the `Pass Patterns` page per `assets/pass-patterns-template.md`
   (parented under the resolved root) if missing — an empty placeholder
   shell only. This skill never writes the actual factor-frequency/trend
   analysis into it; only `pass-patterns-synthesis` does that, and only on
   explicit request. Creating the shell here just gives that skill
   somewhere to write later — it doesn't trigger it.
5. Hand back all three IDs to the caller for the rest of *this run*. It
   proceeds with its normal filing logic for the meeting note itself —
   inserting the new dated section at the top of Internal Team Meetings,
   after the intro text, using the ID directly — and, separately, the
   pass-tracking sub-step writes to Passed Companies (by that same
   resolved ID) if and when this or a future meeting actually surfaces a
   pass.

This should be a true one-time bootstrap per workspace: once all three
exist under the resolved root, every future run finds them directly by
search and this trigger never fires again.

## Idempotency

Before creating anything, always search for the target first, by its exact
title, scoped under the resolved root — never create on a hunch that
something is missing, and never rely on a hardcoded ID that might be stale
or might belong to a different workspace entirely. A page or database that
already exists but wasn't found due to an incomplete search is a much worse
failure mode (duplicate hubs, orphaned pages, split data across two
databases) than doing one extra lookup. If something with the expected
title already exists but this skill was still invoked, treat that as the
"already exists" case and hand its ID back rather than creating a
duplicate.

The one search that's ever workspace-wide rather than root-scoped is the
root itself ("MAVI team notes") — see "The root," above, including what to
do if that search finds more than one match.

Within a single run, once you've resolved or created an ID for something,
use that exact ID for every subsequent step in the same run — don't
re-search redundantly, and never fall back to a hardcoded value written
into a skill or scheduled task's instructions. If such a value is ever
found in this skill, the daily task, or any synthesis skill, treat it as a
bug to flag, not a shortcut to take.

## Assets

- `assets/company-hub-template.md` — full structure for a company hub: the
  parent page and its three sub-pages, with exact titles and intro content
  for each, migrated from the retired "New Company Template" Notion page.
- `assets/companies-parent-template.md` — structure for the `Companies`
  parent page itself (rarely needed — see the new-company-hub trigger,
  step 1).
- `assets/internal-team-meetings-template.md` — structure for the
  `Internal Team Meetings` page, plus the note that it's bundled with
  Passed Companies and Pass Patterns.
- `assets/passed-companies-schema.md` — SQL DDL schema for the Passed
  Companies database.
- `assets/pass-patterns-template.md` — placeholder shell for the Pass
  Patterns page.
- `assets/raw-meeting-notes-log-schema.md` — SQL DDL schema for the Raw
  Meeting Notes Log database (the shared precondition, above).

Read the relevant asset in full before creating anything — don't paraphrase
the intro text from memory, since the exact wording is what every future
note-filing step matches against when checking "is this the intro line or a
filed entry."
