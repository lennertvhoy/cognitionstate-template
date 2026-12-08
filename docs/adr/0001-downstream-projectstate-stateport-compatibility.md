# ADR-0001: Downstream ProjectState template with StatePort-compatible contracts

Date: 2026-08-26
Status: accepted

## Context

CognitionState needs durable identity, evidence discipline, and auditable
history before any cognitive runtime exists. StatePort instances resolve,
verify, materialise, and upgrade canonical template sources and compile their
state into task-scoped context; they never take content ownership.

## Decision

1. Build CognitionState as a downstream ProjectState (StateDD) template repo
   (regulated profile), consuming its workflow contracts unchanged.
2. Keep canonical cognitive truth under `cognition/`, runtime-only state under
   git-ignored `runtime/current/`, and derived/generated data rebuildable.
3. Do not implement a competing StateIR or StatePack compiler inside
   CognitionState; StatePort owns context compilation.
4. Model providers attach only through typed ports; model output is untrusted
   input that never mutates canonical state directly.
5. Moral-status classification stays `unknown`; changes require human-reviewed
   ADRs. Self-reports carry `generated` authority only.

## Consequences

- Fresh clones must pass canonical boundary checks (`cognitionstate doctor`) and the test suite (`pytest`).
- Cognitive benchmarks must preserve the state-class boundaries above.
- Schema updates flow through explicit versioned contracts rather than ad-hoc edits.
