---
name: write-skills
description: Use when creating, revising, merging, or cleaning up an agent skill or its trigger description.
---

# Write skills

A skill gives a capable agent what it cannot work out alone: your taste, a decision already made, a trap that is not visible, or a procedure that must go one way. Everything else in it is noise the agent will still try to obey.

## Decide whether it should exist

Write a skill when the same need keeps coming back and agents get it wrong, or do it differently each time, without one. Otherwise:

- A rule a tool can check belongs in [enforce-rules](../enforce-rules/SKILL.md).
- A fact about one project belongs in that project.
- A single mistake is not a pattern. Fix it and move on.
- If an existing skill nearly covers it, change that one. Two skills that could both answer a request make the choice random.

## Write the description

It is the only part the agent sees before choosing the skill, and it loads in every session. Name the situation in the words a user would say, in one sentence. Name kinds of request, not a list of phrases.

For Hstack, use only `name` and `description` in the header, and pick one mode:

- **Auto.** Start with "Use when" and the task.
- **On request.** Start with "Trigger this only if the user says '...' or explicitly asks for ...". Use it for anything long, expensive, or opinionated.

## Write the body

- **Lead with the goal and what good looks like.** The agent can plan its own route there. Number the steps only when the order matters, and say why it does.
- **Say where to stop.** Agents follow instructions literally. "Preserve every behavior" turned a 12 line script into 180 lines. Give each strong rule its limit.
- **Give the reason with the rule**, so the agent can handle the case you did not think of.
- **Describe what to do** more than what to avoid. Keep a "do not" for a mistake agents really make.
- **Skip targets you made up.** "Delete at least 15%" gets 15%, needed or not.
- **Keep examples short and typical.** The agent copies their length and shape.
- **Run every command and check every claim** before it goes in. Write down the traps you hit, above all the ones that fail in silence.

Aim for a body that reads in one sitting. Move detail that only some runs need into `references/`, and say when to read it. Put exact, repeatable work in `scripts/`, with a test. Do not repeat a rule in two places.

## Revise

Read it as someone with no memory of this conversation. For each line, ask what an agent would do differently without it, and delete the line if the answer is nothing. Look for history, names of other skills that are no longer installed, dead links, settings nothing reads, and rules that contradict each other. Fix a wrong rule where it stands instead of adding an exception below it.

## Finish

Try it on a real request with a fresh agent before you call it done. Do a short run yourself, or use [eval-skills](../eval-skills/SKILL.md) when the result matters.

In Hstack, also update the README row and `skill-sources.json`, then copy the folder to the installed skills.
