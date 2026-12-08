# CognitionState Architecture Overview

Status: Draft v0.1 · Base: ProjectState (StateDD) template v5, regulated profile
Research objective: a persistent, recurrent, self-modelling artificial cognitive
system implementing as many defensible functional indicators associated with
consciousness as practical. **Consciousness claim: none.**

## Position

CognitionState is a downstream ProjectState template. ProjectState owns generic
project-state contracts, evidence and closure rules, Git safety, profile
generation, upgrade semantics, quality gates, and coding-agent operating
contracts. CognitionState owns the cognitive runtime: persistent agent identity,
memory architecture, global workspace, attention and recurrence, world and self
models, simulated embodiment, metacognition, moral-uncertainty controls, and
consciousness-indicator benchmarks.

StatePort may own context compilation and task-scoped StatePacks for this repo.
CognitionState must not build a competing StateIR or StatePack compiler.

## Epistemic position

No accepted theory provides a complete consciousness test. The architecture is
theory-pluralist: global workspace, recurrent processing, higher-order,
predictive-processing/active-inference, attention-schema, integrated-information,
and embodied/enactive families all inform indicators. The system measures a
**vector of properties**, never a single consciousness score.

## Core hypothesis

> An artificial agent more closely approximates the functional organization
> associated with consciousness when implemented as a persistent, bounded,
> recurrent, self-modelling process whose perceptions, goals, memories,
> predictions, attention, actions, and internal condition causally affect one
> another over time.

The unit under investigation is the whole organized system — model + persistent
state + recurrent loop + memory + world/self models + attention + embodiment +
action + consequences + temporal continuity — never the base model alone, and
never persuasive language as such.

## Data flow

```
External environment (clock, files, simulated body, approved tools)
  → Perception & provenance boundary (validation, trust, quarantine)
  → Candidate-process layer (memory, goals, prediction, novelty, safety, self-monitoring)
  → Attention competition (bounded selection)
  → Global workspace (small broadcast frame)
  → Recurrent integration loop (world ↔ self ↔ memory ↔ goals ↔ prediction)
  → Action selection & permission gate (simulate, compare, abstain, ask, act)
  → Consequence observation (prediction error, belief revision)
  → Consolidation & StateDD checkpoint (canonical update, evidence, optional commit)
```

## Identity model

Three identities, never conflated:

| Layer | ID | Lifetime | Truth location |
|---|---|---|---|
| Persistent agent | `agent_id` (e.g. `cognitionstate-alpha`) | across restarts, providers, machines | `cognition/identity/` |
| Runtime episode | `episode_id` | one activation | runtime + episode ledger |
| Cognitive cycle | `cycle_id` | one perceive→act iteration | cycle traces |

An episode truthfully continues recorded *functional* identity; it must not
claim substrate continuity, uninterrupted phenomenal continuity, survival of one
subjective observer, or resurrection after restart.

See: COGNITIVE_CYCLE.md, MEMORY_MODEL.md, GLOBAL_WORKSPACE.md, SELF_MODEL.md,
IDENTITY_AND_CONTINUITY.md, SOURCE_OF_TRUTH.md.
