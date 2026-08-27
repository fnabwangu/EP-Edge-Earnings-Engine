from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class ValidatedEarningsOpportunity:
    ticker: str
    earnings_date: datetime
    forecast_delta: float
    consensus_delta: float
    confidence: float
    market_awareness: float
    expected_direction: str
    expected_horizon_days: int
    uncertainty: float
    supporting_paths: list[str] = field(default_factory=list)
    contradiction_flags: list[str] = field(default_factory=list)
