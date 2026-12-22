# Writing rules

## Find the shape of the code

```sh
uv run tools/enforce/enforce.py tree js 'const { now } = Date'
```

It prints each node's kind and text. Report the smallest node that is wrong.

## YAML rules

`language`, `rule`, `message`, `bad`, and `good` are required. `language: js` covers every JavaScript and TypeScript extension. The others are `rust`, `python`, `go`, `c`, `cpp`, `csharp`, `java`, `kotlin`, `swift`, `bash`, and `css`. `files` and `ignores` take globs from the repository root, such as `src/**` or `**/*.hot.ts`.

The `rule` uses the [ast-grep format](https://ast-grep.github.io/reference/rule.html):

| Key | Matches |
| --- | --- |
| `pattern: fetch($URL)` | Code of this shape. `$NAME` is one node, `$$$ARGS` is any number. |
| `kind: identifier` | A node of this kind |
| `regex: ^fetch$` | The node's text. Rust syntax, so no lookahead. Use `not` instead. |
| `inside: {...}`, `has: {...}` | The direct parent or child. Add `stopBy: end` to search all the way. |
| `field: name` | Used in `inside` and `has`, limits the match to that field |
| `any`, `all`, `not` | Combine the others |

To catch aliases, match every use of a name and list what is allowed under `not`, as the starter `use-clock-js` does.

## Python rules

A file with `MESSAGE`, `BAD`, `GOOD`, and `check(repo)`. Each example is a small repository: a dictionary of paths and contents, so a rule can be tested across files. If the rule looks only in `src/**`, the paths in its examples start with `src/` too.

`check` yields `path, node`, or `path, line_number`, with an optional message of its own.

| Call | Gives |
| --- | --- |
| `repo.files("src/**", ignores=[...], language="js")` | Matching paths. Every argument is optional. |
| `repo.read(path)` | The text of any file, such as Markdown or JSON |
| `repo.tree(path)` | The root syntax node |
| `node.find_all(pattern="...")`, `node.find_all(kind="...")` | Matching nodes inside this one. `find` gives the first or `None`. |
| `node["NAME"]`, `node.get_multiple_matches("ARGS")` | What `$NAME` or `$$$ARGS` matched |
| `node.parent()`, `node.ancestors()`, `node.children()`, `node.field("name")` | Nodes around it |
| `node.kind()`, `node.text()`, `node.range().start.line` | What it is and where. Lines here start at 0. |

Follow the code as far as the bug needs. To check the order of two calls, find both inside the same function and compare their positions. To check that every case is handled, collect the names from the type in one file and the entries in another.

The starter `env-docs-js` is a full example across two files.

## Starters

Copy one with `init <repo> <starter>` and edit it: `ban-global-js`, `ban-call-python`, `use-clock-js`, `field-type-rust`, `env-docs-js` with `static-env-js`, and `explain-suppression-js`, `-rust`, or `-python`.

## When a rule does not run

Exit code 2 means a rule is broken: an example gives the wrong answer or does not parse, a path matches no file, a key is misspelled, or the Python raised an error. The message names the rule.
