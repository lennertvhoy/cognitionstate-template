"""Deterministic micro-world: controlled consequences and replayable prediction error."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class Body(BaseModel):
    energy: float = Field(default=0.72, ge=0.0, le=1.0)
    processing_budget: float = Field(default=0.55, ge=0.0, le=1.0)
    sensor_reliability: float = Field(default=0.90, ge=0.0, le=1.0)
    maintenance_due: bool = False


class MicroWorldState(BaseModel):
    time: float = 0.0
    location: str = "study"
    temperature: float = 18.0
    unread_events: int = 3
    known_hazards: list[str] = []

    def tick(self, seconds: float = 1.0) -> "MicroWorldState":
        self.time += seconds
        return self

    def snapshot(self) -> dict[str, Any]:
        return self.model_dump()
