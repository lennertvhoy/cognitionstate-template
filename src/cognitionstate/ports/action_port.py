"""ActionPort: the only way the runtime affects its environment."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel

from cognitionstate.domain.action import ActionProposal


class ActionResult(BaseModel):
    proposal_ref: str
    ok: bool
    detail: dict[str, Any] = {}


@runtime_checkable
class ActionPort(Protocol):
    async def is_permitted(self, proposal: ActionProposal) -> bool: ...

    async def execute(self, proposal: ActionProposal) -> ActionResult: ...
