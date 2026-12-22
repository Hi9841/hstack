---
name: port-this
description: Trigger this only if the user says 'port this' or explicitly asks for a full language or framework migration or its feasibility assessment.
---

# Port this

Move a product to a new language or framework without losing behavior. The original is the specification, including the parts nobody wrote down. Keep it usable until the replacement passes the same checks.

## Decide

Find the reason for the move and check that a port fixes it. Compare a full port with replacing only the part that hurts and with staying put. For a feasibility request, stop here with a recommendation, the main cost, and the riskiest workflow.

To go ahead, pin the source revision. Keep the plan, rules, and evidence in the project's migration folder. On a later session, read them and reproduce the last result before you continue.

## Map what must survive

List everything a user or caller can observe: workflows, stored data, public APIs, URLs, configuration, errors, installs, and upgrades. Track one row for each.

| ID | Behavior in the original | Where it goes | Ported | Verified |
| --- | --- | --- | --- | --- |
| P1 | Reopens the last document after an upgrade | Settings adapter | Yes | No, needs a copy of old data |

Code that exists is not verified behavior, so keep those columns apart. Dropping a row needs the owner's approval, recorded on the row.

The bar is what someone relies on. A quirk of the old runtime that no caller, test, or stored data depends on gets a line in the report, not code. Examples are how it prints a whole float, the text of its errors, or the invalid input it happens to accept. Take the target's natural behavior there. If you cannot tell whether anyone relies on a quirk and matching it costs more code than the feature, leave it out and list it as an open difference.

Then list what the target cannot express directly, such as number sizes, missing against null, ownership, error types, cancellation, and ordering. Decide each one once and write it down as a rule for every batch. Where the compiler or linter can hold a rule, use [enforce-rules](../enforce-rules/SKILL.md).

If both the language and the framework change, do one at a time where you can.

## Build the comparison first

Follow [parity](references/parity.md). Run the same cases against the original twice, then break a copy on purpose. Until the comparison catches that break, a pass means nothing.

## Port

- Start with the hardest workflow that crosses every layer. Fix the rules with what it teaches you before you scale.
- **Language port.** Work in dependency order, and treat a cycle as one unit. If the project has no dependency graph, use a [mapper](#dependency-order).
- **Framework port.** Work one workflow at a time. Keep the business logic and replace the framework behind a boundary that lets both versions run.
- Write it the way the target language is normally written, not as a line by line copy. A port much larger than the original is a sign that you are rebuilding the old runtime.
- Keep odd product behavior, such as a rounding rule or a default, until the owner approves a change. Log improvements for later.
- When a defect shows up twice, fix the rule and recheck the earlier batches.

## Finish

Port what changed in the original since the pinned revision, then run the full comparison. Start the packaged build from a clean state and again on a copy of old data. Exercise recovery from failure, restart, upgrade, and rollback. After a rollback, the original must still read the data.

Report both revisions, the verified workflows, the differences that are accepted or open, and what is untested. Deploying, moving traffic, and deleting the original each need separate approval.

## Dependency order

Run the mapper for the source language from this skill's folder, with an output folder outside the source.

```sh
bun scripts/depmap_ts.mjs --root SOURCE --out MAP
uv run scripts/depmap_python.py --root SOURCE --out MAP
uv run scripts/depmap_c.py --root SOURCE --out MAP
```

`order.txt` lists one batch per line with dependencies first, `cycles.txt` lists the cycles, and `edges.tsv` lists every import. The mappers read source text, so check dynamic imports, generated code, and conditional includes against the real build.

For a large mechanical port, read how [Anthropic](https://claude.com/resources/articles/ai-code-migration) and [Bun](https://github.com/oven-sh/bun/commit/46d3bc29f270fa881dd5730ef1549e88407701a5) ran theirs.
