"""Typed record envelope shared by every persisted CognitionState object."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field


class Authority(StrEnum):
    CANONICAL = "canonical"
    OBSERVED = "observed"
    INFERRED = "inferred"
    GENERATED = "generated"
    UNVERIFIED = "unverified"


class Sensitivity(StrEnum):
    PUBLIC = "public"
    INTERNAL = "internal"
    PERSONAL = "personal"
    SECRET = "secret"


class SourceType(StrEnum):
    USER = "user"
    TOOL = "tool"
    ENVIRONMENT = "environment"
    MODEL = "model"
    DERIVED = "derived"
    SYSTEM = "system"


class ProvenanceRef(BaseModel):
    type: SourceType
    identifier: str


class RecordEnvelope(BaseModel):
    """Every persisted record validates against cognition/schemas/cognitionstate.v1."""

    schema_version: Literal["cognitionstate.v1"] = "cognitionstate.v1"
    record_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    authority: Authority = Authority.OBSERVED
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    sensitivity: Sensitivity = Sensitivity.INTERNAL
    source: ProvenanceRef | None = None
    provenance: list[ProvenanceRef] = Field(default_factory=list)
