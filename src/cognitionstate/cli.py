"""CognitionState CLI.

``doctor`` executes the runtime/canonical boundary checks from
docs/architecture/SOURCE_OF_TRUTH.md. ``run`` executes bounded deterministic
cycles with the fake-model + micro-world adapters and writes redacted traces
under ``runtime/current/`` (git-ignored, never canonical).
"""

from __future__ import annotations

import asyncio
from pathlib import Path

import typer

from cognitionstate.adapters.clock import DeterministicClock
from cognitionstate.adapters.models.fake_model import FakeModel
from cognitionstate.adapters.simulated_world.adapters import (
    MicroWorldActor,
    MicroWorldSensor,
    RuntimeMemoryStore,
)
from cognitionstate.adapters.simulated_world.microworld import MicroWorldState
from cognitionstate.application.boundaries import run_all_boundary_checks
from cognitionstate.application.cognitive_cycle import CognitiveCycle, CycleServices
from cognitionstate.observability.cycle_trace import CycleTraceWriter

app = typer.Typer(help="CognitionState runtime control (no consciousness claim).")


def _report(problems: list[str], repo_root: Path) -> None:
    if problems:
        for problem in problems:
            typer.echo(f"BOUNDARY VIOLATION: {problem}")
        typer.echo(f"boundary checks FAILED ({len(problems)} problem(s)) in {repo_root}")
    else:
        typer.echo(f"boundary checks PASSED in {repo_root}")


@app.command()
def doctor(repo_root: Path = Path(".")) -> None:
    """Validate canonical state and runtime boundaries; exit nonzero on violations."""
    problems = run_all_boundary_checks(repo_root.resolve())
    _report(problems, repo_root.resolve())
    raise typer.Exit(code=1 if problems else 0)


@app.command()
def run(
    cycles: int = 1,
    repo_root: Path = Path("."),
) -> None:
    """Run a bounded number of deterministic cycles with scripted adapters."""
    root = repo_root.resolve()
    if not 1 <= cycles <= 16:
        typer.echo("cycles must be between 1 and 16")
        raise typer.Exit(code=2)
    problems = run_all_boundary_checks(root)
    if problems:
        _report(problems, root)
        raise typer.Exit(code=1)

    clock = DeterministicClock()
    world = MicroWorldState()
    model = FakeModel(script=["microworld-state"])
    sensor = MicroWorldSensor(world, clock)
    actor = MicroWorldActor(world)
    memory = RuntimeMemoryStore(root / "runtime" / "current" / "memory" / "episodic.jsonl")
    cycle = CognitiveCycle(
        repo_root=root,
        model=model,
        sensors=sensor,
        clock=clock,
        services=CycleServices(action=actor, memory=memory),
    )
    outcomes = asyncio.run(cycle.run_episode(cycles=cycles))
    writer = CycleTraceWriter(root / "runtime" / "current" / "traces")
    for outcome in outcomes:
        path = writer.append(outcome.trace)
        typer.echo(
            f"{outcome.trace.cycle_id}: decision={outcome.decision.decision} "
            f"passes={outcome.trace.recurrent_passes} "
            f"selected={len(outcome.frame.selected_candidates)} trace={path.name}"
        )
    typer.echo(f"episode {outcomes[0].episode.episode_id} completed cleanly ({cycles} cycle(s))")


@app.command()
def checkpoint() -> None:
    """Persist a bounded final checkpoint and mark clean termination."""
    typer.echo("not implemented until BL-CGS-003 lands")
    raise typer.Exit(code=2)


@app.command()
def replay(trace: Path) -> None:
    """Replay a recorded episode deterministically from its trace."""
    typer.echo("not implemented: replay harness is scheduled after BL-CGS-002")
    raise typer.Exit(code=2)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
