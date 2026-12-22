---
name: pr
description: Use when writing or updating a pull request title or description, including when opening a pull request as part of the task.
---

# Pull request

Write for a reviewer who has not seen this work and has two minutes. They should learn what changes, why, how you know it works, and what could go wrong, in that order.

## Before you write

- **Follow the repo first.** Read its pull request template, contributing guide, and a few recently merged pull requests. Its template, title style, and required steps replace the format below. If merging needs something only the user can do, such as signing an agreement, tell the user.
- **Read the whole diff against the base branch**, not just your last commit.
- **Check the scope.** If parts could be reviewed, merged, or reverted alone, recommend a split before you open it. A bug fix, a refactor, and a speedup are usually three pull requests, above all in someone else's repo.

## Title

Say what changes for the person using it, plus the headline number if there is one: "Queue CPU calls to cut p99 under load". Name the change, not the activity.

## Description

```markdown
## Summary

<One to three plain sentences: the problem, and what happens now instead.>

<A small visual, only if it is quicker to read than prose.>

## Evidence

<Before and after.>

## Merge danger

<Can it be undone, what else it touches, and what is untested.>
```

**Summary.** Start with the sentences, always. Someone who does not know the code should follow them. After that, a visual can carry the shape of the change: a short diff of the behavior, a call tree, a component tree, or a Mermaid flow. Use one, keep it under about 15 lines, and show only what the reviewer needs. Skip lists of files and commits, since GitHub shows both.

```diff
 transcribe on the CPU
-  each parallel step waits for the team lock
+  wait for a turn, first come first served
+  run, and let waiting calls in at safe points
   return the same response
```

**Evidence.** Pick what proves this change:

- Something visible: screenshots or a recording, before and after.
- A bug: how it failed, and the test that failed before and passes now.
- Speed: a small table with the workload, machine, run count, and both numbers. Include anything that got slower.

Give the two or three results that matter and link the rest. "All tests pass" is the CI badge's job.

**Merge danger.** Say whether a revert undoes it. Data migrations, deleted data, published formats, and public API changes are not undone by a revert, so say what happens to them. Then name who or what could break, and what you did not test. If it is low risk, one sentence is enough.

## Length

Match the size of the decision, not the size of the diff. A small fix needs a few lines and no headings. If the description is getting long, the pull request may be too big.

When the branch changes, update the description to match what it does now. Do not append a history.

The visuals in the summary come from [show-me](CREDITS.md).
