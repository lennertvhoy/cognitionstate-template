"""Deterministic fake model adapter for tests, benchmarks, and the first cycle.

Scripted responses only; no network, no provider SDK.
"""

from __future__ import annotations

from cognitionstate.domain.action import ActionProposal
from cognitionstate.ports.model_port import (
    ActionRequest,
    ActionProposalSet,
    CandidateRequest,
    CandidateResponse,
    IntegrationRequest,
    IntegrationResponse,
)


class FakeModel:
    def __init__(self, script: list[str] | None = None) -> None:
        self.script = script or []
        self.calls = 0

    async def propose_workspace_candidates(self, request: CandidateRequest) -> CandidateResponse:
        from cognitionstate.domain.workspace import (
            CandidateKind,
            SalienceFactors,
            WorkspaceCandidate,
        )

        self.calls += 1
        candidates = [
            WorkspaceCandidate(
                candidate_id=f"can_{request.cycle_id}_{index}",
                kind=CandidateKind.PERCEPT if index < len(self.script) else CandidateKind.GOAL,
                content_ref=self.script[index] if index < len(self.script) else f"goal_{request.cycle_id}",
                salience_factors=SalienceFactors(novelty=0.5),
            )
            for index in range(max(len(self.script), 1))
        ]
        return CandidateResponse(candidates=candidates)

    async def integrate_workspace(self, request: IntegrationRequest) -> IntegrationResponse:
        self.calls += 1
        return IntegrationResponse(
            revised_candidates=[],
            conflicts_detected=request.conflicts,
            sufficient_confidence=request.pass_number >= 2,
        )

    async def propose_actions(self, request: ActionRequest) -> ActionProposalSet:
        from cognitionstate.domain.action import Reversibility

        self.calls += 1
        return ActionProposalSet(
            proposals=[
                ActionProposal(
                    action_id=f"act_{request.cycle_id}",
                    action_type="observe",
                    expected_effects=["new percept next cycle"],
                    reversibility=Reversibility.REVERSIBLE,
                )
            ]
        )
