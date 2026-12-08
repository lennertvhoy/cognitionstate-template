"""Deterministic clock adapter for tests, benchmarks, and replayable runs."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone


class DeterministicClock:
    """Fixed-origin clock; ``advance`` moves it in bounded steps."""

    def __init__(self, start: datetime | None = None) -> None:
        self._now = start or datetime(2026, 8, 26, 12, 0, 0, tzinfo=timezone.utc)

    def now(self) -> datetime:
        return self._now

    def advance(self, seconds: float) -> None:
        self._now = self._now + timedelta(seconds=seconds)
