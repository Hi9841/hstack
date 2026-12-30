---
name: design-principles
description: Trigger this only if the user says 'design-principles' or explicitly asks to derive or revise a project's design principles from past decisions.
---

# Design principles

What would the user pick next?

Review their last 100 commits or the supplied history. Look through diffs and decision notes for recurring tradeoffs, reversals and exceptions. Flag uncertain attribution.

Write up to five supported principles in the existing guide or `docs/design-principles.md`. For each, name the preferred choice, why it wins, when it loses and which commits show it. Label inferences. Current explicit decisions take priority.

Try each principle on a new choice. If it can't distinguish the options, sharpen it or drop it.
