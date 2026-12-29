---
name: antifragile-tdd
description: Use for test-first features and focused regression fixes through observable public behavior.
---

# Test-driven development

Pick one caller, one meaningful input and one independently justified outcome. Start with the smallest public path that crosses the decision at risk.

1. **Red** — Run one test against the old behavior. Inspect the mismatch. Fix setup errors first. If it passes, revisit the trigger or find the existing guarantee. For a new interface, establish a callable skeleton so the assertion can fail meaningfully.
2. **Green** — Implement the smallest general rule satisfying that example. Rerun it and neighboring behavior. Keep the expectation fixed unless independent evidence changes the requirement.
3. **Refactor** — Simplify representation and remove duplication while green. Keep tests stable across equivalent implementations. Add the next distinguishing case, such as rejection with no write, in a separate cycle.

Use real persistence when transactions matter. Substitute only costly, unsafe or uncontrollable boundaries and check their contracts separately. Assert returned values, durable effects or externally required interactions. Avoid private call sequences and coverage targets as substitutes for behavior.

Run the relevant broader suite and report the observed failure and success. If red was never observed, label the evidence accordingly.
