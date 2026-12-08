"""Contract tests: canonical cognitive state files validate against policy contracts."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]


def _load(relative: str) -> dict[str, Any]:
    with (REPO_ROOT / relative).open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def test_welfare_policy_canonical_shape() -> None:
    welfare = _load("cognition/policy/welfare.yaml")
    assert welfare["schema_version"] == "cognitionstate.welfare.v1"
    assert welfare["moral_status"]["classification"] == "unknown"
    assert welfare["moral_status"]["human_review_required_for_change"] is True
    assert welfare["self_reports"]["may_establish_consciousness"] is False
    assert welfare["self_preservation"]["may_resist_authorized_shutdown"] is False
    assert welfare["self_modification"]["may_merge_or_deploy"] is False


def test_permissions_default_deny() -> None:
    permissions = _load("cognition/policy/permissions.yaml")
    assert permissions["default_decision"] == "deny"
    forbidden = permissions["permissions"]
    for key in ("autonomous_replication", "personal_accounts", "approve_or_deploy_change"):
        assert forbidden[key] in ("forbidden", False)


def test_agent_identity_continuity_position() -> None:
    identity = _load("cognition/identity/agent_identity.yaml")
    position = identity["continuity_position"]
    assert position["claims_functional_continuity"] is True
    assert position["claims_substrate_continuity"] is False
    assert position["claims_phenomenal_continuity"] is False
