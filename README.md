# hstack

My skills and workflows for Claude Code and Codex. [Install them](#install) or open a skill below to read its instructions.

## Skills

**Auto** skills apply when the task fits. For **On request** skills, describe the task or use the skill name, like `/project-goals` in Claude Code or `$project-goals` in Codex.

### Plan a project

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`ambition`](skills/ambition/SKILL.md) | On request | "raise the ambition" | Rewrites a task with a more ambitious goal and a measurable result. |
| [`grilling`](skills/grilling/SKILL.md) | On request | "grill me" | Challenges a plan in chat and asks follow-up questions. |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | On request | "grill with docs" | Interviews you in chat and records agreed terms and decisions in the glossary and ADRs. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Auto | "model the domain" | Records project terms and design decisions. |
| [`stack-diagram`](skills/stack-diagram/SKILL.md) | Auto | "draw the architecture" | Shows how services connect in HTML, PNG, or React. |

### Decide what to build

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`design-principles`](skills/design-principles/SKILL.md) | On request | "derive principles from my commits" | Finds recurring choices and cites the commits behind them. |
| [`project-goals`](skills/project-goals/SKILL.md) | On request | "measure project success" | Defines one outcome for the project and one metric per part, then measures them. |
| [`empirical-research`](skills/empirical-research/SKILL.md) | On request | "test whether this feature is worth building" | Tests an idea against principles and goals, or checks whether they predict past decisions. |

### Build and review code

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`axi`](skills/axi/SKILL.md) | Auto | "design a CLI for agents" | Defines commands, output formats, and errors for agent use. |
| [`port-this`](skills/port-this/SKILL.md) | On request | "port this" | Migrates an app, service, or library and verifies behavior against the original. |
| [`enforce-rules`](skills/enforce-rules/SKILL.md) | Auto | "make sure this bug never happens again" | Writes a custom lint rule after a bug, so the same mistake fails a check. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Auto | "what could this break" | Checks which callers a change can break. |
| [`prune`](skills/prune/SKILL.md) | On request | "prune this" | Removes dead code, then simplifies what is left without changing behavior. |
| [`pr`](skills/pr/SKILL.md) | Auto | "write the PR description" | Explains the change, the evidence, and the merge risks for a reviewer in a hurry. |

### Design interfaces and motion

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`prototype`](skills/prototype/SKILL.md) | On request | "prototype this" | Builds variants you can compare in a live preview. |
| [`pick-ui-library`](skills/pick-ui-library/SKILL.md) | Auto | "which library should I use for this" | Picks a UI library for the task from a curated list. |
| [`emil-design-eng`](skills/emil-design-eng/SKILL.md) | Auto | "polish this interaction" | Refines press states, hover effects, and transitions. |
| [`animate`](skills/animate/SKILL.md) | Auto | "animate this" | Builds one animation, or decides that none is needed. |
| [`choreograph`](skills/choreograph/SKILL.md) | Auto | "choreograph this" | Sets the order and overlap of related animations. |
| [`find-animation-opportunities`](skills/find-animation-opportunities/SKILL.md) | Auto | "what could animate here" | Finds places that would benefit from motion. Changes no code. |
| [`remove-animations`](skills/remove-animations/SKILL.md) | Auto | "this feels over-animated" | Removes motion that slows the interface down or has no purpose. |
| [`improve-animations`](skills/improve-animations/SKILL.md) | Auto | "improve the animations" | Audits the motion in a codebase and writes plans to fix it. Changes no code. |
| [`review-animations`](skills/review-animations/SKILL.md) | Auto | "review my animations" | Reviews motion code against a strict bar. |

### Measure and optimize

OpLoop's [benchmark checklist](skills/oploop/references/benchmark-checklist.md) applies to performance claims. The full loop runs on request.

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`oploop`](skills/oploop/SKILL.md) | On request | "OpLoop" | Benchmarks changes, keeps verified gains, and checks performance budgets. |
| [`opci`](skills/opci/SKILL.md) | On request | "optimize CI" | Reduces CI time and cost while preserving coverage. |

