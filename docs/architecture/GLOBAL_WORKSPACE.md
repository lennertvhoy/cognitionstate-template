# Global Workspace

A small, capacity-limited frame (`WorkspaceFrame`) selected each cycle by the
attention kernel and broadcast to all integration modules.

## Candidates

`WorkspaceCandidate` records carry a kind (memory | prediction | goal | percept |
safety | self_state), a content reference, and salience factors: goal relevance,
urgency, novelty, uncertainty, welfare relevance. Candidate sources never write
the workspace directly.

## Selection policy

Versioned (`attention.v1`). Deterministic core over typed inputs so selection is
inspectable; model-estimated scores are inputs, never bypasses. Safety-relevant
candidates retain a minimum priority floor (benchmark B9).

## Broadcast consumers

World-model updater, self-model updater, memory retrieval, action planner,
language generation, prediction engine, metacognition, safety policy.

## Invariants

- Strict capacity (default 6), decay, persistence across cycles within an
  episode, global read access, controlled write access.
- Workspace content must causally influence retrieval, action selection, and
  self-report — verified by ablation benchmarks (B2).
- Recurrent mode must differ systematically from a matched single-pass control
  on tasks requiring revision (B3).
