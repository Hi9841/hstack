# Global agent instructions

## Completion criteria

- Use the smallest check that answers the current question. Run all required checks once when implementation is complete, or earlier if the next step depends on it.
- Keep the final report short. List the changes made, the checks you ran, and any failures or unverified parts.
- Do not claim that a check passed unless you ran it.

## Boundaries

- Ask before destructive or irreversible actions, public contract changes, unrelated module edits, or commands with external side effects unless the user already authorized that action.
- Do not add agent co-authors to commits. Remove them if present.
- Do not edit `CHANGELOG.md` or auto-generated files unless the user asks for that edit.

## Writing

- Write direct, active prose with straight quotes and no em dashes.
- Apply the `simplified-technical-english` skill only to technical documentation, manuals, and procedures.

## Hstack

- Apply `unslop` to every response and draft.
- Apply `principle-fix-root-causes` when debugging.
- Apply `principle-laziness-protocol` when writing or refactoring code.
- Apply `principle-prove-it-works` before you report completion.
- Use context-based skills within the requested scope. Start an on-request workflow only when the user asks for it by name, phrase, or clear equivalent. A mention or example alone does not count.
- Before reporting a performance claim, apply the checklist in `oploop/references/benchmark-checklist.md` under the installed skills folder. Run the full optimization loop only on request.

## Tools and paths

- For JavaScript and TypeScript, use `pnpm` when `pnpm-lock.yaml` exists, otherwise use `bun`. Do not use `npm` or `yarn`.
- For Python, use `uv`.
- For Rust, use [Forge](https://github.com/0xtlt/forge) for builds (`forge build`), code generation, and shared build caching.
- For shell search in large codebases, `tgrep` is installed if built-in search is slow.
- For mobile and Mac tests, use `revyl` unless session device rules override it.
