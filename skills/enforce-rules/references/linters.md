# Linters

Read the section for the linter the repo uses. Confirm syntax against the installed version, since custom rule support changes quickly.

## Oxlint

`jsPlugins` loads a local plugin written in JavaScript or TypeScript. The API follows ESLint, so most ESLint rules work unchanged.

```ts
// tools/lint/index.ts
export const noAlloc = {
  meta: { messages: { alloc: "No allocation in .hot files. Reuse a preallocated object." } },
  create(context) {
    const report = (node) => context.report({ node, messageId: "alloc" });
    return { ObjectExpression: report, NewExpression: report };
  },
};
export default { meta: { name: "repo" }, rules: { "no-alloc": noAlloc } };
```

```json
{
  "jsPlugins": ["./tools/lint/index.ts"],
  "overrides": [{ "files": ["**/*.hot.ts"], "rules": { "repo/no-alloc": "error" } }]
}
```

- Test with `RuleTester` from `oxlint/plugins-dev`. Under Bun, set `RuleTester.describe` and `RuleTester.it` from `bun:test`.
- A missing plugin file or an unknown rule name fails the run. A glob that matches nothing passes.
- `--report-unused-disable-directives` finds suppressions that no longer do anything.
- For a banned import, use the built-in `no-restricted-imports` with a message.

## ESLint

Import a local plugin object in `eslint.config.js` and turn the rule on for a `files` glob. Try `no-restricted-syntax` and `no-restricted-imports` first. They take a selector or path and a message, with no plugin.

## Clippy

Ban a function, type, macro, or field in `clippy.toml`. No plugin is needed.

```toml
disallowed-methods = [
  { path = "std::env::var", reason = "Read settings through config::get." },
]
```

```toml
# Cargo.toml
[lints.clippy]
disallowed_methods = "deny"
allow_attributes = "deny"                 # suppress with #[expect], which warns once it is unused
allow_attributes_without_reason = "deny"
```

- A path that does not resolve prints a warning and exits 0, even with `-D warnings`. Read the output for "does not refer to a reachable function".
- Mark the one permitted caller with `#[expect(clippy::disallowed_methods, reason = "...")]`.
- `allow_attributes` can flag many existing lines. Count them before you turn it on.
- For shapes Clippy cannot ban, use ast-grep. Use Dylint only when the rule needs type information.

## Ruff

Ruff cannot load custom rules. To ban a Python function or module, use the built-in `TID251`. It also catches `from subprocess import run`. For any other shape, use ast-grep.

```toml
# ruff.toml
[lint]
extend-select = ["TID251"]

[lint.flake8-tidy-imports.banned-api]
"subprocess.run".msg = "Use tools.run, which sets a timeout."
```

## ast-grep

Use it for Go, Rust, Python, and other languages where the repo's linter has no custom rules.

```yaml
# rules/no-raw-subprocess.yml, with "ruleDirs: [rules]" in sgconfig.yml
id: no-raw-subprocess
language: Python
severity: error
message: Run commands through tools.run, which sets a timeout.
files: ["src/**"]
ignores: ["src/run.py"]
rule:
  pattern: subprocess.run($$$ARGS)
```

- Start globs without `./`. With it, the rule matches nothing and exits 0.
- `ast-grep scan` exits 1 on an error and 0 on a warning.
- Put `valid` and `invalid` cases in the `testConfigs` directory and run `ast-grep test --skip-snapshot-tests`. The plain command fails until snapshots exist.
- The pattern matches syntax only. An alias such as `from subprocess import run` needs its own pattern.
