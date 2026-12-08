"""Cycle trace JSONL writer."""

from __future__ import annotations

import json
from pathlib import Path

from cognitionstate.domain.cycle import CycleTrace


class CycleTraceWriter:
    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def append(self, trace: CycleTrace, redact: bool = True) -> Path:
        payload = trace.model_dump(mode="json")
        if redact:
            payload.pop("inputs", None)
        path = self.output_dir / f"{trace.episode_id}.jsonl"
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, sort_keys=True) + "\n")
        return path
