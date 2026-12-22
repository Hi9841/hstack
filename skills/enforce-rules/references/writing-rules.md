# Writing rules

## Find the shape of the code

```sh
uv run tools/enforce/enforce.py tree js 'const { now } = Date'
```

It prints each node's kind and text. Match the smallest node that is wrong, since that is the line the report names.

## Matchers

Rules use the [ast-grep rule format](https://ast-grep.github.io/reference/rule.html).

| Key | Matches |
| --- | --- |
| `pattern: fetch($URL)` | Code of this shape. `$NAME` is one node, `$$$ARGS` is any number. |
| `kind: identifier` | A node of this kind |
| `regex: ^fetch$` | The node's text. Rust syntax, so no lookahead. Use `not` instead. |
| `inside: {...}`, `has: {...}` | The direct parent or child. Add `stopBy: end` to search all the way. |
| `field: name` | Used in `inside` and `has`, limits the match to that field |
| `any`, `all`, `not` | Combine the others |

`constraints` limits a `$NAME`, as in `constraints: { URL: { regex: '^"http:' } }`.

To catch aliases, match every use of the name and list what is allowed under `not`, as `use-clock-js` does. To allow code in some places, prefer `files` and `ignores` over a clever matcher. Both take globs from the repository root, such as `src/**` or `**/*.hot.ts`.

## Compare two lists

`compare` collects names from two places and fails on any name that is in only one. Each side uses `language` and `rule`, or `text` with a regular expression for files such as Markdown. The name is the `$NAME` that `name` picks, the first group of `text`, or the whole match. `examples` maps a snippet to the names it must give.

```yaml
message: Change include/engine.h and the exports together.
compare:
  the header:
    text: \b(engine_\w+)\(
    files: include/engine.h
    examples: { "int engine_run(void);": [engine_run] }
  the library:
    language: rust
    files: ["ffi/**"]
    name: NAME
    rule: { pattern: "pub extern \"C\" fn $NAME($$$ARGS) -> $RET { $$$BODY }" }
    examples: { 'pub extern "C" fn engine_run() -> i32 { 0 }': [engine_run] }
```

If code can reach a name in a way the rule cannot read, such as `process.env[key]`, ban that way with a second rule.
