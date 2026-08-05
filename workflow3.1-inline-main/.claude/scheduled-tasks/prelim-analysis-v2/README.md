# prelim-analysis-v2 — the routine that drives this pipeline

This is the Claude Code **scheduled task** that runs the Workflow 3.1 pipeline. On a
machine it lives at `~/.claude/scheduled-tasks/prelim-analysis-v2/SKILL.md`; it is
mirrored into this repo so it version-controls and migrates alongside the code.

The task fires Claude Code with the prompt in [`SKILL.md`](SKILL.md), which checks this
folder for the next eligible company and runs the `workflow3-company-analysis` skill on
it end to end.

## Current registration (source machine)

| Field    | Value                                             |
|----------|---------------------------------------------------|
| taskId   | `prelim-analysis-v2`                              |
| schedule | Manual only (no cron — triggered on demand)       |
| enabled  | yes                                               |

> Note: the earlier `prelim-analysis` routine (Workflow 3, 10-minute settle window) ran
> hourly on cron `0 * * * *`. This v2 routine (Workflow 3.1, 5-minute settle window,
> auto-refresh aware) is currently registered as manual-only.

## Re-registering on another system

Copy `SKILL.md` back to `~/.claude/scheduled-tasks/prelim-analysis-v2/SKILL.md`, then
register it with the schedule you want — either through the Claude Code scheduling UI, or
to run it hourly like the original:

```
cron: 0 * * * *   # at 1 min past every hour
```

Point the prompt's folder path at wherever the Workflow 3.1 data room lives on the new
machine (it is hard-coded in `SKILL.md`).
