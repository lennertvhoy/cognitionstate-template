"""Filesystem and canonical-state repository adapters (scaffold).

Canonical writes must flow through typed application logic only; identity
changes additionally require governance.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


class StateRepository:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root
        self.cognition_root = repo_root / "cognition"

    def load_yaml(self, relative_path: str) -> dict[str, Any]:
        path = self.cognition_root / relative_path
        with path.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle) or {}

    def runtime_dir(self) -> Path:
        return self.repo_root / "runtime" / "current"
