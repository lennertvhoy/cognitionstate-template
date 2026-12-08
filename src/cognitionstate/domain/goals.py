"""Goal and prospective commitment contracts."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class GoalStatus(StrEnum):
    ACTIVE = "active"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    ABANDONED = "abandoned"


class Goal(BaseModel):
    goal_id: str
    description: str
    status: GoalStatus = GoalStatus.ACTIVE
    priority: float = Field(default=0.5, ge=0.0, le=1.0)
    created_at: datetime | None = None


class Commitment(BaseModel):
    commitment_id: str
    intended_action: str
    trigger_condition: str | None = None
    deadline: datetime | None = None
    owner: str = "self"
    required_context_refs: list[str] = []
    completion_evidence_ref: str | None = None
