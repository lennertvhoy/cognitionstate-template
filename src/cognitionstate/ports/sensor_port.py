"""SensorPort: continuous or polled perception source."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from cognitionstate.domain.perception import Percept


@runtime_checkable
class SensorPort(Protocol):
    async def poll(self) -> list[Percept]:
        """Return newly available validated percepts."""
