---
name: antifragile
description: Use for engineering changes that should resist future mistakes, or to select a focused antifragile workflow.
---

# Antifragile

Start with one observable outcome and what must remain true. Inspect the real caller and existing controls. For a routine edit, make the smallest coherent change, exercise it through that caller and inspect the diff. Stop there if the risk is covered.

For significant mistakes, leave less for the next contributor to remember. Choose the first adequate, proportionate defense in this order.

1. Remove the hazardous path or duplicate owner.
2. Represent only valid states.
3. Use native language, compiler or database guarantees.
4. Detect violations with deterministic static checks.
5. Test observable consequences against independent evidence.
6. Record residual judgment where the decision is made.

Prefer conventional software for repeatable work. Use judgment to resolve intent and tradeoffs. Add independent layers only for meaningful residual risk. Show that a representative defect trips the chosen defense. Preserve existing protections and disclose any loss of assurance.

Before moving shared code or changing an interface, search for affected callers, tests and enforcement rules. Batch independent checks when their state is isolated. Use one watcher for long runs and inspect progress when it can change your next action.

Read only the relevant sibling when the task needs more depth.

- [Architecture](../antifragile-architecture/SKILL.md) for ownership or boundary changes
- [Patterns](../antifragile-patterns/SKILL.md) to consult, create or maintain a project catalogue
- [Verification](../antifragile-verification/SKILL.md) for evidence design or unreliable gates
- [Review](../antifragile-review/SKILL.md) for independent assessment
- [Correct](../antifragile-correct/SKILL.md) for a known failure
- [Formal](../antifragile-formal/SKILL.md) for interacting states or model drift
- [TDD](../antifragile-tdd/SKILL.md) for test-first implementation

Report what changed, what you observed and what remains uncertain.
