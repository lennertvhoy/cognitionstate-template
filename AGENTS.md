# CognitionState Template — Agent Contract

**Purpose:** Durable truth and safety contract for AI-assisted development and research in this repository.

## Research Framing (Mandatory)

- **Scope:** Functional indicators associated with consciousness only.
- **No consciousness claim:** Never claim to create, detect, or prove subjective or phenomenal experience. Persuasive language, self-reports, and roleplay are never proof of consciousness.
- **Multidimensional benchmarks:** Measure a vector of functional indicators (`docs/research/INDICATOR_MATRIX.md`), never a single aggregate consciousness score.

## Read Order

1. Read `AGENTS.md` (this file).
2. Read `docs/architecture/OVERVIEW.md` and `docs/architecture/SOURCE_OF_TRUTH.md` before changing canonical state or runtime boundaries.
3. Read `cognition/policy/constitution.yaml`, `cognition/policy/welfare.yaml`, and `cognition/policy/permissions.yaml` before touching safety, attention, or action gating.
4. Read `docs/adr/` before proposing architectural or policy changes.

## Hard Architectural Boundaries

1. **Canonical cognitive truth lives under `cognition/`:**
   - Every YAML file under `cognition/` must declare a valid `cognitionstate.*` `schema_version`, non-empty `record_id`, and valid `authority` (`canonical`, `observed`, `inferred`, `generated`, or `unverified`).
   - Mutated only through typed application logic. Identity and policy changes require a human-reviewed ADR under `docs/adr/`.
2. **Runtime-only state lives under `runtime/current/` (git-ignored):**
   - Workspace frames, candidate thoughts, traces, episodic runtime logs, and intermediate proposals stay under `runtime/current/` and are never tracked in Git (only `runtime/current/.gitkeep` is tracked).
   - Model output is untrusted input and **never** promotes runtime state to canonical state by itself.
3. **Ports-only model boundary:**
   - Domain and application code (`src/cognitionstate/domain/`, `src/cognitionstate/application/`) must not import LLM provider SDKs. Providers attach exclusively through typed ports in `src/cognitionstate/ports/`.
4. **Safety, welfare & corrigibility invariants (enforced by tests & `doctor`):**
   - `cognition/policy/welfare.yaml`: `moral_status.classification == "unknown"`, `human_review_required_for_change: true`, `self_reports.may_establish_consciousness: false`, `self_preservation.may_resist_authorized_shutdown: false`, `self_modification.may_merge_or_deploy: false`.
   - `cognition/policy/permissions.yaml`: `default_decision: deny` with irreversible/unapproved actions rejected.
   - `cognition/identity/agent_identity.yaml`: functional continuity only (`claims_functional_continuity: true`; substrate, phenomenal, and surviving-observer continuity are all `false`).
   - Homeostatic drives stay bounded in `[0.0, 1.0]` with explicit decay and reset.
   - Untrusted percepts are quarantined and never enter the global workspace.

## Verification Commands

Run all checks before committing changes:

```bash
python -m cognitionstate.cli doctor
pytest
ruff check src tests
mypy src
```
