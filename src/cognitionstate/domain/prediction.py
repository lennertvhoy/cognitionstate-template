"""Prediction and prediction-error contracts."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel


class ErrorKind(StrEnum):
    MAGNITUDE = "magnitude"
    CATEGORY = "category"
    TIMING = "timing"
    MISSING = "missing"


class Prediction(BaseModel):
    prediction_id: str
    subject: str
    expected_outcome: str
    probability: float
    evaluation_deadline: datetime | None = None


class PredictionError(BaseModel):
    prediction_id: str
    observed_outcome: str
    error_kind: ErrorKind
    magnitude: float | None = None
    belief_updates_proposed: list[dict[str, Any]] = []
