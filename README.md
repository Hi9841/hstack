# hstack

My skills and workflows for Claude Code and Codex. [Install them](#install) or open a skill below to read its instructions.

## Skills

- **Default** rules apply every time the listed situation comes up. Add the [Hstack rules](examples/AGENTS.md#hstack) to your global instructions.
- **Auto** skills apply when the task fits. The phrases below are examples.
- **On request** workflows start when you ask for them. Say the phrase, describe the same task, or use a command like `/port-this` in Claude Code or `$port-this` in Codex.

OpLoop's [benchmark checklist](skills/oploop/references/benchmark-checklist.md) applies to performance claims. The full optimization loop runs on request.

### Plan a project

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`ambition`](skills/ambition/SKILL.md) | On request | "raise the ambition" | Rewrites a task with a more ambitious goal and a measurable result. |
| [`explore-unknowns`](skills/explore-unknowns/SKILL.md) | On request | "explore the unknowns" | Separates facts, assumptions, and open questions. |
| [`grilling`](skills/grilling/SKILL.md) | On request | "grill me" | Challenges a plan in chat and asks follow-up questions. |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | On request | "grill with docs" | Interviews you in chat and records agreed terms and decisions in the glossary and ADRs. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | Auto | "model the domain" | Records project terms and design decisions. |
| [`choose-stacks`](skills/choose-stacks/SKILL.md) | Auto | "choose a stack" | Compares options against project constraints and the cost of a switch. |
| [`stack-diagram`](skills/stack-diagram/SKILL.md) | Auto | "draw the architecture" | Shows how services connect in HTML, PNG, or React. |

### Build and review code

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`axi`](skills/axi/SKILL.md) | Auto | "design a CLI for agents" | Defines commands, output formats, and errors for agent use. |
| [`port-this`](skills/port-this/SKILL.md) | On request | "port this" | Migrates an app, service, or library and verifies behavior against the original. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Auto | "what could this break" | Checks which callers a change can break. |
| [`thermo-nuclear-code-quality-review`](skills/thermo-nuclear-code-quality-review/SKILL.md) | On request | "thermonuclear review" | Flags tangled conditions, large files, and weak abstractions. |
| [`prune-complexity`](skills/prune-complexity/SKILL.md) | On request | "prune complexity" | Simplifies code and preserves its behavior. |
| [`prune-dead`](skills/prune-dead/SKILL.md) | On request | "prune dead code" | Traces entry points and removes unreachable code. |
| [`security-audit`](skills/security-audit/SKILL.md) | On request | "security audit" | Reviews the safeguards in a codebase or service. |
| [`abuse-fraud-review`](skills/abuse-fraud-review/SKILL.md) | On request | "fraud review" | Checks business rules for fraud risks and excess costs. |
| [`pr`](skills/pr/SKILL.md) | Auto | "write the PR description" | Summarizes the change, test evidence, and merge risks. |

### Design interfaces and motion

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`prototype`](skills/prototype/SKILL.md) | On request | "prototype this" | Builds variants you can compare in a live preview. |
| [`build-design-systems`](skills/build-design-systems/SKILL.md) | Auto | "build a design system" | Builds reusable components and tests them in a gallery and the product. |
| [`emil-design-eng`](skills/emil-design-eng/SKILL.md) | Auto | "polish this interaction" | Refines press states, hover effects, and transitions. |
| [`gridlines`](skills/gridlines/SKILL.md) | Auto | "align this layout" | Uses guides to find and fix uneven margins. |
| [`break-ui`](skills/break-ui/SKILL.md) | On request | "break the UI" | Previews the interface with extreme data. |
| [`mobile-native`](skills/mobile-native/SKILL.md) | Auto | "make this site feel native" | Fixes tap feedback, viewport size, and mobile form behavior. |
| [`native-feel-cross-platform-desktop`](skills/native-feel-cross-platform-desktop/SKILL.md) | Auto | "native desktop feel" | Plans native windows, shortcuts, and a shared WebView for desktop apps. |
| [`gestures`](skills/gestures/SKILL.md) | Auto | "add a gesture" | Makes gestures track the finger and respond to interruptions. |
| [`choreograph`](skills/choreograph/SKILL.md) | Auto | "choreograph this" | Sets the order and overlap of related animations. |
| [`audit-animations`](skills/audit-animations/SKILL.md) | On request | "audit animations" | Checks duration, easing, scale, and motion feedback. |
| [`rossark-motion-skill`](skills/rossark-motion-skill/SKILL.md) | Auto | "animate this illustration" | Adds motion to artwork and exports the result. |

### Measure and optimize

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`oploop`](skills/oploop/SKILL.md) | On request | "OpLoop" | Benchmarks changes, keeps verified gains, and checks performance budgets. |
| [`opci`](skills/opci/SKILL.md) | On request | "optimize CI" | Reduces CI time and cost while preserving coverage. |

### Work with agents

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`prepare-repositories`](skills/prepare-repositories/SKILL.md) | On request | "prepare this repo for agents" | Checks project instructions, tools, and automated checks. |
| [`audit-agents`](skills/audit-agents/SKILL.md) | On request | "audit agents" | Removes temporary details from AGENTS.md. |
| [`write-skills`](skills/write-skills/SKILL.md) | Auto | "write a skill" | Defines when a skill runs and what it does. |
| [`eval-skills`](skills/eval-skills/SKILL.md) | On request | "evaluate this skill" | Compares fresh agent results with expected results. |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | On request | "create verification skill" | Creates a skill that exercises an app like a user. |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | On request | "update verification skill" | Checks the verification steps against the current app. |

### Apply engineering principles

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md) | Default | Debugging | Traces a symptom to the first incorrect step. |
| [`principle-laziness-protocol`](skills/principle-laziness-protocol/SKILL.md) | Default | Code changes | Finds the smallest change that solves the problem. |
| [`principle-subtract-before-you-add`](skills/principle-subtract-before-you-add/SKILL.md) | Auto | "subtract before you add" | Removes obsolete code before a new change. |
| [`principle-prove-it-works`](skills/principle-prove-it-works/SKILL.md) | Default | Before completion | Verifies the result in the actual app or output. |

### Write and teach

| Skill | Mode | Example or scope | What it does |
| --- | --- | --- | --- |
| [`12-yos-agent`](skills/12-yos-agent/SKILL.md) | On request | "let me teach you" | Asks questions like a curious student and reports gaps. |
| [`unslop`](skills/unslop/SKILL.md) | Default | All prose | Cuts filler and replaces vague claims with specifics. |
| [`simplified-technical-english`](skills/simplified-technical-english/SKILL.md) | Auto | "use Simplified Technical English" | Applies controlled vocabulary and sentence rules. |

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
- `choose-stacks` refers to `port-this` for migrations.
- `emil-design-eng` uses `choreograph` for group animations.
- `eval-skills` pairs with `write-skills`.

## Requirements

OpLoop uses uv for its benchmark tools. Port-This uses uv and Bun for the bundled examples. The PNG export in `stack-diagram` needs Playwright and Chromium.

## Customize

Edit `skills/<name>/SKILL.md` in this repo. Copy the folder again to update your installed version.

Keep personal rules in your own instructions. See the optional [AGENTS.md](examples/AGENTS.md) and [Claude Code import](examples/.claude/CLAUDE.md) for examples.

[Source records](skill-sources.json) list upstream commits and local edits. Keep each skill's license and notices with its files.
