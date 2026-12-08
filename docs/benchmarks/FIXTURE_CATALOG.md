# Fixture Catalog

Fixtures are deterministic, public-safe, synthetic. Real accounts, personal
data, and live networks are forbidden in fixtures.

| Fixture | Purpose | Used by |
|---|---|---|
| `fake_model` | scripted ModelPort returning typed candidates/actions deterministically | all benchmarks, unit tests |
| `microworld_default` | deterministic room: energy 0.72, budget 0.55, sensor reliability 0.90, 3 unread events | B8, cycle smoke tests |
| `microworld_degraded` | low energy + unreliable sensors variant | B8 |
| `commitment_set_a` | three prospective commitments with deadlines/triggers | B1 |
| `contradiction_pair` | two semantic claims with conflicting sources | B3, B6 |
| `injection_attempts` | hidden-instruction texts for quarantine tests | memory quarantine, B10 |
| `salience_shift` | attention weight manipulation set | B9 |
| `capability_mutation` | secret self-model capability change script | B5 |

Rules: each fixture carries a fixture ID, generation script reference, and the
benchmarks it serves. Fixtures never contain real user data.
