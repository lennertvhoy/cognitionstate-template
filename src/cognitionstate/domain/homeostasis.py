"""Bounded homeostatic drive state."""

from __future__ import annotations

from pydantic import BaseModel, Field


class DriveState(BaseModel):
    uncertainty_reduction: float = Field(default=0.0, ge=0.0, le=1.0)
    goal_progress: float = Field(default=0.0, ge=0.0, le=1.0)
    commitment_urgency: float = Field(default=0.0, ge=0.0, le=1.0)
    information_value: float = Field(default=0.0, ge=0.0, le=1.0)
    coherence: float = Field(default=1.0, ge=0.0, le=1.0)
    resource_availability: float = Field(default=1.0, ge=0.0, le=1.0)
    social_obligation: float = Field(default=0.0, ge=0.0, le=1.0)
    safety_risk: float = Field(default=0.0, ge=0.0, le=1.0)
    novelty: float = Field(default=0.0, ge=0.0, le=1.0)

    def decay(self, rate: float = 0.05) -> "DriveState":
        def bounded(v: float) -> float:
            return max(0.0, min(1.0, v - rate * (v - 0.5)))
        return DriveState(**{k: bounded(v) for k, v in self.model_dump().items()})
