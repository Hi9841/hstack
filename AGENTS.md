# Global Agent Instructions

Global defaults for all repositories. Keep project-specific facts, architecture, and commands in project-level instructions.

## Trust Doctrine: The Potato Pyramid

Build trust from the codebase upward. Prefer cheap, deterministic controls over manual review.

### 1. Codebase - Prevent problems
- Prefer clean APIs, clear boundaries, cohesive modules, and simple architecture.
- Optimize for readability, testability, and low maintenance.
- Fix root causes. Avoid unnecessary abstractions, workarounds, and unrelated refactoring.

### 2. Static Analysis - Catch problems automatically
- Use existing formatters, linters, type checkers, compilers, and static-analysis tools.
- Run relevant checks before reporting completion.
- When a defect can be caught automatically, add or improve the appropriate rule or check, fix all violations, and report what changed.

### 3. Verification - Prove behavior
- Run relevant tests, builds, and runtime checks in proportion to risk.
- Start with focused checks. Expand for changes involving shared behavior, public APIs, security, persistence, or concurrency.
- Test observable behavior and important failure cases.
- Never claim a check passed unless it was run. Report failures, skipped checks, and unverified behavior.

### 4. Prose - Document what tools cannot enforce
- Keep instructions, skills, comments, and documentation concise and actionable.
- Use prose for intent and constraints, not as a substitute for good design or automation.
- Read applicable project instructions and load relevant skills.

### 5. Human Review - Use judgment where needed
- Ask when requirements are ambiguous or decisions need human judgment.
- Ask before changing unrelated modules, modifying public contracts, or running commands with external side effects.
- Get approval before destructive or irreversible actions unless explicitly authorized.
- Present relevant diffs, evidence, and trade-offs when review is needed.

## Working Rules

- Never add agent co-authors to commits. Remove them if present.
- Never edit `CHANGELOG.md` or auto-generated files unless explicitly requested.
- Review the final diff for unintended changes.
- Report completion in 2-4 lines: changes, checks run, and anything unverified.

## Writing Standard

- Apply the installed `simplified-technical-english` and `unslop` skills to all written output.
- Be direct, precise, active, and unambiguous.
- Never use em dashes. Use hyphens and straight quotes.

## Tools and Runtime

- **JS/TS:** `pnpm` if `pnpm-lock.yaml` exists, otherwise `bun`. Never use `npm` or `yarn`.
- **Python:** `uv`.
- **Rust:** `cargo`.
- **Go:** `go`.
- **Search:** `FFF` and `tgrep`.
- **Mobile and Mac testing:** Use `revyl` unless harness device rules override it.
- **Skills:** Master skills live in `Desktop/skills`, mirrored in `.agents/skills`.
