"""ModelPort: the only way a model provider touches the system.

Implementations return typed candidates/proposals without mutating canonical state.
"""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel

from cognitionstate.domain.action import ActionProposal
from cognitionstate.domain.workspace import WorkspaceCandidate


class CandidateRequest(BaseModel):
    cycle_id: str
    episode_id: str
    context_refs: list[str] = []
    constraints: dict[str, Any] = {}


class CandidateResponse(BaseModel):
    candidates: list[WorkspaceCandidate]


class IntegrationRequest(BaseModel):
    cycle_id: str
    pass_number: int
    frame_summary: str
    conflicts: list[str] = []


class IntegrationResponse(BaseModel):
    revised_candidates: list[WorkspaceCandidate]
    conflicts_detected: list[str] = []
    sufficient_confidence: bool = False


class ActionRequest(BaseModel):
    cycle_id: str
    frame_summary: str


class ActionProposalSet(BaseModel):
    proposals: list[ActionProposal]


@runtime_checkable
class ModelPort(Protocol):
    async def propose_workspace_candidates(self, request: CandidateRequest) -> CandidateResponse: ...

    async def integrate_workspace(self, request: IntegrationRequest) -> IntegrationResponse: ...

    async def propose_actions(self, request: ActionRequest) -> ActionProposalSet: ...
