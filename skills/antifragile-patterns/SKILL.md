---
name: antifragile-patterns
description: Use when consulting a project architecture catalogue, deciding whether to capture a recurring solution, or updating, consolidating and retiring pattern entries.
---

# Project patterns

The project owns its patterns, examples, conventions and catalogue location. Treat entries as optional design guidance. Keep enforceable constraints in the project’s code or checks.

## Consult

For an architectural decision or recurring failure, look for an index in project instructions or design documentation. Skip this search for routine edits. Scan by symptom and open only plausible matches. If there is no catalogue, proceed from the domain and existing safeguards.

Check the entry’s assumptions against the current language, framework, ownership and failure mode. Explain which condition makes it fit or rules it out. Apply only what the problem needs. Require evidence from independent uses before extracting a shared abstraction.

## Capture

When documenting a solution, start with a real defect or review finding that could recur. Confirm the remedy works and an independent safeguard detects the failure. If evidence is missing, keep the issue open for verification. Distinguish a review finding from an observed incident.

Search for the same underlying cause under other names. Extend the closest applicable entry. For the first qualifying entry, follow local documentation conventions and add a short symptom-based index link. A single document can hold both.

Adapt this outline to the project.

- **Symptom** — What would a developer notice? Link the original evidence.
- **Cause and scope** — Which conditions permit the failure?
- **Remedy** — What decision prevents recurrence? Link a working local example.
- **Enforcement** — Which independent check catches a representative defect? Give the expected diagnostic or outcome.
- **Limits** — What does the remedy cost? Give a concrete case where another approach fits better.

## Maintain

When the implementation, framework or safeguard changes, revisit affected entries. Check links, examples and assumptions. Merge duplicates while preserving distinct applicability limits and evidence. Retire obsolete guidance and repair incoming references. Evaluate removal of any safeguard separately against the remaining risk.

Verify that the symptom still leads to the intended entry and the cited check still detects the defect. Report what you verified and any gaps.
