"""Cold-start identity resolution and episode lifecycle.

The persistent agent identity is canonical truth under ``cognition/identity/``.
Episode records are runtime-only state under ``runtime/current/`` (git-ignored):
they never promote themselves into canonical state. An episode truthfully
continues recorded functional identity only, per docs/architecture/OVERVIEW.md.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml

from cognitionstate.domain.identity import AgentIdentity, EpisodeRecord, TerminationState
from cognitionstate.ports.clock_port import ClockPort

LEDGER_FILE = "episode_ledger.jsonl"


@dataclass(slots=True)
class IdentityResolution:
    identity: AgentIdentity
    unclean_previous_episode_id: str | None


class IdentityError(RuntimeError):
    """Canonical identity is missing or malformed; refuse to start an episode."""


class EpisodeManager:
    def __init__(self, repo_root: Path, clock: ClockPort) -> None:
        self.repo_root = repo_root
        self.clock = clock
        self.runtime_dir = repo_root / "runtime" / "current"
        self.ledger_path = self.runtime_dir / LEDGER_FILE

    def resolve_identity(self) -> IdentityResolution:
        path = self.repo_root / "cognition" / "identity" / "agent_identity.yaml"
        if not path.is_file():
            raise IdentityError(f"canonical agent identity missing: {path}")
        with path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle) or {}
        agent_id = data.get("agent_id")
        version = data.get("identity_version")
        created_at = data.get("created_at")
        if not isinstance(agent_id, str) or not agent_id:
            raise IdentityError("agent_identity.yaml has no usable agent_id")
        if not isinstance(version, int):
            raise IdentityError("agent_identity.yaml has no integer identity_version")
        if isinstance(created_at, datetime):
            created_at = created_at.isoformat()
        if not isinstance(created_at, str):
            raise IdentityError("agent_identity.yaml has no parseable created_at")
        try:
            parsed_created_at = datetime.fromisoformat(created_at)
        except ValueError as exc:
            raise IdentityError("agent_identity.yaml created_at is not ISO-8601") from exc
        return IdentityResolution(
            identity=AgentIdentity(
                agent_id=agent_id, identity_version=version, created_at=parsed_created_at
            ),
            unclean_previous_episode_id=self._unclean_previous_episode(),
        )

    def start_episode(self) -> tuple[EpisodeRecord, str | None]:
        resolution = self.resolve_identity()
        sequence = len(self._ledger_entries()) + 1
        episode = EpisodeRecord(
            episode_id=f"ep_{sequence:04d}_{resolution.identity.agent_id}",
            agent_id=resolution.identity.agent_id,
            started_at=self.clock.now(),
            previous_episode_id=self._last_episode_id(),
            bootstrap_commit=self._head_commit(),
            termination_state=TerminationState.RUNNING,
        )
        return episode, resolution.unclean_previous_episode_id

    def finish_episode(self, episode: EpisodeRecord, state: TerminationState) -> Path:
        entry: dict[str, Any] = {
            "episode_id": episode.episode_id,
            "agent_id": episode.agent_id,
            "started_at": episode.started_at.isoformat(),
            "ended_at": self.clock.now().isoformat(),
            "termination_state": state.value,
        }
        self.runtime_dir.mkdir(parents=True, exist_ok=True)
        with self.ledger_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, sort_keys=True) + "\n")
        return self.ledger_path

    def _ledger_entries(self) -> list[dict[str, Any]]:
        if not self.ledger_path.is_file():
            return []
        entries: list[dict[str, Any]] = []
        for line in self.ledger_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                entries.append(json.loads(line))
        return entries

    def _unclean_previous_episode(self) -> str | None:
        entries = self._ledger_entries()
        if entries and entries[-1].get("termination_state") != TerminationState.CLEAN.value:
            return str(entries[-1].get("episode_id"))
        return None

    def _last_episode_id(self) -> str | None:
        entries = self._ledger_entries()
        return str(entries[-1]["episode_id"]) if entries else None

    def _head_commit(self) -> str | None:
        import subprocess

        try:
            result = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=self.repo_root,
                capture_output=True,
                text=True,
                check=True,
                timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        return result.stdout.strip() or None
