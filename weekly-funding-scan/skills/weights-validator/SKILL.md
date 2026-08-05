---
name: weights-validator
description: Run a quick sanity check on a ranking weights_config.json file — confirms all required keys exist, no weight is negative, and each stage's component weights sum to 100%. Use this whenever the user edits weights_config.json (the deal-ranking skill's weight config) and wants to check nothing broke, or explicitly asks to validate/check/sanity-check the weights file. This skill only validates — it does not edit weights or apply the ranking algorithm itself.
---

# Weights Validator

Runs `validate_weights.py` against a `weights_config.json` file and reports whether it's safe to use.

## When to use this

- After editing `weights_config.json` (the config bundled with the `deal-ranking` skill), before trusting it for a live ranking run.
- Whenever the user asks to "check," "validate," or "sanity-check" the weights file.

## How to run it

1. Locate the `weights_config.json` file — either bundled in the `deal-ranking` skill, uploaded by the user, or referenced elsewhere in the conversation.
2. Run the bundled script against it:

```bash
python3 validate_weights.py path/to/weights_config.json
```

3. Report the result plainly:
   - **✅ Pass** — tell the user it's safe to use as-is.
   - **❌ Fail** — list every issue the script found, in plain language (e.g. "Series B+ weights add up to 97%, not 100% — off by 3%"), and point to which value(s) likely need fixing. Don't guess the fix yourself unless asked — just point out where the problem is.

## What it checks

Three simple things, nothing more:

1. **All required sections/keys are present** — the file hasn't lost a section by accident during editing.
2. **No weight is negative.**
3. **Each Funding Stage's component weights sum to 100%** — computed from the Series B+ baseline weights plus the derived stage-conditional redistribution, matching the mechanism in the `deal-ranking` skill.

This skill does not check anything beyond these three things — it won't catch a weight that's *plausible-looking but wrong* (e.g. a typo'd 92 that still leaves things summing to 100 by coincidence), and it doesn't apply the ranking algorithm or edit the file. It's a structural safety net, not a judgment call on whether the weights make strategic sense.

## Notes

- If the file fails validation, do not attempt to "fix" it silently — report the issue and let the user (or a follow-up edit request) decide the correct value.
- This skill is intentionally narrow. For editing weights, just handle that directly in conversation. For applying the ranking algorithm, use `deal-ranking`.
