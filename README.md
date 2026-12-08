# CognitionState Template

A repo-native state template and deterministic Python reference runtime for studying **persistent, recurrent, self-modelling artificial cognitive architectures** with explicit truth boundaries, typed contracts, and testable functional indicators.

> **Epistemic boundary — No consciousness claim:** This repository investigates *functional* architectural mechanisms inspired by scientific theories of cognition (Global Workspace, Recurrent Processing, Higher-Order, Predictive Processing / Active Inference, Attention Schema, Integrated Information, and Embodied/Enactive frameworks). It does **not** claim to create, detect, or prove subjective experience, and forbids collapsing multidimensional indicators into a single "consciousness score". See [docs/architecture/OVERVIEW.md](docs/architecture/OVERVIEW.md) and [docs/ethics/MORAL_UNCERTAINTY.md](docs/ethics/MORAL_UNCERTAINTY.md).

## Why this exists

Most agent and cognitive-architecture prototypes mix long-lived identity, transient scratchpads, and unverified LLM prose into one opaque log. When something works—or goes off the rails—you cannot tell whether a real causal loop ran or whether a model merely generated plausible self-talk.

- **Plain-file truth boundaries (`cognitionstate doctor`):** Separates durable canonical state (`cognition/`) from git-ignored transient runtime state (`runtime/current/`). Untrusted model output is never auto-promoted to canonical truth.
- **Deterministic reference loop:** Ships a strict-typed hexagonal runtime (`domain/`, `ports/`, `application/`, `adapters/`, `observability/`) with a scripted `FakeModel`, `DeterministicClock`, and `MicroWorldState` so identical inputs yield bit-identical JSONL traces.
- **Corrigibility and policy invariants in code:** Enforces `moral_status.classification: unknown`, a `default_decision: deny` action gate, `may_resist_authorized_shutdown: false`, `may_merge_or_deploy: false`, bounded homeostatic drives (`[0.0, 1.0]`), and untrusted-percept quarantine via automated contract tests.

### How it fits the State template ecosystem

`cognitionstate-template` follows the same plain-file, human-owned design bet as the rest of the State ecosystem while targeting a distinct domain:

