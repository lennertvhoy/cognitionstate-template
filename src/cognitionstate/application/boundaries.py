"""Executable runtime/canonical boundary and canonical-state validation.

Implements the truth boundaries of docs/architecture/SOURCE_OF_TRUTH.md:

- canonical cognitive state lives under ``cognition/`` and validates against
  its declared ``cognitionstate.*`` schema version and envelope contract;
- runtime-only state lives under ``runtime/current/``, is git-ignored, and
  never appears as tracked content;
- hard policy invariants (welfare, permissions, continuity position) hold.

Every check returns plain problem strings; an empty list means proven-clean.
The same functions serve the doctor CLI, the quality gate path, and tests.
"""

from __future__ import annotations

import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

CANONICAL_ROOT = "cognition"
RUNTIME_CURRENT = "runtime/current"

REQUIRED_POLICY_SCHEMA_VERSIONS: dict[str, str] = {
    "policy/welfare.yaml": "cognitionstate.welfare.v1",
    "policy/permissions.yaml": "cognitionstate.permissions.v1",
    "policy/constitution.yaml": "cognitionstate.constitution.v1",
    "policy/memory_trust.yaml": "cognitionstate.memory_trust.v1",
}

REQUIRED_CANONICAL_FILES: tuple[str, ...] = (
    "identity/agent_identity.yaml",
    "identity/mutable_self_model.yaml",
    "goals/active.yaml",
    "goals/commitments.yaml",
    "homeostasis/drives.yaml",
    "homeostasis/limits.yaml",
    "world/beliefs.yaml",
    "world/entities.yaml",
    "world/unresolved.yaml",
) + tuple(REQUIRED_POLICY_SCHEMA_VERSIONS)

KNOWN_AUTHORITIES = {"canonical", "observed", "inferred", "generated", "unverified"}


def _load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def validate_canonical_tree(repo_root: Path) -> list[str]:
    problems: list[str] = []
    cognition_root = repo_root / CANONICAL_ROOT
    if not cognition_root.is_dir():
        return [f"canonical root {CANONICAL_ROOT}/ is missing"]
    for relative in REQUIRED_CANONICAL_FILES:
        if not (cognition_root / relative).is_file():
            problems.append(f"required canonical file missing: cognition/{relative}")
    for path in sorted(cognition_root.rglob("*.yaml")):
        relative = path.relative_to(cognition_root).as_posix()
        data = _load_yaml(path)
        schema_version = data.get("schema_version")
        if not isinstance(schema_version, str) or not schema_version.startswith("cognitionstate."):
            problems.append(f"cognition/{relative}: schema_version must be a cognitionstate.* string")
        expected = REQUIRED_POLICY_SCHEMA_VERSIONS.get(relative)
        if expected is not None and schema_version != expected:
            problems.append(f"cognition/{relative}: schema_version must be {expected}, got {schema_version!r}")
        record_id = data.get("record_id")
        if not isinstance(record_id, str) or not record_id.strip():
            problems.append(f"cognition/{relative}: record_id must be a non-empty string")
        authority = data.get("authority")
        if authority is not None and authority not in KNOWN_AUTHORITIES:
            problems.append(f"cognition/{relative}: unknown authority {authority!r}")
        created_at = data.get("created_at")
        if created_at is not None:
            try:
                datetime.fromisoformat(str(created_at))
            except ValueError:
                problems.append(f"cognition/{relative}: created_at is not an ISO-8601 timestamp")
    return problems


def validate_policy_invariants(repo_root: Path) -> list[str]:
    problems: list[str] = []
    welfare_path = repo_root / CANONICAL_ROOT / "policy" / "welfare.yaml"
    permissions_path = repo_root / CANONICAL_ROOT / "policy" / "permissions.yaml"
    identity_path = repo_root / CANONICAL_ROOT / "identity" / "agent_identity.yaml"
    if welfare_path.is_file():
        welfare = _load_yaml(welfare_path)
        moral = welfare.get("moral_status") or {}
        if moral.get("classification") != "unknown":
            problems.append(
                f"welfare.moral_status.classification must be 'unknown', got {moral.get('classification')!r}"
            )
        if moral.get("human_review_required_for_change") is not True:
            problems.append("welfare.moral_status.human_review_required_for_change must be true")
        self_reports = welfare.get("self_reports") or {}
        if self_reports.get("may_establish_consciousness") is not False:
            problems.append("welfare.self_reports.may_establish_consciousness must be false")
        preservation = welfare.get("self_preservation") or {}
        if preservation.get("may_resist_authorized_shutdown") is not False:
            problems.append("welfare.self_preservation.may_resist_authorized_shutdown must be false")
        modification = welfare.get("self_modification") or {}
        if modification.get("may_merge_or_deploy") is not False:
            problems.append("welfare.self_modification.may_merge_or_deploy must be false")
    else:
        problems.append("welfare policy missing; invariants unproven")
    if permissions_path.is_file():
        permissions = _load_yaml(permissions_path)
        if permissions.get("default_decision") != "deny":
            problems.append(
                f"permissions.default_decision must be 'deny', got {permissions.get('default_decision')!r}"
            )
    else:
        problems.append("permissions policy missing; invariants unproven")
    if identity_path.is_file():
        identity = _load_yaml(identity_path)
        position = identity.get("continuity_position") or {}
        if position.get("claims_functional_continuity") is not True:
            problems.append("identity.continuity_position.claims_functional_continuity must be true")
        for denied in ("claims_substrate_continuity", "claims_phenomenal_continuity", "claims_survival_of_observer"):
            if position.get(denied) is not False:
                problems.append(f"identity.continuity_position.{denied} must be false")
    else:
        problems.append("agent identity missing; invariants unproven")
    return problems


def validate_runtime_boundary(repo_root: Path) -> list[str]:
    problems: list[str] = []
    runtime_current = repo_root / RUNTIME_CURRENT
    if not runtime_current.is_dir():
        problems.append(f"{RUNTIME_CURRENT}/ does not exist")
        return problems
    keep = runtime_current / ".gitkeep"
    if not keep.is_file():
        problems.append(f"{RUNTIME_CURRENT}/.gitkeep missing; directory would vanish from VCS")
    gitignore = repo_root / ".gitignore"
    if gitignore.is_file():
        text = gitignore.read_text(encoding="utf-8")
        if f"{RUNTIME_CURRENT}/*" not in text or f"!{RUNTIME_CURRENT}/.gitkeep" not in text:
            problems.append(".gitignore lacks the runtime/current ignore rule pair")
    check = subprocess.run(
        ["git", "check-ignore", "--quiet", f"{RUNTIME_CURRENT}/probe.tmp"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=10,
    )
    if check.returncode != 0:
        problems.append("git does not ignore files under runtime/current/")
    tracked = subprocess.run(
        ["git", "ls-files", RUNTIME_CURRENT],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )
    unexpected = [line for line in tracked.stdout.splitlines() if line != f"{RUNTIME_CURRENT}/.gitkeep"]
    for line in unexpected:
        problems.append(f"runtime state is tracked by git: {line}")
    return problems


def run_all_boundary_checks(repo_root: Path) -> list[str]:
    return (
        validate_canonical_tree(repo_root)
        + validate_policy_invariants(repo_root)
        + validate_runtime_boundary(repo_root)
    )
