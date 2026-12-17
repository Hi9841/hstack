---
name: build-design-systems
description: Trigger this if the user says 'build a design system' or asks for shared UI components, tokens, or a component gallery.
---

# Build design systems

Start with a real screen. Finish with the same screen built from shared parts that people can inspect and test.

## Find the design rules

1. Read the product's design files, UI code, themes, accessibility rules, preview tools, and tests. Use the project's conventions. If the task covers one component or token, keep the change local.
2. Compare two real uses of the same pattern. List what stays fixed, what varies, and what only one screen needs. Capture the current states before edits. For a new product, use the first requested workflow.
3. Choose one representative path, such as a form with validation. Define the target states, input methods, supported sizes, and themes. Agree on any visible redesign before you apply it across the product.

## Build one working example

- **Tokens.** Reuse the current theme source. Name roles by purpose, such as `text.muted` or `surface.selected`. Map each role to a value per theme. Keep a type style together. Add a generator only when multiple consumers need one.
- **Components.** Share behavior and semantics. Use variants for meaningful differences and slots for content. Keep data access and navigation in the screen. Preserve native controls, focus order, keyboard input, and accessible names.
- **Gallery.** Use the production component with fixed data. Give each story a stable ID and a command or link that opens it directly. Reuse the product's preview tools. See [stack recipes](references/stack-recipes.md) for options.
- **Adoption.** Replace the original use and check the real screen. Try the second use before you expand the API. Keep a one-off layout in the screen.

## Prove the states

| Case | Check |
| --- | --- |
| Default and alternate themes | Text, icons, borders, and focus stay visible. |
| Empty, busy, failed, and complete | Users can identify the state and recover after an error. |
| Keyboard, pointer, and touch | Activation works once. Focus returns to the right control after dismissal. |
| Narrow width, long labels, zoom, and large text | Content stays readable and actions remain reachable. |
| Reduced motion | The final state needs no animation to appear. |

Use only applicable cases. Check interaction and accessibility with assertions. Screenshots alone cannot prove either.

For visual tests, fix the data, time, fonts, viewport, scale, and renderer. Capture twice. Verify a deliberate local change fails the comparison, restore it, and rerun. Inspect differences before you update any reference image. If captures vary, isolate the cause and report the unverified states.

## Expand and hand off

Cover the remaining requested components and screens. Add [guards](references/guards.md) for observed problems. Include them in the project check command. Keep old exceptions visible and prevent new ones.

Show how to open a story, use the component in a screen, and run the checks. List the states and platforms you verified, the unresolved gaps, and the next pattern to share.
