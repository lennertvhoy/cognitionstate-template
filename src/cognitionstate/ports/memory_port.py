"""MemoryPort: durable memory access behind a typed interface."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from cognitionstate.domain.memory import MemoryRecord, MemoryType


@runtime_checkable
class MemoryPort(Protocol):
    async def write(self, record: MemoryRecord) -> None: ...

    async def retrieve(self, cues: list[str], kinds: list[MemoryType] | None = None) -> list[MemoryRecord]: ...
