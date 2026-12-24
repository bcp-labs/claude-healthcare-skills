---
name: verify
description: Verifies the skills in this repo against their test cases and reports PASS or FAIL. Use after changing any skill, its tests or its answer key, before committing, or when asked to verify, test or check a skill.
---

# Verify a skill

A skill can be verified when `tests/<skill-name>/` holds `notes/`, `expected.json` and `grade.py`. Verify the skill the user names, or every skill that has a test folder. If a skill under `skills/` has no test folder, say it is not covered.

## Steps

1. Confirm the connectors the skill needs are available. If one is missing, report BLOCKED. Never report PASS for a run that did not happen.
2. Delete old files in `tests/<skill-name>/results/`, then recreate the folder.
3. For each file in `notes/`, start a fresh subagent. Give it only the path to `skills/<skill-name>/SKILL.md`, the full text of that one note and the results path to write to. Tell it to follow the skill and to open no other file in this repo. It must not see `expected.json`. Say that saving the reply to the results path is part of the test, so a skill's rule against writing files does not apply to that one file.
4. Have each subagent write the exact reply it would show a user to `tests/<skill-name>/results/<note file name>`. Do not edit those files.
5. Run `python3 tests/<skill-name>/grade.py`.
6. Report the PASS or FAIL line for every case, the overall result and, for each failure, what the output did.

## Rules

- Never edit an output, the answer key or the grader to turn a FAIL into a PASS. If the key looks wrong, say why, cite the rule and ask the user.
- A missing output counts as a failure.
- Use invented notes only.
