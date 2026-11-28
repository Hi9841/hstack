---
name: opci
description: Optimize CI latency and cost without loss of check coverage. Use for OPCI, slow pull request checks, long runner queues, or CI performance budgets.
---

# OPCI

Target a PR verdict in under 1 minute at p50 and under 2 minutes at p95.

The reference pipeline reached a full CI run under 1 minute. It replaced Vitest with `bun test`, `tsc` with `bun check`, Oxlint with `bun lint`, and Oxfmt with `bun fmt`. It used recorded test times for shards and selected tests by PR diff. Backend tests built the app once per process. Lint, type checks, builds, and tests ran in parallel.

## Protect the merge gate

Require the full suite on the merge queue candidate before it can reach the default branch. Limit affected-project selection to PR feedback. Verify that the queue triggers the full suite and that branch protection requires its result.

Preserve or expand lint rules and required checks. Keep automatic retries disabled and report failures on the first attempt. Keep the current test deadlines and run every test in the full suite. Fix flaky checks at their source. If the full merge gate is absent, keep PR checks complete until the gate works.

## Measure the baseline

1. Read the CI workflows, required checks, runner configuration, and repository instructions.
2. Collect the latest 150 relevant runs, or all available runs if fewer exist. Record the sample size and time window.
3. Measure PR latency from commit or workflow trigger to required verdict. Use the same start event before and after.
4. Report p50 and p95 for PR latency and each job's queue, setup, and execution time. Use step timestamps to separate setup from execution. Mark unavailable timestamps.
5. Report cache hit rate, billed runner time, and cost. Report cancellations and failures separately so they cannot make latency appear lower.
6. Find the job sequence that determines the PR verdict. Rank changes by their expected effect on that sequence and fix the largest measured delay first.

## Apply and verify one change at a time

| Area | Default target | Candidate change |
| --- | --- | --- |
| Runner queue | Under 5 seconds | Use warm Blacksmith runners for GitHub Actions if measurements support the switch for long and short jobs. Cancel superseded runs for the same PR. Keep merge queue runs independent. |
| Setup | Under 15 seconds and over 95% PR cache hits | Put the toolchain in the runner image. Seed caches from the default branch. Cache `node_modules` by lockfile, platform, and runtime. Use a blobless clone (`filter: blob:none`) with the history that diff selection needs. |
| Slowest job | Under 35 seconds | Run lint, type checks, builds, and tests in parallel. Combine short checks in one job if it reports every failure. |
| Lint | Under 1 second | Use `bun lint` with the existing `.oxlintrc.json`. Enable all applicable rules. Verify rule and plugin coverage. |
| Format | Under 1 second | Use `bun fmt`. Verify file coverage and format checks. |
| Type check | Under 5 seconds | Use `bun check` with TypeScript 7. Verify project references and diagnostics. |
| Tests | Under 30 seconds per shard | Use `bun test`. Measure test coverage and verify isolation before you switch. |
| Local hooks | Under 9 seconds | Use `hk` hooks. Format and lint staged files in pre-commit. Run the same check as CI in pre-push. |

Keep each required job independent where possible. Move independent migration checks or app tests off the longest job sequence if the split saves time.

Keep `vitest` imports during the Bun migration if the compatibility layer preserves their behavior. Isolate modules within a process. Verify cleanup before you remove process isolation. Reset shared state after each file. Run tests in random order and record the seeds.

In backend tests, build the app once per process. Reset mutable state between tests. Document cleanup requirements in the repository instructions.

Measure the benefit of more cores before you add shards. Match workers to the available cores. Give each shard its own disposable database. Split any test file that takes more than 20 seconds.

Record each file's time on every full run of the default branch. Use those times to balance shards. Verify that the full run executes every test file exactly once across all shards.

On PRs, run the tests that the diff can reach. Use the merge base and include transitive dependencies. Document the inputs that require a full run, such as shared configuration or missing dependency data. Compare the selection with a full run for representative changes.

On a disposable branch, introduce a known failure in an indirectly affected test. Verify that the PR check catches the failure. Then force the selector to omit the test. Verify that the full merge gate still fails.

For two weeks, record each test failure that you fix. Classify each failure as a regression or a change with no effect on behavior. Remove a test only if it protects no behavior. Record the patterns to avoid in `AGENTS.md`. Retain tests for authorization, privacy, migrations, and concurrency.

Use Bun for installs and scripts where repository rules permit it. Keep installs reproducible. Confirm that the installed version supports each command. If a command requires a canary, pin the exact version.

Compare old and new tools on the same revisions. Record each missing check or diagnostic. If you find a coverage gap, keep the old tool or add a check. After you verify coverage, remove redundant npm, Yarn, pnpm, Prettier, ESLint, Oxlint, Oxfmt, Vitest, and Jest dependencies and configuration.

Use real CI runs to compare the same workload and runner conditions. Include warm and cold caches where relevant. Fail the required budget check if any job exceeds its budget. Use CI service metrics for queue time. Report the phase that exceeded its budget.

## Deliver the changes

Use one small PR per independently verified change when the user authorizes PRs. Include before-and-after results in each PR. Complete independent work before you group requests for new accounts, secrets, or paid capacity. Include estimated monthly cost for each paid option.

Report total CI time, PR p50 and p95, billed runner time, and monthly cost before and after each change. Label estimates and list open targets. Include evidence that the merge queue ran the full suite.
