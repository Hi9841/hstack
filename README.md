# hstack

My skills and workflows for Claude Code and Codex. [Install them](#install) or open a skill below to read its instructions.

## Skills

Use `/name` in Claude Code or `$name` in Codex to run a skill by name. For example, use `/code-reviewer` or `$code-reviewer` with a diff.

### Plan a project

| Skill | Say | What it does |
| --- | --- | --- |
| [`ambition`](skills/ambition/SKILL.md) | `/ambition` | Rewrites a task with a more ambitious goal and a measurable result. |
| [`explore-unknowns`](skills/explore-unknowns/SKILL.md) | "What are we missing?" | Separates facts, assumptions, and open questions. |
| [`grill-with-docs-ui`](skills/grill-with-docs-ui/SKILL.md) | "Quiz me on this plan in the browser." | Builds a questionnaire and records your decisions. |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | "Define what an account means here." | Records project terms and design decisions. |
| [`choose-stacks`](skills/choose-stacks/SKILL.md) | "Pick a stack for this app." | Compares frameworks against the project requirements. |
| [`write-spec`](skills/write-spec/SKILL.md) | "Write a spec for offline sync." | Splits a feature into small changes with acceptance tests. |
| [`planning-with-files`](skills/planning-with-files/SKILL.md) | "Save the plan for next time." | Keeps the goal, evidence, and next step in Markdown. |
| [`stack-diagram`](skills/stack-diagram/SKILL.md) | "Draw our architecture." | Shows how services connect in HTML, PNG, or React. |

### Build and review code

| Skill | Say | What it does |
| --- | --- | --- |
| [`axi`](skills/axi/SKILL.md) | "Design a CLI for agents." | Defines commands, output formats, and errors for agent use. |
| [`code-migration`](skills/code-migration/SKILL.md) | "Port this service to Go." | Compares behavior before and after a port. |
| [`cpp-guide`](skills/cpp-guide/SKILL.md) | "Use cpp-guide on this library." | Applies the Performance by Design C++ guide. |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | `/typescript-best-practices` | Checks TypeScript types, functions, and error handling. |
| [`code-reviewer`](skills/code-reviewer/SKILL.md) | `/code-reviewer` | Reports defects, their impact, and the smallest fix without edits. |
| [`blast-radius`](skills/blast-radius/SKILL.md) | `/blast-radius` | Checks which callers a change can break. |
| [`thermo-nuclear-code-quality-review`](skills/thermo-nuclear-code-quality-review/SKILL.md) | `/thermo-nuclear-code-quality-review` | Flags tangled conditions, large files, and weak abstractions. |
| [`comment-sicko`](skills/comment-sicko/SKILL.md) | `/comment-sicko` | Removes redundant comments and flags unclear code. |
| [`prune-complexity`](skills/prune-complexity/SKILL.md) | `/prune-complexity` | Simplifies code and preserves its behavior. |
| [`prune-dead`](skills/prune-dead/SKILL.md) | `/prune-dead` | Traces entry points and removes unreachable code. |
| [`security-audit`](skills/security-audit/SKILL.md) | "Review our security controls." | Reviews the safeguards in a codebase or service. |
| [`abuse-fraud-review`](skills/abuse-fraud-review/SKILL.md) | "Review the trial limits for abuse." | Checks business rules for fraud risks and excess costs. |
| [`pr`](skills/pr/SKILL.md) | "Write the PR description." | Summarizes the change, test evidence, and merge risks. |

### Design interfaces and motion

| Skill | Say | What it does |
| --- | --- | --- |
| [`prototype`](skills/prototype/SKILL.md) | "Show me three versions of this menu." | Builds variants you can compare in a live preview. |
| [`build-design-systems`](skills/build-design-systems/SKILL.md) | "Set up our design system." | Connects design tokens, a component gallery, and visual tests. |
| [`emil-design-eng`](skills/emil-design-eng/SKILL.md) | "Polish this button." | Refines press states, hover effects, and transitions. |
| [`fluid-functionalism`](skills/fluid-functionalism/SKILL.md) | "Use Fluid Functionalism for this form." | Builds React interfaces with the Fluid component registry. |
| [`gridlines`](skills/gridlines/SKILL.md) | "Align the sidebar icons." | Uses guides to find and fix uneven margins. |
| [`break-ui`](skills/break-ui/SKILL.md) | "Try long names and empty lists." | Previews the interface with extreme data. |
| [`mobile-native`](skills/mobile-native/SKILL.md) | "Make this site feel native on phones." | Fixes tap feedback, viewport size, and mobile form behavior. |
| [`native-feel-cross-platform-desktop`](skills/native-feel-cross-platform-desktop/SKILL.md) | "Make this app feel native on Mac and Windows." | Checks window behavior, shortcuts, and platform conventions. |
| [`gestures`](skills/gestures/SKILL.md) | "Add swipe to dismiss." | Makes gestures track the finger and respond to interruptions. |
| [`choreograph`](skills/choreograph/SKILL.md) | "Coordinate the menu entrance." | Sets the order and overlap of related animations. |
| [`audit-animations`](skills/audit-animations/SKILL.md) | "Check the dialog transitions." | Checks duration, easing, scale, and motion feedback. |
| [`rossark-motion-skill`](skills/rossark-motion-skill/SKILL.md) | "Animate this illustration." | Adds motion to artwork and exports the result. |

### Measure and optimize

| Skill | Say | What it does |
| --- | --- | --- |
| [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | `/benchmark-checklist` | Checks whether a benchmark measures the intended work. |
| [`optimize-anything`](skills/optimize-anything/SKILL.md) | "Reduce the cost per request." | Defines a baseline and measures each change against it. |
| [`oploop`](skills/oploop/SKILL.md) | "Run OpLoop on the parser." | Tests one idea at a time and records which changes help. |
| [`opci`](skills/opci/SKILL.md) | "Speed up the PR checks." | Reduces CI time and cost while preserving coverage. |
| [`low-level-systems-engineering`](skills/low-level-systems-engineering/SKILL.md) | "Reduce memory use in this Rust service." | Uses profiles to guide changes to native code. |

### Work with agents

| Skill | Say | What it does |
| --- | --- | --- |
| [`prepare-repositories`](skills/prepare-repositories/SKILL.md) | "Prepare this repo for agents." | Checks project instructions, tools, and automated checks. |
| [`audit-agents`](skills/audit-agents/SKILL.md) | `/audit-agents` | Removes temporary details from AGENTS.md. |
| [`write-skills`](skills/write-skills/SKILL.md) | "Turn this workflow into a skill." | Defines when a skill runs and what it does. |
| [`eval-skills`](skills/eval-skills/SKILL.md) | "Test this skill on these cases." | Compares fresh agent results with expected results. |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | `/create-verification-skill` | Creates a skill that exercises an app like a user. |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | `/maintain-verification-skill` | Checks the verification steps against the current app. |

### Apply engineering principles

| Skill | Say | What it does |
| --- | --- | --- |
| [`principle-foundational-thinking`](skills/principle-foundational-thinking/SKILL.md) | `/principle-foundational-thinking` | Chooses data structures before implementation. |
| [`principle-boundary-discipline`](skills/principle-boundary-discipline/SKILL.md) | `/principle-boundary-discipline` | Places validation where external data enters the system. |
| [`principle-type-system-discipline`](skills/principle-type-system-discipline/SKILL.md) | `/principle-type-system-discipline` | Uses types to prevent invalid states. |
| [`principle-fix-root-causes`](skills/principle-fix-root-causes/SKILL.md) | `/principle-fix-root-causes` | Traces a symptom to the first incorrect step. |
| [`principle-laziness-protocol`](skills/principle-laziness-protocol/SKILL.md) | `/principle-laziness-protocol` | Finds the smallest change that solves the problem. |
| [`principle-subtract-before-you-add`](skills/principle-subtract-before-you-add/SKILL.md) | `/principle-subtract-before-you-add` | Removes obsolete code before a new change. |
| [`principle-prove-it-works`](skills/principle-prove-it-works/SKILL.md) | `/principle-prove-it-works` | Verifies the result in the actual app or output. |

### Write, teach, and illustrate

| Skill | Say | What it does |
| --- | --- | --- |
| [`12-yos-agent`](skills/12-yos-agent/SKILL.md) | "Let me teach you how DNS works." | Asks questions like a curious student and reports gaps. |
| [`unslop`](skills/unslop/SKILL.md) | "Use unslop on this draft." | Cuts filler and replaces vague claims with specifics. |
| [`simplified-technical-english`](skills/simplified-technical-english/SKILL.md) | "Rewrite this manual in Simplified Technical English." | Applies controlled vocabulary and sentence rules. |
| [`ian-xhs-carousel`](skills/ian-xhs-carousel/SKILL.md) | "Make an XHS carousel." | Turns notes into a set of Xiaohongshu slides. |
| [`ian-xiaohei-scenes`](skills/ian-xiaohei-scenes/SKILL.md) | "小黑配图" | Creates illustrations for Chinese articles. |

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

- `oploop` uses `optimize-anything` and `benchmark-checklist`.
- `emil-design-eng` uses `choreograph` for group animations.
- `eval-skills` pairs with `write-skills`.
- `explore-unknowns` pairs with `write-spec`.

## Requirements

Check the skill for extra tools before you run it. For example, `grill-with-docs-ui` needs Python 3.10 or later and a browser. The PNG export in `stack-diagram` needs Playwright and Chromium.

## Customize

Edit `skills/<name>/SKILL.md` in this repo. Copy the folder again to update your installed version.

Keep personal rules in your own instructions. See the optional [AGENTS.md](examples/AGENTS.md) and [Claude Code import](examples/.claude/CLAUDE.md) for examples.

[Source records](skill-sources.json) list upstream commits and local edits. Keep each skill's license and notices with its files.
