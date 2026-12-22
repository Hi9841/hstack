# Compare behavior

## Share one set of cases

Use public tests that both versions can run. For anything else, put a thin adapter in front of each version that takes the same case as input and prints what happened, so one file of cases drives both. Take expected results from the original, never from the port.

Carry over every assertion in the original's tests, or list it as a gap. Hold time, randomness, and outside responses fixed.

Check that the comparison can tell apart a missing value and null, reordered events, NaN and infinity, and lost precision. If most cases fail at once, suspect the adapters first.

## What to compare

- **Library or CLI.** Return values, output streams, exit codes, files, and errors. Include malformed input and boundary sizes.
- **App.** The same actions on the same data. Include focus, keyboard, cancellation, navigation, and state after a restart.
- **Visuals.** Match viewport, fonts, scale, theme, and motion. Compare fine detail and large areas separately, because one pixel score can hide a changed surface.
- **Service.** Replay sanitized recordings, and give both versions the same dependency responses. Block writes, charges, and notifications. Comparing on live traffic needs explicit approval. See [Anthropic's Messages API port](https://www.anthropic.com/research/migrating-api-to-rust).

## Close a mismatch

1. Find the first difference and group the repeats by cause.
2. Reduce it to a case that passes on the original and fails on the port, and add it to the shared cases.
3. Fix the port, then rerun the full set.

A mismatch stays open until it is fixed or the owner accepts that specific difference. Count matched, mismatched, accepted, and untested cases separately. A skipped platform or a crashed adapter is untested, not a match.
