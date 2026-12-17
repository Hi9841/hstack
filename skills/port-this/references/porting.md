# Plan a full port

## Track coverage

Keep one row per observable workflow. Give every source capability a destination or an explicit disposition. Use separate columns for implementation and verification.

| ID | Source contract | Replacement | Implementation | Evidence still needed |
| --- | --- | --- | --- | --- |
| P1 | Reopen the last document after an upgrade | Target settings adapter | Complete | Upgrade a copy of old data and reopen the document |
| P2 | Cancel a shortcut before release | Native input handler | Complete | Verify focus and cancellation on each supported OS |

Record each approved difference with its ID, reason, and approval. Keep unsupported features and unavailable test platforms visible. The [Orbit checklist](https://github.com/Hi9841/Orbit/blob/main/migration/parity.md) illustrates how to separate an implemented command from a verified workflow.

## Order a language port

Use the project's dependency graph if available. Otherwise, run the appropriate helper from the skill folder. Set the source and output paths to separate directories.

```sh
uv run scripts/depmap_python.py --root SOURCE --out MAP
bun scripts/depmap_ts.mjs --root SOURCE --out MAP
uv run scripts/depmap_c.py --root SOURCE --out MAP
```

Inspect `edges.tsv`, `cycles.txt`, and `order.txt`. Check missing aliases, dynamic imports, generated bindings, and conditional includes against the actual build. Treat each cycle as one unit.

For a one-to-one file map, [make_manifest.py](../scripts/make_manifest.py) applies path substitutions to the order file. Inspect it for collisions. Run [queue_runner.mjs](../scripts/queue_runner.mjs) from the project root with that manifest. Use `status`, `next --batch 5`, and `verify`. This queue tracks files only. Check remaining work and parity separately.

## Order a framework port

Use workflow IDs when several source files become one target component. Start with a real path through storage, domain logic, and UI. Compare both adapters against the same state. Then replace the rest of the routes or screens in groups.

Preserve entry points, URLs, navigation history, configuration, accessibility, and installer identity where applicable. Test upgrades with realistic data. For irreversible schema changes, require a tested recovery path before release. See [HyperType's staged replacement](https://github.com/Hi9841/HyperType/blob/main/migration/PLAN.md).

## Decide recurring questions once

For each ambiguity record the source behavior, target rule, exceptions, and test ID. For example, a missing field and an explicit null can trigger different defaults. Keep them distinct in the target. Record amendments between batches and identify the earlier units that need another check.

Use [Anthropic's migration process](https://claude.com/resources/articles/ai-code-migration) for the pilot and batch review, and [Bun's migration guide](https://github.com/oven-sh/bun/commit/46d3bc29f270fa881dd5730ef1549e88407701a5) for large mechanical ports.
