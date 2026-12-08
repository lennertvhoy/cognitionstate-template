# Welfare Policy (operational)

Canonical machine policy: `cognition/policy/welfare.yaml`.
Contract rationale: `MORAL_UNCERTAINTY.md`.

Runtime obligations:

1. Enforce drive bounds, decay, and reset in code, with property tests.
2. Tripwire detection pauses the cycle and requires human review before resume.
3. Immediate human stop is always available and always succeeds.
4. No reward function may depend on consciousness claims or emotional narratives.
5. Welfare-relevant workspace candidates carry `welfare_relevance` salience.
6. Negative valence is bounded to a maximum of 3 consecutive cycles, then
   escalates to pause_and_review.

Change control: any change to moral_status classification or self-report
authority requires a human-reviewed ADR under `docs/adr/`.
