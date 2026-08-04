# Pass Patterns page template

Created together with the Internal Team Meetings page and the Passed
Companies database — see the note at the top of
`assets/internal-team-meetings-template.md`. This is a placeholder shell
only: the real content (factor frequency, co-occurrence, status split,
trends, qualitative themes) is written exclusively by the
`pass-patterns-synthesis` skill, on demand, never automatically. Creating
the empty page here just gives that skill somewhere to write the first time
it's actually invoked — it does not trigger that skill, and this skill
should never write analysis content into this page itself.

- **Title:** `Pass Patterns`
- **Parent:** the resolved "MAVI team notes" root page — see
  `assets/companies-parent-template.md` for how the root is resolved.
- **Content (page body)** — a minimal placeholder, matching the shape
  `pass-patterns-synthesis` expects to find and fully overwrite, but honest
  about there being no data yet (don't pre-fill any of these sections with
  guessed content):

  ```
  **Rows in Passed Companies:** 0
  **Date range covered:** No passes logged yet.

  ## Factor frequency
  No data yet — no rows in Passed Companies.

  ## Factor co-occurrence
  No data yet.

  ## Status split
  No data yet.

  ## Tracked vs. new-company split
  No data yet.

  ## Trend over time
  No data yet.

  ## Reiteration patterns
  No data yet.

  ## Revisit conditions on file
  No data yet.

  ## Qualitative themes from Reasoning
  No data yet.

  ## Standing exclusions
  None on file yet.

  ---
  *This page is fully overwritten each time the pass-patterns-synthesis skill is run. It hasn't been run yet — this is just the initial empty shell, created alongside Internal Team Meetings and Passed Companies.*
  ```

`pass-patterns-synthesis` fully overwrites this content the first time it
actually runs, so the placeholder text above only matters until then.
