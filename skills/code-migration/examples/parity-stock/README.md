# Rehearse a stock reservation migration

Copy this directory to a temporary folder and run commands there. Use Node.js and uv with a local Python installation. The probe runs no network requests, merges, or deployments.

1. Run `uv run --offline --no-project python probe.py`. The imported test passes. Replay finds `reserve-last`: the new implementation refuses to reserve the last item. The probe prints a portable case and exits with status 1.
2. Append that case to the array in `cases.json`. In `config.json`, change `replay` to `{"mode":"off","input":null}`. Run the command again. `reserve-last` now fails without the recording. Keep its checks unchanged.
3. Append `"--fixed"` to the `candidate` command array. This selects the corrected implementation. Run the probe again. Both cases pass. Restore recorded replay and rerun. The exit status is 0 and no new case appears.
4. To check the checker, change the expected final stock in either case and rerun. The original must fail. Restore the expectation.

The probe tests these two local programs. It does not exercise merge policy, shadow traffic, or cutover checks.
