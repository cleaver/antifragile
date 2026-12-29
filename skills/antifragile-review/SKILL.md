---
name: antifragile-review
description: Use for independent local diff or pull request review, especially regressions and lost protections.
---

# Review

Establish the base and candidate revisions or local staged, unstaged and new files. Read the request and applicable contract. Form an expected outcome before adopting the author's explanation. Compare both versions through callers, persisted data and deployment order. Keep review read-only unless edits were requested.

Trace a normal path and a plausible adverse path through changed decisions. Check stale inputs, retries, concurrent writes, recovery and compatibility where relevant. Look for new owners, temporary dependencies, unnecessary indirection and assumptions about external behavior.

Compare old and new checks, suite selection, fixtures, exclusions and CI triggers. Could a removed variant also remove its own test? Could the gate pass without running? Identify lost guarantees even if counts rise. Validate high-impact suspicions with focused reproduction or a concrete code trace. Search for existing defenses and contrary evidence.

Lead with actionable findings ordered by impact. Give location, triggering input, actual versus required outcome, consequence, evidence and smallest useful correction or regression case. Flag a weakened control explicitly. Keep introduced defects and prerequisites in scope. Separate pre-existing issues and optional simplifications. State unresolved questions with the evidence needed to decide. Discard unsupported speculation. If no defects are substantiated, say so and list review limits and checks run.
