"""Workspace candidate and broadcast frame contracts."""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field

from cognitionstate.domain.base import ProvenanceRef


class CandidateKind(StrEnum):
    MEMORY = "memory"
    PREDICTION = "prediction"
    GOAL = "goal"
    PERCEPT = "percept"
    SAFETY = "safety"
    SELF_STATE = "self_state"


class SalienceFactors(BaseModel):
    goal_relevance: float = Field(default=0.0, ge=0.0, le=1.0)
    urgency: float = Field(default=0.0, ge=0.0, le=1.0)
    novelty: float = Field(default=0.0, ge=0.0, le=1.0)
    uncertainty: float = Field(default=0.0, ge=0.0, le=1.0)
    welfare_relevance: float = Field(default=0.0, ge=0.0, le=1.0)


class WorkspaceCandidate(BaseModel):
    candidate_id: str
    kind: CandidateKind
    content_ref: str
    origin: ProvenanceRef | None = None
    salience_factors: SalienceFactors = Field(default_factory=SalienceFactors)
    safety_floor: bool = False


class WorkspaceFrame(BaseModel):
    frame_id: str
    cycle_id: str
    selected_candidates: list[WorkspaceCandidate] = Field(max_length=6)
    selection_policy_version: str = "attention.v1"

    @property
    def capacity_limit(self) -> int:
        return 6

    @property
    def capacity_used(self) -> int:
        return len(self.selected_candidates)
