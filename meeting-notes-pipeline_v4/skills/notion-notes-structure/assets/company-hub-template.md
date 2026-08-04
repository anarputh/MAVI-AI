# Company hub template

This is the structure every tracked company gets in Notion, preserved from the
original "New Company Template" page (Companies → New Company Template) so a
company hub can be created from this asset alone, without that Notion page
needing to exist.

A company hub is **one parent page** (named after the company, filed under
Companies) plus **three fixed sub-pages** underneath it. Create the parent
first, then create the three sub-pages under it in a single batch call once
you have the parent's page ID.

## Parent page

- **Title:** the company's name, exactly as extracted/matched. If your
  workspace has a standing alias rule (a subsidiary or former legal name
  that should route to an existing hub instead), that's resolved in the
  caller's company-matching step before this skill is ever invoked — see
  "Workspace-specific aliases" in the main SKILL.md.
- **Content (page body):** a single line —

  ```
  Company hub for [Company Name].
  ```

  Keep this generic at creation time — don't invent sector/product detail
  that wasn't confirmed. It's expected that this line gets manually enriched
  later, the same way any hub's description tends to get filled in with
  real detail once someone's actually worked the company — this template
  should not try to guess that detail up front.

## Sub-page 1: Meeting Notes

- **Title:** `Meeting Notes`
- **Content (page body):**

  ```
  Reverse-chronological log of company meeting notes (founder catch-ups, board updates, check-ins, negotiation calls). New entries are inserted at the top, directly after this intro text.
  ```

- Filed by: `company-meeting-synthesis` (via daily-meeting-notes-push-to-notion Step 3B). New entries go at the TOP, right after this intro line — reverse chronological.

## Sub-page 2: Expert Calls

- **Title:** `Expert Calls`
- **Content (page body):**

  ```
  Reverse-chronological log of expert call / channel check / KOL call insight cards. New cards are inserted at the top, ordered by call date (newest first) — no sequential numbering, the date header is the order cue.
  ```

- Filed by: `expert-call-synthesis` (via daily-meeting-notes-push-to-notion Step 3A). New cards go at the TOP.

## Sub-page 3: Other Notes

- **Title:** `Other Notes`
- **Content (page body):**

  ```
  Reverse-chronological log of misc company-relevant notes (banker calls, light co-investor chats, vendor/channel color, secondhand knowledge). New entries are inserted at the top of this page, newest first.
  ```

- Filed by: `misc-meeting-synthesis` (via daily-meeting-notes-push-to-notion Step 3D). New entries go at the TOP.

## What this replaces

The old flow duplicated a live Notion page ("New Company Template"), renamed
the duplicate, and stripped an instructional intro line
("Template hub used by the meeting-processing scheduled task...") from the
top before use. That page was a single point of failure — if it was ever
deleted, moved, or edited in a way that broke the duplication step, every
new-company creation would fail silently. This asset makes the structure
independent of that page's continued existence: the shape lives in the skill,
not in a Notion page that has to stay pristine.
