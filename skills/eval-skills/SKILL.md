---
name: eval-skills
description: Trigger this only if the user says 'evaluate this skill' or explicitly asks to test whether a skill works or helps.
---

# Eval skills

Find out whether a skill triggers when it should, and whether the result is better than without it. Give it to fresh agents that know nothing about this conversation, then judge what they produced.

Each run is a full agent session that costs tokens. Three cases, run with and without the skill, is a good start. Say how many runs you plan if it is more than about ten.

## Pick the cases

Use requests the user really made, if you can find them. Otherwise write them the way the user talks. Do not wait for the user to supply cases, but show them the ones you chose.

1. **A normal request** that never names the skill.
2. **A request with a trap**, where following the skill well and following it blindly give different results.
3. **A near miss** that sounds related and should not trigger it.

Before you run anything, write one or two sentences for each case on what a good result looks like and what would be wrong. Judge the outcome, not whether the agent followed each step.

## Run

Give each run its own small scratch project outside any real repo. Fresh sessions load the installed copy of a skill, so install your edits first.

```sh
# with the skill
claude -p "REQUEST" --allowedTools "Bash,Read,Edit,Write,Glob,Grep,Skill" --output-format stream-json --verbose > with.jsonl

# without it, in an identical copy of the project
claude -p "REQUEST" --settings '{"skillOverrides":{"SKILL-NAME":"off"}}' --allowedTools "Bash,Read,Edit,Write,Glob,Grep,Skill" --output-format stream-json --verbose > without.jsonl
```

Never tell the run what you expect, that it is a test, or which skill to use. Run cases in parallel. In the output, `"name":"Skill"` shows which skills it opened, and the last line holds its final message. If the skill must also work in Codex, repeat the main case with `codex exec`.

## Judge

Look at the files and run the result yourself. The agent's own summary is a claim. Compare the two versions against what you wrote down:

- Did it trigger on the first two cases and stay out of the third?
- Is the result better with the skill, or only longer, slower, or more ceremonial? If you cannot see a difference, the skill may not be needed. Say so.
- Did it follow a rule past the point of sense?

For a matter of taste, show the user both results without saying which is which, or ask a fresh agent to compare them the same way. Repeat a case when the verdict is close, because one good run can be luck.

## Fix

Find the line in the skill that caused the problem, or the one that is missing, and change only that, following [write-skills](../write-skills/SKILL.md). Then run every case again, since a fix can break one that passed. If your expectation was wrong and the agent made a sound choice, change the expectation instead.

Stop when the cases hold up, or when two fixes in a row do not help. At that point the skill may be the wrong tool.

## Report

For each case, give the request, whether the skill triggered, and what differed with and without it, with a short quote or number. Then list what you changed and what still fails. Delete the scratch projects.
