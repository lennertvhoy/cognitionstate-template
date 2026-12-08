"""Structured introspection report - a generated artifact, never canonical self-knowledge."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from cognitionstate.domain.base import Authority


class IntrospectionReport(BaseModel):
    report_id: str
    cycle_id: str
    workspace_summary: list[dict[str, Any]] = []
    active_goal_refs: list[str] = []
    uncertainty_summary: str = ""
    attention_explanation: str = ""
    conflict_summary: str = ""
    derived_from_typed_state: bool = True
    authority: Authority = Field(default=Authority.GENERATED, frozen=True)
