# Identity and Continuity

## Persistent agent identity

Durable identity in canonical repo state (`cognition/identity/`). Survives
process restarts, model-provider changes, machine migrations, context resets,
software updates.

```yaml
agent_id: cognitionstate-alpha
identity_version: 1
```

## Runtime episode identity

Each activation gets its own `episode_id` with `previous_episode_id`,
`model_identity`, `bootstrap_commit`, `termination_state`. An episode must not
claim numerical identity with its predecessor; it may truthfully claim to be a
new runtime episode continuing the predecessor's recorded functional identity.

## Cognitive-cycle identity

Every perceive–reason–act iteration carries `cycle_id` + `episode_id` +
sequence number + timestamps.

## Continuity position

Implemented: functional and autobiographical continuity.
Not claimed: substrate continuity, uninterrupted phenomenal continuity, survival
of one subjective observer, resurrection after restart.

This distinction is enforced by canonical policy invariants in
`cognition/identity/agent_identity.yaml` and must survive all refactors.
