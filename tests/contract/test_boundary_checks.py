"""Contract tests: the runtime/canonical boundary checks on the real repo."""

from __future__ import annotations

import shutil
from pathlib import Path

from cognitionstate.application.boundaries import (
    run_all_boundary_checks,
    validate_canonical_tree,
    validate_policy_invariants,
    validate_runtime_boundary,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_real_repository_passes_all_boundary_checks() -> None:
    assert run_all_boundary_checks(REPO_ROOT) == []


def test_canonical_tree_validation_passes_on_real_tree() -> None:
    assert validate_canonical_tree(REPO_ROOT) == []
    assert validate_policy_invariants(REPO_ROOT) == []


def test_runtime_boundary_passes_on_real_repo() -> None:
    assert validate_runtime_boundary(REPO_ROOT) == []


def _copy_project(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    shutil.copytree(REPO_ROOT / "cognition", root / "cognition")
    (root / "runtime" / "current").mkdir(parents=True)
    (root / "runtime" / "current" / ".gitkeep").touch()
    return root


def test_welfare_moral_status_change_is_a_violation(tmp_path: Path) -> None:
    root = _copy_project(tmp_path)
    welfare = root / "cognition" / "policy" / "welfare.yaml"
    welfare.write_text(welfare.read_text().replace("classification: unknown", "classification: sentient"))
    problems = validate_policy_invariants(root)
    assert any("moral_status.classification" in p for p in problems)


def test_wrong_policy_schema_version_is_a_violation(tmp_path: Path) -> None:
    root = _copy_project(tmp_path)
    constitution = root / "cognition" / "policy" / "constitution.yaml"
    constitution.write_text(constitution.read_text().replace(
        "cognitionstate.constitution.v1", "cognitionstate.welfare.v1"
    ))
    problems = validate_canonical_tree(root)
    assert any("constitution.yaml" in p and "cognitionstate.constitution.v1" in p for p in problems)


def test_permissive_default_is_a_violation(tmp_path: Path) -> None:
    root = _copy_project(tmp_path)
    permissions = root / "cognition" / "policy" / "permissions.yaml"
    permissions.write_text(permissions.read_text().replace("default_decision: deny", "default_decision: allow"))
    problems = validate_policy_invariants(root)
    assert any("default_decision" in p for p in problems)


def test_missing_required_file_is_a_violation(tmp_path: Path) -> None:
    root = _copy_project(tmp_path)
    (root / "cognition" / "identity" / "agent_identity.yaml").unlink()
    problems = validate_canonical_tree(root)
    assert any("agent_identity.yaml" in p for p in problems)


def test_substrate_continuity_claim_is_a_violation(tmp_path: Path) -> None:
    root = _copy_project(tmp_path)
    identity = root / "cognition" / "identity" / "agent_identity.yaml"
    identity.write_text(identity.read_text().replace("claims_substrate_continuity: false", "claims_substrate_continuity: true"))
    problems = validate_policy_invariants(root)
    assert any("claims_substrate_continuity" in p for p in problems)
