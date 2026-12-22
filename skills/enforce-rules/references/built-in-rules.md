# Built-in rules

Prefer these when they cover the whole rule. Use error severity, because warnings exit 0. Then break the rule once, since several of these do nothing when misconfigured.

## Oxlint

- `no-restricted-globals` with `checkGlobalObject: true` bans `fetch`, `globalThis.fetch`, `window.fetch`, and `self.fetch`. Add `no-restricted-properties` for `Bun.fetch`.
- `no-restricted-imports` bans an import, with a message.
- `import/no-default-export` needs `import` in `plugins`. Without it the rule does nothing and exits 0. Setting `plugins` replaces the default list, so repeat `typescript`, `unicorn`, and `oxc`.
- Limit a rule to some files with `overrides`. A glob that matches nothing passes.

```json
{
  "rules": {
    "no-restricted-globals": ["error", { "globals": [{ "name": "fetch", "message": "Use `request`." }], "checkGlobalObject": true }]
  },
  "overrides": [{ "files": ["src/http.ts"], "rules": { "no-restricted-globals": "off" } }]
}
```

ESLint has the same rules, plus `no-restricted-syntax`, which takes a selector and a message.

## Clippy

```toml
# clippy.toml, also disallowed-types, disallowed-macros, and disallowed-fields
disallowed-methods = [{ path = "std::env::var", reason = "Read settings through config::get." }]
```

```toml
# Cargo.toml
[lints.clippy]
disallowed_methods = "deny"
```

A path that does not resolve prints a warning and exits 0, even with `-D warnings`. Look for "does not refer to a reachable function". Mark the one permitted caller with `#[expect(clippy::disallowed_methods, reason = "...")]`.

## Ruff

```toml
[lint]
extend-select = ["TID251"]

[lint.flake8-tidy-imports.banned-api]
"subprocess.run".msg = "Use tools.run, which sets a timeout."
```

This also catches `from subprocess import run`. Ruff cannot load custom rules.
