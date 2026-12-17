---
name: choose-stacks
description: Trigger this if the user says 'choose a stack' or asks which language or framework fits a project.
---

# Choose stacks

Make one recommendation. Start with the job and its constraints. Give each candidate the same test.

## Find what decides the choice

1. Read the product brief, manifests, deployment files, and decisions in the repo. Identify the main user action and where it must run.
2. Separate hard requirements from preferences. Check target platforms, offline use, data ownership, accessibility, distribution, team skills, and runtime cost where relevant.
3. Ask only about a missing fact that can change the choice. Otherwise state the assumption and proceed.

## Compare the smallest viable options

- Include the current stack if the project already has one. Estimate the cost of parallel operation, team education, data conversion, and rollback.
- For a new project, include a simple approach with no framework if it can do the job. Add a service or runtime only for a specific requirement.
- Eliminate options that fail a hard requirement. Compare the remaining options on the constraint that matters most. Check version support, licenses, and deployment limits against current primary sources.
- If evidence is missing, name the smallest experiment that can change the decision. For example, run the heaviest screen on the oldest supported device. Measure both candidates with the same data and build settings.

## Deliver the decision

Name the pick, the evidence, the main cost, and the condition that can favor the closest alternative. Label unverified claims.

For advice, stop here. For a requested implementation, verify the official setup command and use the repo's package manager. Prove the smallest real workflow on the target platform. For a full migration, use [Port-This](../port-this/SKILL.md).
