"""Adapters: deterministic clock, micro-world ports, runtime memory store."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from cognitionstate.adapters.clock import DeterministicClock
from cognitionstate.adapters.simulated_world.adapters import (
    MicroWorldActor,
    MicroWorldSensor,
    RuntimeMemoryStore,
)
from cognitionstate.adapters.simulated_world.microworld import Body, MicroWorldState
from cognitionstate.domain.action import ActionProposal, Reversibility
from cognitionstate.domain.memory import MemoryRecord, MemoryType


def test_deterministic_clock_advances_by_exact_steps() -> None:
    clock = DeterministicClock()
    base = clock.now()
    clock.advance(30)
    assert (clock.now() - base).total_seconds() == 30


async def test_sensor_percepts_carry_provenance_and_trust() -> None:
    world = MicroWorldState(unread_events=2)
    sensor = MicroWorldSensor(world, DeterministicClock(), body=Body(sensor_reliability=0.9))
    percepts = await sensor.poll()
    assert len(percepts) == 1
    percept = percepts[0]
    assert percept.trust == 0.9
    assert percept.source.identifier == "microworld"
    assert '"unread_events": 2' in percept.content


async def test_actor_denies_network_and_irreversible_actions() -> None:
    actor = MicroWorldActor(MicroWorldState())
    network = ActionProposal(action_id="a1", action_type="http_call")
    irreversible = ActionProposal(
        action_id="a2", action_type="observe", reversibility=Reversibility.IRREVERSIBLE
    )
    observe = ActionProposal(action_id="a3", action_type="observe")
    assert not await actor.is_permitted(network)
    assert not await actor.is_permitted(irreversible)
    assert await actor.is_permitted(observe)


async def test_runtime_memory_store_appends_jsonl_and_retrieves(tmp_path: Path) -> None:
    store = RuntimeMemoryStore(tmp_path / "runtime" / "current" / "memory" / "episodic.jsonl")
    record = MemoryRecord(
        memory_id="mem_1",
        memory_type=MemoryType.EPISODIC,
        content="observed the study",
        retrieval_cues=["study"],
    )
    await store.write(record)
    raw = store.path.read_text().splitlines()
    assert json.loads(raw[0])["memory_id"] == "mem_1"
    hits = await store.retrieve(cues=["study"])
    assert [r.memory_id for r in hits] == ["mem_1"]
    misses = await store.retrieve(cues=["kitchen"])
    assert misses == []


async def test_microworld_observe_consumes_exactly_one_event() -> None:
    world = MicroWorldState(unread_events=3)
    actor = MicroWorldActor(world)
    result = await actor.execute(ActionProposal(action_id="o1", action_type="observe"))
    assert result.ok
    assert world.unread_events == 2
    assert result.detail["unread_events"] == 2


@pytest.mark.parametrize("bad_importance", [-0.1, 1.5])
def test_memory_record_rejects_out_of_range_importance(bad_importance: float) -> None:
    with pytest.raises(ValueError):
        MemoryRecord(memory_id="m", memory_type=MemoryType.EPISODIC, content="x", importance=bad_importance)
