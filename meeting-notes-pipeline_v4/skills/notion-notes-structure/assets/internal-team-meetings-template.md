# Internal Team Meetings page template

Used the first time `team-meeting-synthesis` has a meeting to file and a
search under the resolved "MAVI team notes" root finds no page titled
exactly "Internal Team Meetings".

**This is one of three artifacts created together, in the same pass**, all
scoped to "internal team meeting infrastructure" — this page, the Passed
Companies database (`assets/passed-companies-schema.md`), and the Pass
Patterns page (`assets/pass-patterns-template.md`). Create all three the
first time an internal team meeting is recorded, regardless of whether
*this particular* meeting happens to mention a pass — don't wait for an
actual pass decision to justify creating the database. The same logic as
a company hub: you create all three of a hub's sub-pages up front even
though the first note only fills one of them.

- **Title:** `Internal Team Meetings`
- **Parent:** the resolved "MAVI team notes" root page — see
  `assets/companies-parent-template.md` for how the root is resolved.
- **Content (page body):**

  ```
  Notes from internal team meetings — pipeline reviews, sourcing updates, build/ops syncs. Not company-diligence content; that lives under each company's own hub instead.
  Each entry below is one meeting, inserted at the top (reverse-chronological — newest first).
  ```

Once this page exists, `team-meeting-synthesis` files each new meeting as a
dated section directly under this intro text, newest first.
