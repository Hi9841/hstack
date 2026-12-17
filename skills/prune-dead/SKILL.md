---
name: prune-dead
description: Trigger this only if the user says 'prune dead code' or explicitly requests removal of unused code or dependencies.
---

Find and delete everything in this codebase that has no live path from a real entry point. That covers dead code, unused dependencies, flags that never change, duplicate helpers, and unused config, assets and strings. Aim for a big cut, at least 15% of the code. Find what's dead with whole-program reachability analysis, the way a linker drops unused code. Prove that behavior didn't change by recording the test and output results before you start and checking they still match after each deletion. Finish with a before/after table of lines, files, dependencies and build size, and a list of anything that looks dead but has to stay, with the reason for each. If you can't reach 15%, say why and give the number you actually reached.
