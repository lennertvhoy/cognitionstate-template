"""Validated observation available to the agent."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from cognitionstate.domain.base import ProvenanceRef


class Percept(BaseModel):
    percept_id: str
    modality: Literal["text", "event", "state"] = "text"
    content: str
    observed_at: datetime
    source: ProvenanceRef
    trust: float = Field(ge=0.0, le=1.0)
    novelty: float = Field(default=0.0, ge=0.0, le=1.0)
    quarantined: bool = False
