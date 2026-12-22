---
name: prepare-repositories
description: Trigger this only if the user says 'prepare this repo for agents' or explicitly asks for an agent readiness review.
---

# Prepare repositories for coding agents

Use one real maintenance task to test the repository. Can an agent start at the root, find the code it should change, and prove that the change meets the requirement without help from the maintainer?

## Workflow

1. **Choose the task.** Use the requested change, a recent fix, or a repeated review finding. State the expected behavior and select the affected package. For an audit, inspect and report without editing. For a preparation request, fix the highest-impact gap within scope. Report blockers as soon as you find them.
2. **Trace the path before editing.** Read the applicable repository instructions. Follow the project's own terms from the entry point to the implementation, a nearby example, and the check that proves the behavior. Identify the public boundary and any external effects. Run the focused check if safe. Record the working directory, command, and result. Distinguish a missing prerequisite from a failing check.
3. **Find where the path breaks.** Compare the code, guidance, and checks for the same requirement. Can an agent find two conflicting examples? Does a rule exist only in review comments? Can the documented command pass while skipping the affected package? Cite the file, command output, or review finding behind each gap. Rank gaps by the consequence of a wrong change and how often the problem recurs.
4. **Fix the cause.** Change only the parts that need to agree. Choose the smallest repair that would have prevented the observed mistake. Prefer one that makes the mistake impossible or makes a command fail over one the agent has to remember. Try them in this order:
   - **Code:** Make the intended example easy to find and copy. Use domain names, explicit inputs and errors, public module boundaries, or controllable clocks and services where they remove a specific ambiguity. Prefer the existing stack. Justify a new dependency against its maintenance and security costs.
   - **Checks:** Match the check to the failure. Use formatting or lint for mechanical rules, type or import checks for invalid states or module boundaries, and behavior tests for outcomes. Use existing repository commands locally and in CI. If hooks exist, use the fast subset there. Avoid unrelated cleanup and global rule changes for a local defect. To turn a rule into a failing check, follow [enforce-rules](../enforce-rules/SKILL.md).
   - **Guidance:** Use this only for what code and checks cannot carry. Put the essential start point, required checks, and pointers in `AGENTS.md`. Keep domain terms, architecture maps, and reasons for exceptions with their owner. Put a repeated procedure in a scoped skill. Link to the source rather than copying it. Preserve the project's contribution policy.
5. **Repeat the task from the root.** Follow only the instructions and links available to the next agent. Run the narrow check and the required repository checks. For a new guardrail, use an isolated or disposable case to show that the original mistake fails and the valid case passes. Confirm CI invokes the intended check; distinguish configuration inspection from an actual CI run.

Finish with a handoff: the task sampled, the path to its owner, the blocker found or ruled out, the change made or proposed, and the exact check results. Name any untested area or remaining prerequisite. A successful sample supports a claim about that path, not the whole repository.
