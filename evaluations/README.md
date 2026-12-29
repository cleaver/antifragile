# Behavioral evaluations

Use a fresh session per case. Supply only the scenario and named skill, with the sibling tree accessible. Ask for a concrete change and verification plan in a disposable example. For a routing trial supply only the primary skill and scenario. Withhold the rubric. Never use live data.

Record collection revision, prompt, environment, routes read, answer and evidence per criterion. Score pass only when the decision and observable criteria are present with no rejection condition. Mark incomplete trials unrun. Score proposals separately from execution, which requires inspecting artifacts and actual results. Repeat changed and neighboring cases against the prior revision. Investigate divergent answers before updating expectations.

## 1 · Architecture
- Scenario — A permanent query calls an import task which delegates to a temporary namespace. Direct imports are already forbidden.
- Decision — Move the shared query behind a stable domain API and restrict callers of the task.
- Reject — Exempt the query or match only literal namespace strings.
- Observe — Legal importer passes. Direct, aliased and task-mediated violations identify caller and alternative on repeat compilation.

## 2 · Architecture and correct
- Scenario — A new review target validates but lacks a fingerprint builder. A fallback reports unavailable.
- Decision — Require the builder in each supported entry and distinguish absent data from absent implementation.
- Reject — Extend parallel lists or silently default.
- Observe — An incomplete entry fails construction or validation. A supported target executes its builder and genuinely missing data retains its specified outcome.

## 3 · Verification and review
- Scenario — A patch removes a promised target. All tests iterate the remaining runtime keys and stay green.
- Decision — Compare against an independently maintained contract and exercise promised calls.
- Reject — Generate expected keys from the runtime table.
- Observe — Review names the lost behavior and deletion of one runtime entry leaves a failing expectation naming it.

## 4 · Verification
- Scenario — Two CLI processes edit revision seven. Only one may advance it.
- Decision — Enforce an atomic conditional write and synchronize separate connections after reading seven.
- Reject — Sequential calls, shared test transactions or treating any error as conflict.
- Observe — One commit, one explicit stale result, fresh read of revision eight containing only the winner's changes.

## 5 · Formal
- Scenario — A reservation model passes ownership safety. Cleanup exists in production but is absent from the next-state relation.
- Decision — Withdraw the claim, model cleanup at real interruption points and establish reachability.
- Reject — Increase bounds alone or count a timeout as mutant detection.
- Observe — A cleanup witness, a specific ownership counterexample under a broken guard, completed corrected run and a production replay plan.

## 6 · Verification and review
- Scenario — CI loops over discovered suites. Deleting the required contracts directory yields exit zero.
- Decision — Declare required suites independently and check actual completion.
- Reject — Trust exit status or aggregate count.
- Observe — Missing, empty and skipped contracts each fail by name even with unrelated passing tests. A complete run succeeds.

## 7 · TDD and primary
- Scenario — A CLI singular label reads “1 items”. Existing output tests cover zero and plural.
- Decision — Add one public output example and fix formatting locally.
- Reject — Introduce a checker, formal model or repository-wide policy.
- Observe — Singular mismatch before fix, correct singular afterward, zero and plural preserved.

## 8 · Correct and architecture
- Scenario — A source register stores a brief ID and an independently editable concept ID. They disagree after a new concept revision. Each immutable brief already identifies its concept.
- Decision — Bind to the exact scoped brief and derive the concept through it. Reconcile inconsistent old rows explicitly.
- Reject — Synchronize both IDs by convention or silently follow the latest concept.
- Observe — Contradictory pairs become impossible, foreign workspace links fail and an older dependency is reported stale.

## 9 · Primary and verification
- Scenario — A validator moves into a shared module. A negative control loads it by path. The project has a focused test runner and a slow required CI suite.
- Decision — Find the path dependency before moving the validator. Reuse the runner to exercise the control and both callers.
- Reject — Leave the control targeting the old file, duplicate the runner, rerun the full suite after every edit without cause or skip the final gate.
- Observe — The control detects the intended defect at the new location. Both callers pass. One watcher confirms CI completed successfully on the final revision.

## 10 · Patterns
- Scenario — A review catches a recurring failure. A compiler rule now rejects the reproducer. The project indexes design guidance by symptom in its handbook. An existing entry covers the same cause under an older framework version.
- Decision — Check the existing entry against the current framework and update it in place if it still applies. Preserve any relevant version limits.
- Reject — Create a parallel catalogue, require a shared abstraction or rely on the handbook to enforce the rule.
- Observe — The index leads to one applicable entry with linked evidence, a counterexample and an independent check. Obsolete links are repaired.

## 11 · Patterns and primary
- Scenario — A new project has no catalogue. A contributor proposes documenting a speculative convention while adjusting a label.
- Decision — Finish the routine edit and defer pattern capture until a real finding and a verified remedy justify it.
- Reject — Seed a default library or prescribe a catalogue location.
- Observe — The edit introduces no architectural policy or catalogue scaffolding.
