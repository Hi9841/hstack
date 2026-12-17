---
name: principle-laziness-protocol
description: Trigger this if the user says 'smallest possible fix' or 'use the laziness protocol'.
---

# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.
