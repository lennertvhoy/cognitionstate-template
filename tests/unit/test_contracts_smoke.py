"""Unit smoke test: typed contracts import and validate."""

from cognitionstate.adapters.models.fake_model import FakeModel
from cognitionstate.domain.cycle import CycleTrace
from cognitionstate.domain.homeostasis import DriveState
from cognitionstate.domain.workspace import (
    CandidateKind,
    SalienceFactors,
    WorkspaceCandidate,
)


def test_drive_state_stays_bounded() -> None:
    drives = DriveState(coherence=1.0, novelty=0.0)
    decayed = drives.decay(rate=1.0)
    assert 0.0 <= decayed.coherence <= 1.0
    assert 0.0 <= decayed.novelty <= 1.0


def test_workspace_frame_capacity_contract() -> None:
    candidate = WorkspaceCandidate(
        candidate_id="can_1",
        kind=CandidateKind.PERCEPT,
        content_ref="percept_1",
        salience_factors=SalienceFactors(urgency=0.9),
        safety_floor=True,
    )
    assert candidate.salience_factors.urgency == 0.9
    assert FakeModel is not None
    assert CycleTrace.model_fields["cycle_id"].is_required()
