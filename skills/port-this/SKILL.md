---
name: port-this
description: Trigger this only if the user says 'port this' or explicitly asks for a full language or framework migration or its feasibility assessment.
---

# Port-This

Port the whole product against a pinned version. Keep the original usable until the replacement passes its acceptance checks.

## Decide what must survive

Read the release notes, entry points, tests, deployment files, and prior migration work. Identify the reason to move, the target, the source revision, and the conditions for rollback. For a feasibility request, compare the costs of a full port, a partial replacement, and the current system. Stop with a recommendation.

For implementation, keep the plan, rules, and evidence together in the project's migration folder. Reuse prior records. On resume, verify both revisions and the last successful check before you continue.

## 1. Map the work

Inventory the public workflows, stored data, integrations, error behavior, and release process. Give each workflow a stable ID, a source reference, a target owner, and an acceptance check. Track exceptions separately.

- **Language port.** Map dependencies and cycles. Preserve module boundaries where practical. Decide how to represent numbers, ownership, errors, cancellation, and external interfaces.
- **Framework port.** Map routes, state transitions, lifecycle, side effects, and platform APIs. Keep stable business logic. Replace the framework adapters behind a boundary that lets both versions run.
- **Both.** Isolate one change at a time where possible. Record which intermediate build proves each boundary.

Use the [migration guide](references/porting.md) for the dependency tools, rulebook, and coverage table. Inventory every gap the target cannot express directly.

## 2. Prove the comparison and the rules

Run the same cases against the original twice. Control time, randomness, and external responses. Verify that a deliberate defect in a disposable copy fails for the expected reason. If the checker misses it, repair the checker first.

Pilot a difficult workflow across boundaries. Check it against the original and review the translation choices. Update the rulebook and repeat on a fresh case before you scale. Record open decisions. Keep the original behavior until the owner approves a change.

## 3. Port in batches

Work in dependency order. Group cycles together. Assign one writer per target and review each batch for missing branches and inconsistent contracts. Reuse the same rules across batches. If a defect repeats, fix the rule and check earlier batches for the same defect.

## 4. Integrate and build

Run cheap local checks as you work. For expensive builds, collect diagnostics once per integrated batch. Group failures by common cause, fix shared contracts first, then rebuild. Check every target platform and release configuration in scope. Record skipped checks.

## 5. Run the product

Start the packaged build with clean state. Exercise the main workflow, failure recovery, restart, and upgrade with a copy of old data. Verify that rollback preserves access to that data.

## 6. Verify parity

Follow the [comparison guide](references/parity.md). Reproduce each difference as a small case, correct the port, and rerun the entire suite. Track source changes since the pinned revision and recheck affected workflows against the latest agreed source.

Report both build IDs, verified workflows, mismatches, accepted differences, untested cases, and rollback evidence. An empty queue or a successful build proves no behavior by itself. Keep deployment, traffic changes, and removal of the old implementation subject to separate approval.
