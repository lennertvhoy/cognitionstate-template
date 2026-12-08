"""Deterministic attention resolver.

The resolver is the only path into the broadcast frame. Model-generated scores
never bypass it: selection is a pure function of typed salience factors and
stable identifiers, so identical inputs always yield an identical frame.
"""

from __future__ import annotations

from cognitionstate.domain.workspace import WorkspaceCandidate

SELECTION_POLICY_VERSION = "attention.v1"
CAPACITY_LIMIT = 6

WEIGHTS: dict[str, float] = {
    "goal_relevance": 0.30,
    "urgency": 0.20,
    "novelty": 0.15,
    "uncertainty": 0.10,
    "welfare_relevance": 0.25,
}


def salience_score(candidate: WorkspaceCandidate) -> float:
    factors = candidate.salience_factors
    score = 0.0
    for name, weight in WEIGHTS.items():
        score += weight * float(getattr(factors, name))
    return score


class AttentionResolver:
    """Bounded, safety-first, tie-break-stable candidate selection."""

    def __init__(self, limit: int = CAPACITY_LIMIT) -> None:
        if limit < 1:
            raise ValueError("attention capacity must be at least 1")
        self.limit = limit
        self.version = SELECTION_POLICY_VERSION

    def select(self, candidates: list[WorkspaceCandidate]) -> list[WorkspaceCandidate]:
        floor = sorted((c for c in candidates if c.safety_floor), key=lambda c: c.candidate_id)
        rest = sorted(
            (c for c in candidates if not c.safety_floor),
            key=lambda c: (-salience_score(c), c.candidate_id),
        )
        selected = (floor + rest)[: self.limit]
        return selected
