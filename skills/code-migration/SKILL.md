---
name: code-migration
description: Assess or port a codebase to another language. Use for language rewrites, portable behavior tests, or parity checks against recorded traffic. Not for single-file conversions.
---

# Code migration

Use one versioned behavior contract for both implementations. Claim a failing behavior, not a source file.

1. Define the public behavior, pinned source revision, known gaps, and cutover criteria. For an assessment, report cost, risks, and whether a reliable comparison exists; stop there. For an existing six-step migration, keep its [manual](README.md) unless the owner requests a switch.
2. Copy [the settings template](templates/parity-config.json) to the project. Resolve the commands and gates using [the configuration rules](references/parity-settings.md). Settings do not grant permission to merge, deploy, or access traffic.
3. Convert public test assertions into portable cases: stable ID, original assertion, initial state, ordered requests, expected responses and effects. Record unsupported assertions as gaps. Reset state per case. Run every case on the pinned original. Temporarily change an expectation and prove the checker rejects it. Restore it, run the candidate, and record failing IDs outside the contract.
4. Claim a failing ID and its write scope in the project queue. Skip overlapping claims. Reproduce the failure, fix the candidate, then run the whole contract. Reject new failures, missing cases, and runner errors. An independent reviewer checks the fix and the expectations. Follow the merge policy; record the revision or blocker and release the claim.
5. Replay against the latest integrated build; record its immutable ID. Supply both builds with identical sanitized input and recorded dependency responses. Isolate state and suppress external writes. Reduce each distinct mismatch to a case that passes on the original and fails on that candidate. Add it to the same contract and return to step 4. Keep unstable results and source drift open; do not copy the candidate output into an expectation.
6. Report remaining failures, assertion gaps, replay scope, build IDs, and evidence for each cutover check. If replay is off, report it as untested. Recheck parity when the source changes. An empty queue does not authorize cutover.

For a local rehearsal, run the [stock reservation example](examples/parity-stock/README.md).
