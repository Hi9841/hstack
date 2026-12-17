# Global agent instructions

## Completion criteria

- Verify the finished work once with the relevant checks or tests for your change.
- Keep the final report short. List the changes made, the checks you ran, and any failures or unverified parts.
- Do not claim that a check passed unless you ran it.

## Boundaries

- Ask before destructive or irreversible actions, public contract changes, unrelated module edits, or commands with external side effects.
- Do not add agent co-authors to commits. Remove them if present.
- Do not edit `CHANGELOG.md` or auto-generated files unless the user asks for that edit.

## Writing

- Write direct, active prose with straight quotes and no em dashes.
- Apply the `unslop` skill to written output.
- Apply the `simplified-technical-english` skill only to technical documentation, manuals, and procedures.

## Tools and paths

- For JavaScript and TypeScript, use `pnpm` when `pnpm-lock.yaml` exists, otherwise use `bun`. Do not use `npm` or `yarn`.
- For Python, use `uv`.
- For shell search in large codebases, `tgrep` is installed if built-in search is slow.
- For mobile and Mac tests, use `revyl` unless session device rules override it.
- Master skills live in `~/Desktop/skills` and mirror to `~/.agents/skills`.
