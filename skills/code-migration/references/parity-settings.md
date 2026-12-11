# Configure a migration

Copy the template to `migration/config.json`. Paths and commands are relative to the project root. These settings instruct the agent and project tools. They do not install a runner.

- `version`: accept `1` only. Stop on unknown fields or values.
- `contract`: one case collection shared by both adapters. Keep case IDs unique.
- `original`, `candidate`: argument lists for the adapter commands. Pass each case as JSON on standard input. Read observations as JSON from standard output. Treat process or protocol errors as harness failures, not behavior differences. Do not interpret arguments as shell code. Empty commands block the run.
- `replay.mode`: use `off` with a null `input`, `recorded` with a sanitized fixture path, or `shadow` with an explicitly approved read-only capture source. Confirm retention and isolation before shadowing. Never switch modes as a fallback.
- `merge`: `manual` leaves the reviewed change for the owner. `when-ready` uses the project's approved merge mechanism only with explicit permission, independent review, and required checks on the current revision.
- `cutoverChecks`: list project-specific criteria with measurable limits, such as coverage per request class, latency under load, and a rollback rehearsal. An empty list blocks cutover. No setting authorizes a production switch.
- An unresolved mismatch blocks cutover unless the owner explicitly accepts that specific difference. Record the case ID, reason, and approval. Do not remove its evidence or count it as a match.
