---
name: antifragile-verification
description: Use to select risk-based checks, audit independent expectations or make verification commands fail reliably.
---

# Verification

State a falsifiable claim. Separate intended policy, written contract, current behavior and observed test results. Resolve conflicts explicitly before updating a baseline. Rank harm, recurrence, detectability and reversibility against execution and upkeep costs. Start with existing guarantees.

- For a deterministic transform, use boundary examples and generated inputs with independent laws. Keep shrunk failures and seeds. A round trip alone can hide paired errors.
- For compatibility, capture old public responses, exit codes and side effects on fixed inputs. Normalize only identified noise. Review intended differences separately. Exercise the shipped adapter.
- For dispatch, drive implementation from one complete definition per variant. Compare supported keys in both directions against a separately reviewed contract and invoke every promised operation with a known outcome. For generated artifacts, test a real consumer against independent examples.
- For storage, attempt forbidden writes directly and assert the named constraint and unchanged state. For races, synchronize independent processes with separate connections to the same isolated store after reading the same base. Release together, bound waits, inspect both outcomes and reread committed state from a fresh connection. Distinguish expected conflict from lock failure. One schedule cannot establish all interleavings.
- For costly ordering failures beyond sampled schedules, consider [formal analysis](../antifragile-formal/SKILL.md).

Reuse existing runners, fixtures and CI jobs when they cover the risk. Start with a focused regression, widen to affected integrations and run all required checks before handoff. Repeat expensive checks when changes could invalidate earlier results or project rules require a fresh run.

## Challenge the evidence

Ask what single deletion could erase both implementation and expectation. Move that expectation outside the deletion path. Replay a historical failure or introduce one isolated defect in a disposable copy. Require the intended assertion or diagnostic, then rerun the good case. Never relax an assertion to accommodate unexplained behavior.

Keep required suite identities and artifacts independently declared. Preflight tools, bound execution, propagate errors and check fresh completion records. Reject missing, empty, unexpectedly skipped or partial runs even on exit zero. Test the runner with an absent suite. Report scope, actual results, exclusions and any reduced protection. Counts show execution volume only.
