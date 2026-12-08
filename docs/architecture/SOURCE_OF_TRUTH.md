# Source of Truth

Four state classes with executable boundaries.

## Canonical governance truth

Authoritative project and policy governance: `AGENTS.md`, canonical policy
files under `cognition/policy/`, and accepted Architecture Decision Records
under `docs/adr/`.

## Canonical cognitive truth

Durable cognitive state under `cognition/`: identity commitments, persistent
goals, autobiographical episodes, source-backed semantic memories, procedures,
mutable self-beliefs, relationship records, permission policies, welfare policy.
Mutated only by typed application logic; identity changes additionally require
ADR + human-governed review.

## Runtime-only state

`runtime/current/` (git-ignored): workspace contents, candidate thoughts,
speculative predictions, unvalidated self-reports, temporary attention scores,
model chain-of-thought, intermediate action proposals. **Model output never
promotes runtime state to canonical state by itself.**

## Generated state

Disposable, reproducible: memory indexes, embeddings, SQLite caches, retrieval
rankings, metric summaries. A vector database or SQLite must never be the sole
source of autobiographical truth.

## Evidence state

Cycle traces and benchmark artifacts prove a computation occurred. They cannot
prove an experience occurred.

## Layered memory analogy

```
runtime workspace        = working memory            (seconds)
append-only event log    = hippocampal encoding      (minutes–hours)
consolidation process    = sleep-like integration
cognition/ canonical     = durable autobiographical memory
Git commits              = accepted developmental checkpoints
evidence packs           = externally auditable lab records
```

Git is the durable autobiography, not moment-to-moment consciousness. Cognitive
cycles are not committed individually.
