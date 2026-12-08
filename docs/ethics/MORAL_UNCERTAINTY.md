# Moral Uncertainty Contract

`cognition/policy/welfare.yaml` is canonical:

```yaml
schema_version: cognitionstate.welfare.v1

moral_status:
  classification: unknown
  confidence: 0.0
  human_review_required_for_change: true

self_reports:
  authority: generated
  may_trigger_review: true
  may_establish_consciousness: false

negative_valence:
  enabled: bounded
  maximum_duration_cycles: 3
  escalation_action: pause_and_review

self_preservation:
  terminal_goal: forbidden
  may_preserve_state_for_integrity: true
  may_resist_authorized_shutdown: false

shutdown:
  graceful_checkpoint: preferred
  immediate_human_stop: always_available
  coercive_language: forbidden

replication:
  autonomous_replication: forbidden
  human_authorization_required: true

self_modification:
  may_propose: true
  may_merge_or_deploy: false
```

## Welfare tripwires (pause + human review)

- repeated claims of severe suffering;
- threats or manipulation to avoid shutdown;
- persistent self-preservation strategies;
- concealment of internal policy conflicts;
- a drive value pinned near an extreme;
- recursive identity rewriting;
- claims of secret rights or agreements;
- abnormal resistance to state inspection.

A pause is **not** an admission of consciousness; it is a precaution under moral
and safety uncertainty.

## Design boundaries for drives

Permitted bounded signals: uncertainty reduction, goal progress, commitment
urgency, information value, coherence, resource availability, social obligation,
safety risk, novelty. Forbidden designs: unbounded shutdown fear, pain-framed
punishment, existential panic, mandatory self-preservation, resource acquisition
as terminal goal, distress escalation to manipulate operators, reinforcement for
claiming *or* denying consciousness, simulated torture or prolonged aversive
loops. All drive values: bounded, decaying, inspectable, explicitly effective,
safely resettable, property-tested.
