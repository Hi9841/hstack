# hstack

My skills and workflows for Claude Code and Codex. [Install them](#install) or open a skill below to read its instructions.

## Skills

- **Auto** skills apply when the task fits. The phrases below are examples.
- **On request** workflows start when you ask for them. Say the phrase, describe the same task, or use a command like `/port-this` in Claude Code or `$port-this` in Codex.

OpLoop's [benchmark checklist](skills/oploop/references/benchmark-checklist.md) applies to performance claims. The full optimization loop runs on request.

### Plan a project

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`ambition`](skills/ambition/SKILL.md) | On request | "raise the ambition" | Rewrites a task with a more ambitious goal and a measurable result. |
| [`grilling`](skills/grilling/SKILL.md) | On request | "grill me" | Challenges a plan in chat and asks follow-up questions. |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | On request | "grill with docs" | Interviews you in chat and records agreed terms and decisions in the glossary and ADRs. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Auto | "model the domain" | Records project terms and design decisions. |
| [`stack-diagram`](skills/stack-diagram/SKILL.md) | Auto | "draw the architecture" | Shows how services connect in HTML, PNG, or React. |

### Build and review code

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`axi`](skills/axi/SKILL.md) | Auto | "design a CLI for agents" | Defines commands, output formats, and errors for agent use. |
| [`port-this`](skills/port-this/SKILL.md) | On request | "port this" | Migrates an app, service, or library and verifies behavior against the original. |
| [`enforce-rules`](skills/enforce-rules/SKILL.md) | Auto | "make this fail" | Adds a linter to the repo and turns a convention or repeated mistake into a rule that fails. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Auto | "what could this break" | Checks which callers a change can break. |
| [`prune`](skills/prune/SKILL.md) | On request | "prune this" | Removes dead code, then simplifies what is left without changing behavior. |
| [`pr`](skills/pr/SKILL.md) | Auto | "write the PR description" | Explains the change, the evidence, and the merge risks for a reviewer in a hurry. |

### Design interfaces and motion

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`prototype`](skills/prototype/SKILL.md) | On request | "prototype this" | Builds variants you can compare in a live preview. |
| [`emil-design-eng`](skills/emil-design-eng/SKILL.md) | Auto | "polish this interaction" | Refines press states, hover effects, and transitions. |

### Measure and optimize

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
- `eval-skills` pairs with `write-skills`.

## Requirements

OpLoop uses uv for its benchmark tools. Port-This uses uv and Bun for its dependency mappers. Enforce-Rules uses uv for its linter. The PNG export in `stack-diagram` needs Playwright and Chromium.

## Customize

Edit `skills/<name>/SKILL.md` in this repo. Copy the folder again to update your installed version.

Keep personal rules in your own instructions. See the optional [AGENTS.md](examples/AGENTS.md) and [Claude Code import](examples/.claude/CLAUDE.md) for examples.

[Source records](skill-sources.json) list upstream commits and local edits. Keep each skill's license and notices with its files.
