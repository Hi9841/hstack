---
name: enforce-rules
description: Use when a convention or repeated mistake should fail a command instead of relying on instructions, including writing custom lint rules.
---

# Enforce rules

Turn a rule people have to remember into a check that fails. The rule is enforced when breaking it exits nonzero in a command that already runs.

## Workflow

1. **State the rule.** Write what is wrong, which files it covers, and what to do instead. If the user asks what to enforce, look for evidence: corrections repeated in past sessions or reviews, fix commits that undo the same mistake, and "never" or "always" lines in `AGENTS.md`. Rank by how often each one happens and what it costs.

2. **Pick the strongest place that fits.** Stop at the first that works:
   1. **The API or type.** Change it so the wrong code cannot be written or does not compile.
   2. **A rule the linter already ships.** Search its rule list before you write one.
   3. **A custom lint rule**, when the mistake is visible in the syntax of one file. Use the linter the repo already runs. See [linters](references/linters.md).
   4. **A repo script**, when the rule compares files, such as docs against exports. Print the file and the fix, and exit 1.
   5. **An agent hook or permission rule**, when the rule is about an action, such as a command to block. It covers only that agent.

   If none fits, the rule is taste or judgment. Say so and leave it as prose. A lint rule that guesses gets disabled.

3. **Write it.** Use error severity, because warnings exit 0. Make the message name the replacement: it is the only instruction the next agent reads. Limit it by path or file name, such as `*.hot.ts`, so the name tells the reader which rules apply.

4. **Watch it fail.** Add one bad case and one good case as a rule test where the linter supports it. Then break the rule in a real file in scope, run the repo's own command, see it fail, and undo the change. A mistyped path or glob often passes in silence, so a clean run proves nothing.

5. **Clear the existing violations.** Fix them if the change is small and safe. Otherwise report the count and ask whether to fix them now or limit the rule to new paths. Do not lower the severity.

6. **Connect it.** Run it from the lint command the repo already uses, and confirm CI runs that command. Require a written reason for each suppression where the linter supports that.

7. **Delete the prose.** Remove the instruction that the check replaces.

Report the rule, where it runs, the failing output from step 4, the violations found, and the prose removed.
