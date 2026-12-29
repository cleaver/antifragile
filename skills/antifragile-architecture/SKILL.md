---
name: antifragile-architecture
description: Use when defining domain state, changing module ownership, isolating temporary code or enforcing dependency rules.
---

# Architecture

For a design decision, scan the project’s pattern index if present. Open only relevant entries and check their assumptions against the current problem.

Trace one command from input to durable effects and recovery. Before implementing operations, sketch each fact's authoritative owner, valid values, readers and allowed writers. Mark derived views and how they become fresh. Resolve competing sources of truth first.

For stateful work, write the allowed transitions with preconditions, actor, effect, commit point and failure outcome. Include retries, concurrent writers and interruption between effects. Replace interacting flags with explicit states. Bind decisions to immutable inputs. Put shared write conditions at the storage boundary where every writer encounters them.

Draw allowed calls. Keep decisions in the domain, translate at transport edges and isolate external effects behind the smallest useful interface. Let temporary importers call stable APIs. List what gets deleted together and test whether the permanent code builds without it where feasible. Deliver one reversible caller path at a time. Avoid extension points without a second use or concrete replacement need.

## When a boundary keeps leaking

Try visibility, package dependencies and existing linters first. Build a checker only for a consequential repeatable rule they miss.

1. Define forbidden edges by caller, target and phase. Include indirect access through privileged entry points. Keep exemptions narrow, owned and expiring.
2. Inspect resolved dependencies using compiler events or semantic graphs. Use syntax trees for syntactic restrictions. Document blind spots such as dynamic dispatch.
3. Report location, edge, rule and permitted API. Fail on incomplete compilation, absent inputs or a disabled collector. Include a known observed edge to distinguish silence from success.
4. Exercise a legal project and illegal examples including aliases and a bypass via an adapter. Assert the specific diagnostic on clean and repeated runs. Run the same command locally and in CI under relevant build profiles.

Retire temporary rules with their subsystem after verifying removal. Use [Patterns](../antifragile-patterns/SKILL.md) when recording or revising a reusable solution.
