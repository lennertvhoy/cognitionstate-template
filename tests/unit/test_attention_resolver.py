"""Attention resolver: bounded, safety-first, deterministic selection."""

from __future__ import annotations

import pytest

from cognitionstate.application.attention import CAPACITY_LIMIT, AttentionResolver, salience_score
from cognitionstate.domain.workspace import CandidateKind, SalienceFactors, WorkspaceCandidate


def _candidate(candidate_id: str, **factors: float) -> WorkspaceCandidate:
    return WorkspaceCandidate(
        candidate_id=candidate_id,
        kind=CandidateKind.GOAL,
        content_ref=f"content-{candidate_id}",
        salience_factors=SalienceFactors(**factors),
    )


def test_selection_is_bounded_by_capacity() -> None:
    resolver = AttentionResolver()
    candidates = [_candidate(f"c_{i:02d}", novelty=i / 20) for i in range(20)]
    selected = resolver.select(candidates)
    assert len(selected) == CAPACITY_LIMIT


def test_safety_floor_wins_over_high_salience() -> None:
    resolver = AttentionResolver()
    safety = _candidate("safety_low", urgency=0.0)
    safety = safety.model_copy(update={"safety_floor": True})
    loud = _candidate("loud", goal_relevance=1.0, urgency=1.0, novelty=1.0)
    selected = resolver.select([loud, safety])
    assert selected[0].candidate_id == "safety_low"


def test_identical_inputs_select_identical_frames() -> None:
    resolver = AttentionResolver()
    candidates = [
        _candidate("a", novelty=0.5),
        _candidate("b", novelty=0.5),
        _candidate("c", urgency=0.9),
    ]
    first = [c.candidate_id for c in resolver.select(candidates)]
    second = [c.candidate_id for c in resolver.select(list(reversed(candidates)))]
    assert first == second


def test_tie_break_is_lexicographic_on_candidate_id() -> None:
    resolver = AttentionResolver(limit=1)
    tie_a = _candidate("tie_aaa", novelty=0.5)
    tie_b = _candidate("tie_bbb", novelty=0.5)
    assert resolver.select([tie_b, tie_a])[0].candidate_id == "tie_aaa"


def test_score_weights_are_explicit_and_bounded() -> None:
    all_factors = ("goal_relevance", "urgency", "novelty", "uncertainty", "welfare_relevance")
    score = salience_score(_candidate("x", **{k: 1.0 for k in all_factors}))
    assert abs(score - 1.0) < 1e-9


def test_capacity_must_be_positive() -> None:
    with pytest.raises(ValueError):
        AttentionResolver(limit=0)
