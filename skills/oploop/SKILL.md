---
name: oploop
description: Trigger this only if the user says 'OpLoop' or explicitly requests an iterative optimization loop. For performance claims, use only the benchmark checklist by default.
---

# OpLoop

For a benchmark request or a performance claim, use the [benchmark checklist](references/benchmark-checklist.md) and report the evidence. Stop there unless the user requests OpLoop or iterative optimization. A request for one improvement alone does not start a loop.

## Full optimization loop

Keep the best verified version. Test one explanation at a time against that version.

## Set the target

1. Identify the action the user cares about. Define the start, finish, unit, direction, statistic, workload, and minimum useful improvement. Set a time or trial limit. Record limits for quality, resource use, and adjacent workflows.
2. Pin the initial revision, inputs, environment, and commands. Record baseline test failures by name. If work spans sessions, use the [ledger](references/ledger-template.md). Resume only after you check the revisions and reproduce the last result.
3. Read the [benchmark checklist](references/benchmark-checklist.md). Compare the unchanged version against itself to measure noise. If noise can hide a useful change, fix the measurement first.
4. Prefer the actual outcome. When it costs too much to measure each time, choose a [repeatable proxy](references/proxy-ladder.md). Verify that a change to the proxy moves the outcome in the expected direction. Repeat that check before you claim a gain.

## Measure

Use a separate profile to find the bottleneck. For a V8 or JSC CPU profile, use [cpuprofile.py](scripts/cpuprofile.py). Estimate how much of the total cost it can explain. Check [bounds and noise](references/measurement-and-ceilings.md) if results exceed that estimate or drift over time.

For elapsed time or sampled peak memory, use [bench.py](scripts/bench.py). For example, run this with separate control and candidate builds. Replace the paths and commands. The example requires identical stdout and a minimum two percent reduction.

```sh
uv run "<skill-dir>/scripts/bench.py" --name export --a "./export" --a-cwd ./prev --b "./export" --b-cwd ./work --runs 10 --warmup 2 --check-eq --min-improvement 2 --out results.jsonl
```

For structured results, validate the actual data and side effects. For throughput or tail latency, use a workload driver. Count completions, errors, retries, and timeouts. Keep cache state and concurrency comparable.

## Climb

1. Rank possible changes by measured cost, likely gain, and maintenance cost. Describe the expected effect and the result that can disprove it.
2. Check that a test covers the behavior on the control. Apply one change in isolation. Keep the workload, acceptance rules, and reference outputs fixed.
3. Run the correctness checks. Reject new failures, missing work, changed outputs, and regressions beyond the agreed limits. Ask before changes to public behavior or quality.
4. Compare the candidate with the last accepted version. Alternate run order. Check the full [checklist](references/benchmark-checklist.md) before you accept the result.
   - **Keep** a repeatable gain above noise and the useful margin. For the bundled runner, require `eligible_keep=True`. Exit code zero alone only confirms a valid run. Save the new control and profile again.
   - **Reject** a valid trial that misses a requirement. Undo only that trial. Record the cause so you do not repeat it.
   - **Invalid** means the measurement failed. Fix the setup and repeat. Exclude this trial from the decision.
5. Stop at the target, the budget limit, or three consecutive valid rejections on the same workflow. Reset the count after a gain. Stop sooner if no evidence supports another change.

## Verify and report

Compare the final clean build with the original on the real workload. Check peak load and resource limits. Restore host settings and stop processes you started.

For a stable lower-is-better metric, [ratchet.py](scripts/ratchet.py) can enforce a JSON budget. Use `check` for CI and `check --update` to tighten a verified limit. Keep noisy measurements out of hard gates.

Report the verdict, before and after values, unit, sample count, spread, method, and bottleneck. Include failed checks, rejected ideas, and what remains unverified. If the final comparison disagrees with the proxy, report the actual outcome and investigate the proxy.
