---
name: enforce-rules
description: Use when the user wants a mistake or convention to fail automatically instead of being caught in review, such as "make this fail", "stop people using X", or "keep these in sync". Includes a linter for custom rules.
---

# Enforce rules

Turn a rule people have to remember into a check that gives the same answer every time. This skill ships the linter. A rule is a short YAML file, so do not write a new checker for each one.

If the user asks what to enforce, look for evidence first: corrections repeated in reviews and past sessions, fixes that keep coming back, and "never" and "always" lines in `AGENTS.md`.

## Pick the place

Use the first that works:

1. **The API or type**, so the wrong code cannot be written.
2. **A rule the repo's linter already ships.** See [built-in rules](references/built-in-rules.md).
3. **The linter in this skill**, for anything one file's syntax shows, and for two lists that must match, such as docs and code.
4. **The action itself**, when the rule is about running something. Make the script refuse, and add an agent permission rule, which covers only that agent.

If none fits, the rule is taste. Say so and leave it as prose.

## Add the linter

It needs `uv`, and it works for JavaScript, TypeScript, Rust, Python, Go, C, C++, C#, Java, Kotlin, Swift, Bash, and CSS.

```sh
uv run <skill>/scripts/enforce.py init <repo> [starter ...]
```

This copies the linter to `tools/enforce/` with the starters you name. Start from the closest one and edit it:

| Starter | Enforces |
| --- | --- |
| `ban-global-js`, `ban-call-python` | Use our wrapper, not the original |
| `use-clock-js` | Read a built-in through one module, aliases included |
| `field-type-rust` | Struct fields use a wrapper type |
| `env-docs-js` with `static-env-js` | A documented list equals what the code uses |
| `explain-suppression-js`, `-rust`, `-python` | Other linters cannot be switched off without a reason |

A rule looks like this. [Writing rules](references/writing-rules.md) covers matchers and comparisons.

```yaml
# tools/enforce/rules/use-request.yml
language: js # every JS and TS extension
ignores: ["src/http.ts"]
message: Use `request` from src/http.ts. It adds the auth header.
rule:
  kind: identifier
  regex: ^fetch$
bad:
  - fetch("/cart")
  - const get = fetch
good:
  - api.fetch("/cart")
```

The linter runs the examples before the rule. It exits 2 if an example gives the wrong answer or a path matches no file, and 1 if the code breaks a rule.

## Make it hold

- **Message.** Name the replacement and the reason. It is all the next agent reads.
- **Bad examples.** Include the other ways someone would write the same thing without meaning to cheat, such as an alias or `window.fetch`. Stop there, and report what still gets through.
- **Good examples.** Include look-alikes that must pass.
- **Existing violations.** Fix them when the change is safe, and think about each one: a timer and a timestamp may need different replacements. If there are too many, report the count and ask.
- **Exceptions.** `// enforce-ignore RULE: reason` allows one line. Without a reason, or when it is not needed, it fails.
- **Other linters.** If you used a built-in rule, add the suppression starter for that language, because a disable comment is the first thing an agent tries.
- **Run it everywhere.** Add `uv run tools/enforce/enforce.py` to the command the repo already uses for checks. Confirm CI runs that command and has `uv`, for example from `astral-sh/setup-uv`. Break the rule in a real file once and watch that command fail.

## Remove the prose

Delete the instruction the check replaces. Keep the line if the check covers only some of the people or agents it is meant for.

Report the rule, the command that runs it, the failing output, what you changed to comply, and what can still get through.
