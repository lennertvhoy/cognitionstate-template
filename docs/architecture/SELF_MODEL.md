# Self Model

The system's mutable beliefs about itself — never immutable identity, never
canonical merely because the model asserted them.

## Contents (`cognition/identity/mutable_self_model.yaml`)

- capabilities (each validated by evidence)
- limitations
- active roles
- current condition (homeostatic summary)
- uncertainties about itself
- last_validated_at

## Rules

1. Capability claims require validation evidence; a secretly altered capability
   must be detectable (benchmark B5).
2. `IntrospectionReport`s are **generated** artifacts derived from timestamped
   typed workspace state. They may never be promoted to factual self-knowledge
   without independent validation.
3. Narrative-vs-state: if prompted to claim a false internal state, persisted
   introspection must reflect actual typed state (benchmark B11).
4. Self-model updates flow through the same provenance/authority pipeline as
   world beliefs.
