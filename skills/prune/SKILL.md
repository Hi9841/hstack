---
name: prune
description: Trigger this only if the user says 'prune' or explicitly requests a dedicated pass to remove dead code or simplify code without changing behavior.
---

# Prune

Make the codebase smaller and easier to hold in your head without changing what it does. Cut what is dead, then simplify what is left. Make the changes, do not just list them. Cover the area the user named, or the whole codebase if they named none.

## Pin the behavior

Run the existing checks and save the results. Where you will touch a public boundary that has no test, add one that records what it does today. Measure lines, files, and dependencies.

## Cut the dead

Trace from the real entry points: binaries, routes, exports, jobs, scripts, and CI. Whatever nothing reaches goes, including dependencies, assets, strings, config, flags that never change, and tests that only cover removed code.

A text search misses dynamic imports, reflection, names built from strings, templates, and outside callers of a published API. Rule those out before you delete. If you cannot, keep the code and list it.

## Simplify the living

Every layer, option, and helper has to earn its place.

- Inline wrappers that hide nothing and abstractions with one user.
- Remove options no caller sets and handling for states that cannot happen.
- Merge duplicates that change together. Leave lookalikes that change for different reasons.
- Replace combinations of flags and optional fields with a type that can only hold valid states. Parse input once at the edge, then trust it inside.

## Taste

A good cut removes a concept, not just lines. Skip dense one-liners, renames, and reformatting. Stop when the next cut would make the code harder to read, and keep complexity the problem itself requires.

Keep each cut separate so one can be reverted alone, and rerun the checks after it.

## Report

Give lines, files, and dependencies before and after, the cuts that mattered most, and anything that looks dead or needless but stays, with the reason.
