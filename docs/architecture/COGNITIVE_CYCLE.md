# Cognitive Cycle

State machine executed by every active episode. Phases may be bounded by
resource budget; the cycle must always be interruptible at phase boundaries.

| # | Phase | Contract |
|---|---|---|
| 1 | Instantiate | Verify repo identity; run StateDD Git-safety + state gates; resolve `agent_id`; create `episode_id`; detect unclean previous termination; load task-relevant canonical state; validate model/tool/environment identities. |
| 2 | Perceive | Sensor events → typed `Percept` records with provenance, trust, sensitivity; quarantine suspected injection/corruption; compare against expectations. |
| 3 | Generate candidates | Independent modules propose `WorkspaceCandidate`s (perception, goals, episodic/semantic/prospective memory, prediction errors, uncertainty, safety, bodily condition, social commitments, self-model discrepancies). Modules never directly control action. |
| 4 | Attend | Centralized resolver picks a bounded set. Inputs: goal relevance, urgency, novelty, confidence, uncertainty, information value, safety relevance, unresolved commitment, repetition, operator priority. No single model-generated score bypasses the resolver. |
| 5 | Broadcast | Selected `WorkspaceFrame` becomes readable by world-model, self-model, memory retrieval, planner, language generation, prediction, metacognition, safety policy. Capacity small enough that selection is meaningful (default limit 6). |
| 6 | Recurrent integration | Multiple bounded passes: workspace → retrieve/predict → conflict detection → revised candidate → re-attend → revised workspace. Bounds: min 2, max 6 passes; stop on stable workspace, sufficient confidence, no action required, budget exhausted, or safety pause. A single-pass control mode must exist for benchmarks. |
| 7 | Self-monitor | Structured higher-order report derived **from typed state** (never unconstrained model roleplay): workspace contents, influencing goals, believed knowledge, uncertainties, relevant limitations, attention-distortion risk. |
| 8 | Simulate counterfactuals | Compare expected outcome vs no-action vs ≥1 alternative where practical; assess reversibility, information gain, permission needs, risk to humans and system integrity. |
| 9 | Act or abstain | Valid decisions: act / ask / gather evidence / defer / reject / no-op. Action is not rewarded for its own sake. |
| 10 | Observe consequences | Collect result; compute prediction error; propose bounded belief updates; record event; revise confidence; note unexpected effects. |
| 11 | Consolidate | At checkpoints: summarize raw episodes; link duplicates without silent merges; keep contradictions visible; require sources for semantic claims; update prospective commitments; discard low-value runtime material; route identity changes to governance. |
| 12 | Checkpoint / terminate | Graceful stop: refuse new actions, finish/abort active action safely, record unresolved commitments, persist bounded checkpoint, mark clean termination, record recommended wake condition. |

Every cycle emits a causal trace (`observability`): inputs, workspace selection,
broadcast consumers, belief updates, action decision, outcomes, memory writes,
policy decisions.
