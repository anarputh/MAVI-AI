# Raw Meeting Notes Log database template

This is a universal precondition, not a type-specific bootstrap: **every**
meeting gets archived here regardless of type (expert call, company meeting,
internal team meeting, misc, even unclassified) — so any caller that's about
to archive a transcript should check for this database first, every time,
not just on some specific kind of meeting. In practice it only ever creates
anything once: the very first meeting processed under a given "MAVI team
notes" root. Every run after that finds it already there.

- **Title:** `Raw Meeting Notes Log`
- **Parent:** the resolved "MAVI team notes" root page — see
  `assets/companies-parent-template.md` for how the root is resolved.
- **Schema**, matching the live database's schema exactly (property names
  and select option names are load-bearing — callers write to these by
  exact name):

  ```sql
  CREATE TABLE ("Meeting name" TITLE,
                "Date" DATE,
                "Source platform" SELECT('Granola':blue, 'Zoom':purple),
                "Meeting type" SELECT('Expert call':green, 'Company meeting':blue, 'Internal team meeting':yellow, 'Misc':gray, 'Unclassified / flagged for review':red),
                "Company" RICH_TEXT)
  ```

- Page content, once a row is created, is two labeled markdown sections —
  this isn't part of the schema itself, it's how every caller fills a row's
  body:

  ```
  ## Transcript
  <verbatim transcript>
  ## User Notes
  <verbatim private notes — omit this section entirely if none were captured>
  ```

Once this database exists, callers dedup against it (same "Meeting name" +
"Date") before creating new rows, exactly as if it had always existed.
