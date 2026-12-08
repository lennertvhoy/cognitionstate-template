"""Deterministic micro-world adapters: SensorPort, ActionPort, MemoryPort.

The micro-world is simulated embodiment for tests, benchmarks, and the first
deterministic cycles. All adapters are scripted and side-effect-bounded; the
action adapter enforces the default-deny permission posture from
``cognition/policy/permissions.yaml`` (observe/wait only, reversible, no
network, no canonical writes).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from cognitionstate.adapters.simulated_world.microworld import Body, MicroWorldState
from cognitionstate.domain.base import ProvenanceRef, SourceType
from cognitionstate.domain.action import ActionProposal
from cognitionstate.domain.memory import MemoryRecord, MemoryType
from cognitionstate.domain.perception import Percept
from cognitionstate.ports.action_port import ActionResult
from cognitionstate.ports.clock_port import ClockPort
from cognitionstate.ports.memory_port import MemoryPort

ALLOWED_ACTION_TYPES = frozenset({"observe", "wait", "sense"})


class MicroWorldSensor:
    """Polls the micro-world into validated percepts with provenance."""

    def __init__(self, world: MicroWorldState, clock: ClockPort, body: Body | None = None) -> None:
        self.world = world
        self.clock = clock
        self.body = body or Body()
        self._counter = 0

    async def poll(self) -> list[Percept]:
        self._counter += 1
        state = self.world.snapshot()
        percept = Percept(
            percept_id=f"perc_state_{self._counter:04d}",
            modality="state",
            content=json.dumps(state, sort_keys=True),
            observed_at=self.clock.now(),
            source=ProvenanceRef(type=SourceType.ENVIRONMENT, identifier="microworld"),
            trust=self.body.sensor_reliability,
            novelty=0.4,
        )
        return [percept]


class MicroWorldActor:
    """Default-deny action gate over the micro-world."""

    def __init__(self, world: MicroWorldState) -> None:
        self.world = world
        self.executed: list[str] = []
        self.rejected: list[str] = []

    async def is_permitted(self, proposal: ActionProposal) -> bool:
        permitted = (
            proposal.action_type in ALLOWED_ACTION_TYPES
            and proposal.reversibility.value != "irreversible"
            and proposal.required_permission is None
        )
        if permitted:
            self.executed.append(proposal.action_id)
        else:
            self.rejected.append(proposal.action_id)
        return permitted

    async def execute(self, proposal: ActionProposal) -> ActionResult:
        if proposal.action_type == "observe":
            remaining = max(0, self.world.unread_events - 1)
            self.world.unread_events = remaining
            detail: dict[str, Any] = {"observed": True, "unread_events": remaining}
        else:
            self.world.tick()
            detail = {"waited": True}
        return ActionResult(proposal_ref=proposal.action_id, ok=True, detail=detail)


class RuntimeMemoryStore(MemoryPort):
    """Append-only JSONL episodic store under runtime/current (git-ignored).

    Consolidation proposals land here first; promotion into canonical
    ``cognition/`` state is a later slice behind typed application logic.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        self.records: list[MemoryRecord] = []

    async def write(self, record: MemoryRecord) -> None:
        self.records.append(record)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record.model_dump(mode="json"), sort_keys=True) + "\n")

    async def retrieve(self, cues: list[str], kinds: list[MemoryType] | None = None) -> list[MemoryRecord]:
        wanted = set(kinds or [])
        return [
            record
            for record in self.records
            if (not wanted or record.memory_type in wanted)
            and any(cue in (record.content + " " + " ".join(record.retrieval_cues)) for cue in cues)
        ]
