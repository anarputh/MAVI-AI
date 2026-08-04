# Companies parent page template

Used only when a search under the resolved "MAVI team notes" root (see
"The root" in the main SKILL.md) finds no page titled exactly "Companies".
In an already-bootstrapped workspace this branch is rare — but this skill
is meant to be installed independently by anyone on the team, each in their
own separate Notion workspace, so it has to work correctly the very first
time someone runs it against a brand-new "MAVI team notes" root, not just
in one that's already been set up once.

- **Title:** `Companies`
- **Parent:** the resolved "MAVI team notes" root page — not a hardcoded ID,
  the ID resolved earlier in this run per "The root" in the main SKILL.md.
  Every workspace this skill runs in has its own separate "MAVI team notes"
  page; "Companies" always nests directly under whichever one belongs to
  the current workspace.
- **Content (page body):**

  ```
  Parent page for all portfolio and pipeline company hubs. Each company gets its own sub-page below, containing Meeting Notes, Expert Calls, and Other Notes.
  ```

  Note: the live Companies page's current intro text says "...containing
  Meeting Notes, Expert Calls, Diligence, Financials, and related content" —
  that's stale copy left over from an earlier plan; no company hub has ever
  actually had Diligence or Financials sub-pages, only the three in
  `company-hub-template.md`. This template intentionally uses the accurate
  three-sub-page description instead of repeating that stale line. Worth
  fixing on the live page too, but that's a manual edit, not something this
  skill does on its own.

Once this page exists, individual company hubs are created under it per
`company-hub-template.md`.
