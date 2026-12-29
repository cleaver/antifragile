---
name: antifragile-formal
description: Use to decide whether formal methods are warranted, build a model or restore correspondence after production changes.
---

# Formal verification

Name a costly failure and the question ordinary tests leave open. Prefer properties over modeling for simple transformations. Consider a finite relational solver for structural constraints, TLA+ with TLC for interacting actions, or a proof assistant for an unbounded theorem worth the proof cost. Prefer an established project tool with reproducible diagnostics.

## Define the claim

1. Derive safety requirements from independent policy. For progress, specify what must eventually happen and justify fairness and environment assumptions. Distinguish legitimate termination from deadlock.
2. Enumerate actors, variables, initial states, legal actions, failures and recovery. Bound each dimension, justify reductions and list excluded behaviors. Start small enough to inspect, then expand around the risky interaction.
3. Map each production operation to guards, reads, writes and observable results. Split actions wherever another actor or crash can intervene. Justify atomic steps with actual transaction or synchronization guarantees. Model external effects separately.
4. Check the mapping in both directions. For TLC inspect Init, Next, configured properties and constraints. Require witnesses for critical transitions and risky combinations such as expiry during replacement. A missing action can make safety vacuous.

## Challenge and connect

Keep a good configuration and a variant removing one critical guard. Require a counterexample to the intended property through the expected action. A parse error, unrelated deadlock or unreachable mutant invalidates the experiment. If both pass, inspect reachability, property selection, bounds and assumptions.

Minimize a trace. Compare each step with production to distinguish a real defect, inaccurate abstraction and incorrect requirement. Turn feasible traces into public regression tests using controlled scheduling. Compare model outcomes to actual committed state and replies, including rejected operations. Correct modeling errors explicitly and rerun both configurations.

## Keep the result current

Pin tool versions, models, configurations and bounds. Provide one local and CI command with time limits, separate expected outcomes, fresh logs, state counts and failure traces. Reject missing configurations, unfinished searches and missing witnesses. Report bounded exploration separately from simulation, proof and implementation tests.

Track the last checked revision. On changes to mapped operations, schema, isolation, retries or assumptions, inspect the diff, update correspondence and controls, replay traces and rerun conformance. Withdraw stale claims until rechecked. Record remaining gaps and any scope reduction.
