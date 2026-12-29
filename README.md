# Antifragile

These skills embrace the concept of [antifragility](https://en.wikipedia.org/wiki/Antifragility). Each successive time someone breaks your repository it should become harder to break. Think of muscles or any system that gets stronger in response to stress.

Approach: Make significant mistakes harder to repeat. Remove the opportunity first, enforce remaining constraints close to the state they protect and keep independent evidence that a defect would be detected. Spend verification effort in proportion to risk.

## Use

### Where to start

I'd recommend either of these approaches over adopting the whole collection as is.

- **Write your own skills.** Use these as a starting point. Think of a mistake you've had to correct more than once on your project. Borrow what helps and adapt it to the way you work.
- **Try one change.** Ask an agent to read [the entry point](skills/antifragile/SKILL.md) and apply it to a change you're already planning. See what it catches and what it adds to your workload. No installation required.

### Installation and invocation

To install the collection, copy all skill directories inside `skills/` as siblings under the target repository's `.agents/skills/`. Check for name collisions first. Start a fresh session and confirm discovery. Keep the siblings together for relative navigation.

Invoke `$antifragile` for routine engineering or select a workflow directly. For example, “Use $antifragile-review to check this diff for lost guarantees.” The other suffixes are architecture, patterns, verification, correct, formal and tdd. Each directory contains one SKILL.md. Shared priorities live in the entry point. No runtime scripts or upstream skills are required.

Use [antifragile-patterns](skills/antifragile-patterns/SKILL.md) to consult or maintain a project’s optional architecture catalogue. Each project chooses its entries, format and location. Antifragile supplies the workflow only.

[Design history](DESIGN.md) explains how this independent collection adapts poteto-mode. It keeps structural prevention and real evidence while dropping mandatory orchestration and principle reporting.

## Maintain

Keep commands, incident records, approved exceptions, pattern catalogues and model configurations in the adopting project. Put portable judgment in the narrowest existing workflow. Before adding a skill, show a distinct recurring trigger and an evaluation that existing guidance misses.

1. Add or revise a scenario in the [evaluation guide](evaluations/README.md). Preserve the old failure as a control.
2. Change the owning workflow. For a new one, match directory and metadata names, use a single plain description line, link from the router and update the required set in [the validator](evaluations/check.py).
3. Run `python3 evaluations/check.py` from the collection root. This checks file structure, the local metadata convention, routing and relative Markdown links only. Run the behavioral trials separately and record gaps.
4. At review, challenge each instruction against current tooling and a counterexample. Remove obsolete or duplicate advice once its risk disappears or a tested guarantee supersedes it. Retest adjacent decisions and call out any weaker protection.

Review upstream changes individually against these cases. There is no automatic sync.

## License

[MIT](LICENSE) © 2026 Cleaver Barnes.
