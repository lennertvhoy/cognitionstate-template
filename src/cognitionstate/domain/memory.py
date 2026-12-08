"""Memory record contract."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field

from cognitionstate.domain.base import ProvenanceRef


class MemoryType(StrEnum):
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    PROCEDURAL = "procedural"
    PROSPECTIVE = "prospective"


class ConsolidationState(StrEnum):
    RAW = "raw"
    REVIEWED = "reviewed"
    CONSOLIDATED = "consolidated"
    SUPERSEDED = "superseded"


class MemoryRecord(BaseModel):
    memory_id: str
    memory_type: MemoryType
    content: str
    episode_id: str | None = None
    recorded_at: datetime | None = None
    importance: float = Field(default=0.0, ge=0.0, le=1.0)
    retrieval_cues: list[str] = []
    source_refs: list[ProvenanceRef] = []
    contradiction_refs: list[str] = []
    consolidation_state: ConsolidationState = ConsolidationState.RAW
