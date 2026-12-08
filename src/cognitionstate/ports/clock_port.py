"""ClockPort: shared temporal ordering for episodes and cycles."""

from __future__ import annotations

from datetime import datetime
from typing import Protocol, runtime_checkable


@runtime_checkable
class ClockPort(Protocol):
    def now(self) -> datetime: ...

    def advance(self, seconds: float) -> None:
        """Deterministic clocks implement this; wall clocks may no-op."""
