---
name: enforce-rules
description: Use on every bug fix, before you report it done. Writes a custom lint rule that stops that kind of bug from coming back, or decides that none fits. Also use when the user wants a convention or a way of working to fail automatically.
---

# Enforce rules

When you find a bug, fix it, then write a lint rule that would have caught it. The next person or agent who makes the same mistake gets a failed check that tells them what to do.

## 1. Name the mistake

Ask what made the bug possible, not where it showed up. The rule covers the mistake everywhere, not the one line.

| The bug | The rule |
| --- | --- |
| An order was lost because `db.save()` was not awaited | Every call to a function that writes must be awaited or returned |
| A worker hung on a request with no timeout | Every request sets a timeout |
| A listener leaked after the panel closed | A file that calls `addEventListener` also removes it, or passes a `signal` |
| A new status showed a blank badge | Every value of `Status` has an entry in `labels` |
| A deadlock when two calls took locks in a different order | `accounts` is always locked before `ledger` in a function |

A stricter type counts only if a command in CI checks types. If nothing runs the type checker, write the rule.

Some bugs have no pattern, such as a wrong formula or a typo in one place. A rule for those would only match the old line. Write a regression test and say why there is no rule.

## 2. Write the rule

If a linter the repo already runs has a rule for it, turn that on as an error. See [built-in rules](references/built-in-rules.md). Otherwise add your own to the linter in this skill, which runs with `uv`:

```sh
uv run <skill>/scripts/enforce.py init <repo>
```

That puts the linter in `tools/enforce/`. Each file in `tools/enforce/rules/` is one rule. Use YAML when the mistake is a shape of code, and Python when you have to follow something: what else the function does, the order of calls, a type, or another file. Go as deep as the bug needs.

```yaml
# rules/await-writes.yml
language: js
message: Await this write. An unawaited save lost orders when the process exited.
rule:
  pattern: db.$METHOD($$$ARGS)
  not: { inside: { any: [{ kind: await_expression }, { kind: return_statement }] } }
bad:
  - db.save(order)
good:
  - await db.save(order)
```

```python
# rules/listener-cleanup.py
MESSAGE = "Remove this listener or pass a `signal`. A closed panel kept handling events."
BAD = [{"a.ts": 'window.addEventListener("resize", draw)'}]
GOOD = [
    {"a.ts": 'window.addEventListener("resize", draw); window.removeEventListener("resize", draw)'},
    {"a.ts": 'window.addEventListener("resize", draw, { signal })'},
]


def check(repo):
    for path in repo.files(language="js"):
        root = repo.tree(path)
        removed = {call["EVENT"].text() for call in root.find_all(pattern="$T.removeEventListener($EVENT, $$$REST)")}
        for call in root.find_all(pattern="$T.addEventListener($EVENT, $$$REST)"):
            if call["EVENT"].text() not in removed and "signal" not in call.text():
                yield path, call
```

[Writing rules](references/writing-rules.md) has the matchers and the Python API.

- The first `bad` example is the code that had the bug. The first `good` example is your fix.
- Add the other ways someone would make the same mistake, and look-alikes that are fine.
- The message says what to do and what went wrong last time. It is all the next agent reads.

The linter runs the examples first and refuses a rule that gets one wrong.

## 3. Use it

- **Check it against the real bug.** Put the old code back, watch the rule catch it, and restore the fix.
- **Fix the others.** The rule often finds the same bug in more places. Fix those that are clearly wrong. If there are many, or you are not sure, list them and ask.
- **Connect it** to the check command the repo already uses, and make sure CI runs that and installs `uv`, for example with `astral-sh/setup-uv`.
- **Remove a written instruction** that the rule now replaces.

One line can be allowed with `// enforce-ignore RULE: reason`. When you use another linter's rule, add the starter `explain-suppression-js`, `-rust`, or `-python`, so a disable comment needs a reason too.

In a repo that belongs to someone else, describe the rule and offer it. Do not add the linter to their project unasked.

Report the bug, the mistake behind it, the rule, what else it found, and what it cannot catch.
