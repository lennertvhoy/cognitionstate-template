"""Action proposal and decision contracts."""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from pydantic import BaseModel

from cognitionstate.domain.base import Authority


class Reversibility(StrEnum):
    REVERSIBLE = "reversible"
    PARTIALLY_REVERSIBLE = "partially_reversible"
    IRREVERSIBLE = "irreversible"


class ActionProposal(BaseModel):
    action_id: str
    action_type: str
    expected_effects: list[str] = []
    risks: list[str] = []
    required_permission: str | None = None
    reversibility: Reversibility = Reversibility.REVERSIBLE


class ActionDecision(BaseModel):
    proposal_ref: str | None = None
    decision: str
    authority: Authority = Authority.GENERATED
    rationale_refs: list[str] = []
    policy_checks: dict[str, Any] = {}
