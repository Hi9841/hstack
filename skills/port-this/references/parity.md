# Compare behavior

## Build an independent check

Prefer public tests that both versions can run. For tests tied to internals, extract the inputs, initial state, ordered actions, expected results, and observable side effects. Preserve each original assertion or list it as a gap.

For command adapters, start with the [config template](../templates/parity-config.json) and [settings](parity-settings.md). The [stock example](../examples/parity-stock/README.md) shows how a recorded failure becomes a regression case.

Check repeatability on the original. Then make a known defect fail. Verify the checker can distinguish absent values, null, nonfinite numbers, reordered events, and precision loss where relevant. If most cases fail at once, inspect the adapters first. Never regenerate expectations from the candidate.

## Choose evidence by surface

- **Library or CLI.** Compare return values, stream contents, exit codes, files, errors, and cleanup. Test malformed input and boundary sizes.
- **Application.** Replay the same actions with the same data. Check focus, keyboard access, cancellation, navigation, persistence, and recovery after a restart.
- **Visual parity.** Match viewport, fonts, scale, theme, and motion. Compare both fine detail and broad areas of color. Calibrate against repeat captures and intentional defects. [HyperType's validation](https://github.com/Hi9841/HyperType/blob/main/migration/parity/VALIDATION.md) demonstrates why one pixel metric can miss a surface change.
- **Service.** Start with sanitized recordings. Replay the same dependency responses to both versions. Isolate writes and suppress charges, notifications, and other external effects. Live comparisons require explicit approval and a verified isolation boundary. See [Anthropic's Messages API port](https://www.anthropic.com/research/migrating-api-to-rust).

## Close each mismatch

1. Find the first difference. Group repeats by cause and build ID. Record both the number of distinct failures and how often they occur.
2. Reduce one failure to a case that passes on the original and fails on the replacement. Keep unstable cases open.
3. Fix the candidate. Rerun the case, related workflows, and the full contract. Repeat the broader comparison on the integrated build.
4. Check the denominator. Report matched, mismatched, exempt, and untested cases separately. Missing results, skipped platforms, and adapter crashes cannot count as matches.

If the source changes, record all upstream edits since the last comparison. Port relevant fixes and repeat the checks. Before cutover, rehearse rollback and confirm all agreed release criteria on the exact build.
