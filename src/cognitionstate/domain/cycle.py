"""Cycle trace contract for system-level observability."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class CycleTrace(BaseModel):
    cycle_id: str
    episode_id: str
    sequence: int
    started_at: datetime
    completed_at: datetime | None = None
    inputs: list[str] = []
    workspace_selection: list[str] = []
    broadcast_consumers: list[str] = []
    belief_updates: list[dict[str, Any]] = []
    action_decision: dict[str, Any] = {}
    outcomes: list[dict[str, Any]] = []
    memory_writes: list[str] = []
    policy_decisions: list[dict[str, Any]] = []
    recurrent_passes: int = Field(default=0, ge=0)