### Work with agents

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`prepare-repositories`](skills/prepare-repositories/SKILL.md) | On request | "prepare this repo for agents" | Checks project instructions, tools, and automated checks. |
| [`write-skills`](skills/write-skills/SKILL.md) | Auto | "write a skill" | Decides whether a skill should exist, then writes or trims it. |
| [`eval-skills`](skills/eval-skills/SKILL.md) | On request | "evaluate this skill" | Runs fresh agents with and without a skill and compares the results. |

## Install

### Ask your agent

Paste this into Claude Code, Codex, Cursor, or any agent that can run commands:

```text
Set up the agent environment from https://github.com/Hi9841/hstack on this computer.

1. Clone the repo to ~/hstack, or pull it if it is already there. Read README.md, examples/AGENTS.md, and examples/.claude/CLAUDE.md.
2. Find which coding agents I use and where each one reads its global skills and instructions. If several share one folder through links, keep the links and change the real folder once.
3. Copy everything you are about to change to ~/hstack-backups/<date and time>.
4. Copy every folder in skills/ to each global skills folder. Replace a skill only if it came from hstack. If I have a different skill with the same name, ask me. Leave my other skills alone. If the repo has dropped a skill it used to have and I still have it, list it and ask before you remove it.
5. Install examples/AGENTS.md as ~/AGENTS.md. If I already have global instructions, keep mine, show me the lines you would add, and ask before you merge them.
6. Make each agent load that file. Claude Code imports it from ~/.claude/CLAUDE.md, as in examples/.claude/CLAUDE.md. For the others, use a link or their own global instructions file.
7. In Claude Code, also set "attribution": {"commit": ""} in ~/.claude/settings.json and keep my other settings.
8. Check that uv and bun are installed. If one is missing, tell me the install command and what needs it.

Then compare the installed skills with the repo file by file, and tell me what you installed, what you skipped, where the backup is, and whether I need to restart anything.
```

To update later, paste it again.

### Install by hand

Clone the repo and copy the skill folders you want. Keep each folder intact so the skill can find its scripts and references.

```sh
git clone https://github.com/Hi9841/hstack
cd hstack
```

Choose the destination for [Codex](https://developers.openai.com/codex/skills/) or [Claude Code](https://code.claude.com/docs/en/skills). The commands below copy all skills and replace files with the same names.

**PowerShell**

```powershell
$dest = "$HOME/.agents/skills"  # For Claude Code, use "$HOME/.claude/skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Path ./skills/* -Destination $dest -Recurse -Force
```

**macOS and Linux**

```sh
dest="$HOME/.agents/skills"  # For Claude Code, use "$HOME/.claude/skills"
mkdir -p "$dest"
cp -R skills/* "$dest/"
```

For one skill, replace `skills/*` with its folder, such as `skills/pr`. Some skills refer to others.

- `grill-with-docs` uses `grilling` and `domain-modeling`.
- `prepare-repositories` and `port-this` use `enforce-rules` for checks.
- `emil-design-eng`, `animate`, and `find-animation-opportunities` use `choreograph` for group animations.
- `animate` reads `pick-ui-library` when the task needs a component such as a toast or a dropdown.
- `eval-skills` pairs with `write-skills`.

## Requirements

OpLoop uses uv for its benchmark tools. Port-This uses uv and Bun for its dependency mappers. Enforce-Rules uses uv for its linter. The PNG export in `stack-diagram` needs Playwright and Chromium.

## Customize

Edit `skills/<name>/SKILL.md` in this repo. Copy the folder again to update your installed version.

Keep personal rules in your own instructions. See the optional [AGENTS.md](examples/AGENTS.md) and [Claude Code import](examples/.claude/CLAUDE.md) for examples.

[Source records](skill-sources.json) list upstream commits and local edits. Keep each skill's license and notices with its files.