| Repository | Focus | Core state & mechanism |
|---|---|---|
| [ProjectState_Template](https://github.com/lennertvhoy/ProjectState_Template) | Software delivery | Outcome-first repo workflow and hooks keeping coding agents aligned with real product journeys. |
| [StudyState_Template](https://github.com/lennertvhoy/StudyState_Template) | Human learning | Repo-native study brain with FSRS-5 spaced repetition and evidence-graded exam readiness. |
| **cognitionstate-template** *(this repo)* | Cognitive-architecture research | Versioned canonical cognitive state (`cognition/`), bounded recurrent workspace loop, and safety/boundary tests. |
| [StatePort](https://lennertvhoy.github.io/StatePort-Site/) | Durable runtime | Local platform that compiles repo-native state into task-scoped context with approvals and receipts ([ADR-0001](docs/adr/0001-downstream-projectstate-stateport-compatibility.md)). |

## Quick start

**Prerequisites:** Python 3.12+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# 1. Validate canonical YAML schemas, policy invariants, and runtime boundaries
cognitionstate doctor
# or: python -m cognitionstate.cli doctor

# 2. Run 3 bounded deterministic cognitive cycles (writes traces to git-ignored runtime/current/)
cognitionstate run --cycles 3

# 3. Run tests, linter, and strict type checks
pytest
ruff check src tests
mypy src
```

`cognitionstate run --cycles 3` executes three perception-to-action cycles against the deterministic `MicroWorldState` and scripted `FakeModel`, writing redacted JSONL cycle traces and episodic entries under `runtime/current/` without mutating `cognition/`.

## How it works

Every cycle reads canonical state as read-only reference truth, quarantines untrusted percepts before attention competition, runs bounded recurrent integration passes, passes candidate actions through a default-deny permission gate, and logs traces only to transient runtime storage.

```mermaid
flowchart TD
    env["Environment (clock, micro-world, approved tools)"] --> perc["Perception & provenance gate (quarantine untrusted)"]
    canon["cognition/ (canonical YAML truth, read-only per cycle)"] -. schema & policy bounds .-> perc
    canon -. drives, goals, constitution .-> attn
    perc --> cand["Candidate processes (memory, goals, prediction, safety, self-model)"]
    cand --> attn["Attention competition (capacity limit + safety floor)"]
    attn --> gws["Global workspace broadcast frame"]
    gws --> recur["Recurrent integration loop (world, self, memory, goals)"]
    recur --> gate["Action selection & default-deny permission gate"]
    gate --> obs["Consequence observation & prediction error"]
    obs --> rt["runtime/current/ (git-ignored JSONL traces & episodic ledger)"]
    rt --x|"no auto-promotion"| canon
```

### Repository layout

| Path | Purpose |
|---|---|
| `cognition/` | Canonical cognitive state (`goals/`, `homeostasis/`, `identity/`, `memory/`, `policy/`, `world/`) validated against `cognition/schemas/cognitionstate.v1.schema.json`. |
| `runtime/` | Git-ignored transient workspace (`runtime/current/`, `runtime/checkpoints/`); only `.gitkeep` and `runtime/README.md` are tracked. |
| `src/cognitionstate/` | Strict-typed Python 3.12 package structured as hexagonal ports & adapters (`domain/`, `ports/`, `application/`, `adapters/`, `observability/`, `cli.py`). |
| `scripts/` | Thin Python entry-point wrappers for `doctor`, `run`, `checkpoint`, `replay`, and `benchmark`. |
| `tests/` | Unit, policy-contract, and deterministic integration test suites (`35` tests). |
| `docs/` | Architecture specs ([OVERVIEW.md](docs/architecture/OVERVIEW.md), [SOURCE_OF_TRUTH.md](docs/architecture/SOURCE_OF_TRUTH.md)), benchmark specs ([BENCHMARK_SPEC.md](docs/benchmarks/BENCHMARK_SPEC.md)), ethics policies ([MORAL_UNCERTAINTY.md](docs/ethics/MORAL_UNCERTAINTY.md)), research matrix ([INDICATOR_MATRIX.md](docs/research/INDICATOR_MATRIX.md)), and ADRs ([docs/adr/README.md](docs/adr/README.md)). |
| `AGENTS.md` | Template agent contract spelling out mandatory research framing and hard state boundaries. |

## Status and limits

**Verified today (v0.1.0):**
- `python -m cognitionstate.cli doctor` enforces canonical schema metadata, policy/corrigibility invariants, runtime isolation, and ports-only import boundaries.
- `cognitionstate run --cycles 1..16` executes bounded deterministic episodes using `FakeModel`, `DeterministicClock`, and `MicroWorldState`, emitting redacted traces to `runtime/current/traces/`.
- Automated verification passes cleanly: `35/35` tests in `pytest`, zero `ruff` findings, and zero `mypy --strict` errors across all `37` source modules.

**Known limits and unimplemented surfaces:**
- **Planned CLI stubs:** `cognitionstate checkpoint` and `cognitionstate replay` currently exit with code `2` (not yet implemented).
- **No live LLM adapter wired by default:** Model providers attach only through typed `ModelPort` protocols in `src/cognitionstate/ports/`; only the deterministic `FakeModel` ships in `adapters/`.
- **System-level observability only:** Any underlying model remains opaque; traces record typed workspace frames, decisions, and state deltas, never private chain-of-thought.
- **No consciousness claim or benchmark shortcut:** Passing functional indicator tests demonstrates architectural organization, not subjective experience. See [docs/research/LIMITATIONS.md](docs/research/LIMITATIONS.md) for the full non-goals list.

## Development and verification

```bash
# Matches .github/workflows/ci.yml (Python 3.12 & 3.13)
python -m cognitionstate.cli doctor
pytest
ruff check src tests
mypy src
```

Note: `AGENTS.md` defines the template's agent contract and read-order rules for contributors and coding agents; it is workflow documentation, not a runtime dependency of the Python package.

## License

MIT License — Copyright (c) 2026 Lennert Van Hoyweghen. See [LICENSE](LICENSE).
