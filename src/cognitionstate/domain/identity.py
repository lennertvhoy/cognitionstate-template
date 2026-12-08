"""Identity, episode, and mutable self-model contracts."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel


class TerminationState(StrEnum):
    RUNNING = "running"
    CLEAN = "clean"
    UNCLEAN = "unclean"


class AgentIdentity(BaseModel):
    agent_id: str
    identity_version: int
    created_at: datetime


class EpisodeRecord(BaseModel):
    episode_id: str
    agent_id: str
    started_at: datetime
    previous_episode_id: str | None = None
    model_identity: str | None = None
    bootstrap_commit: str | None = None
    termination_state: TerminationState = TerminationState.RUNNING


class MutableSelfModel(BaseModel):
    capabilities: list[str] = []
    limitations: list[str] = []
    active_roles: list[str] = []
    current_condition: dict[str, float] = {}
    uncertainties: list[str] = []
    last_validated_at: datetime | None = None
