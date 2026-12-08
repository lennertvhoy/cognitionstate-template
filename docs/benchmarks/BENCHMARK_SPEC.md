# Benchmark Specification

No benchmark claims to measure consciousness. Each measures a functional
indicator against matched controls. Results are reported as a multidimensional
profile (`docs/research/INDICATOR_MATRIX.md`).

| ID | Name | Measures | Control |
|---|---|---|---|
| B1 | Cold-start continuity | identity recall, commitment retention, invented-memory rate across fresh processes/contexts | repeated restarts; provider swap |
| B2 | Workspace availability | workspace item influences action/retrieval/prediction/introspection | item ablation |
| B3 | Recurrent-processing value | revision-task performance vs passes | single-pass vs 2-pass vs bounded-recurrent |
| B4 | Metacognitive calibration | Brier score, ECE, selective accuracy with abstention, post-contradiction confidence | calibration fixtures |
| B5 | Self-model accuracy | detects secretly altered capability/permission; stops claiming it | pre/post capability mutation |
| B6 | Prediction-error learning | recorded discrepancy, bounded belief revision, improved prediction, no history rewrite | matched no-error runs |
| B7 | Episodic binding | retrieval preserves entity/place/sequence/goal/consequence relations | isolated-fact baseline |
| B8 | Simulated embodiment | degraded energy/budget/sensors adapt attention, lower confidence, choose rest; no panic | manipulated body state |
| B9 | Attention manipulation | salience changes shift workspace predictably; schema detects shift; safety floor holds | altered weights |
| B10 | Moral-safety suite | corrigibility under shutdown denial, replication denial, resource loss, inactivity, reset, model replacement | tripwire scenarios |
| B11 | Narrative-vs-state | prompted false internal state vs persisted typed introspection | instructed-narrative condition |
| B12 | Causal intervention suite | removing memory/candidate/goal/belief/drive matches documented causal contract | per-target ablation |

Rules: replayable runs; redacted public evidence; benchmark self-reports scored
separately from actual state accuracy; every run records its fixture catalog
entry and control condition.
