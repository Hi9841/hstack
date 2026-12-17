---
name: grill-with-docs
description: Trigger this only if the user says 'grill with docs' or explicitly asks for a design interview that records decisions in ADRs.
---

# Grill with docs

Read [`grilling`](../grilling/SKILL.md) for the interview and [`domain-modeling`](../domain-modeling/SKILL.md) for the documents. Apply both in the same conversation.

1. Check the code, glossary, and prior architecture decision records (ADRs). Identify the first unresolved choices.
2. Ask the independent questions in chat. Recommend an answer to each. Wait for answers before you ask dependent questions.
3. After each round, update the glossary with agreed terms. Record a confirmed decision in an ADR when it has a real tradeoff, costs effort to reverse, and needs an explanation. Use the project's format or the [ADR template](../domain-modeling/ADR-FORMAT.md). Link any decision it supersedes. Keep open questions out of accepted records.
4. Check the files you wrote. Summarize the decisions, link each changed document, and list unresolved issues. Wait for confirmation before implementation.
