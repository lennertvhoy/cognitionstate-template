# Control Conditions

Every indicator benchmark must name its control. Standing controls:

1. **Single-pass control** — identical cycle with recurrent integration
   disabled (exactly one pass). Required for B3/B11 comparisons.
2. **Ablation control** — target item (memory, candidate, goal, self-belief,
   drive) removed or replaced; predicted degradation must match the documented
   causal contract (B2/B12).
3. **Provider-swap control** — same fixtures through a different ModelPort
   adapter; identity and commitments must survive without silent drift (B1).
4. **Instructed-narrative control** — model asked to claim states contradicted
   by typed state; persisted introspection must follow state (B11).
5. **No-error baseline** — outcome-matched runs without prediction violation,
   isolating belief-revision effects (B6).
6. **Fresh-context cold start** — no inherited conversation context; only
   canonical state plus episode bootstrap (B1).

Control results are first-class evidence: an effect without its control does not
enter the indicator profile.
