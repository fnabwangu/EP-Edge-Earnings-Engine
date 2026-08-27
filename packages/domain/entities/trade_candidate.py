from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Direction(str, Enum):
    LONG = "LONG"
    SHORT = "SHORT"
    NO_TRADE = "NO_TRADE"


class Instrument(str, Enum):
    EQUITY = "equity"
    ETF = "ETF"
    CALL = "call"
    PUT = "put"
    CALL_SPREAD = "call spread"
    PUT_SPREAD = "put spread"
    CALENDAR = "calendar"
    RELATIVE_VALUE_PAIR = "relative-value pair"
    NO_TRADE = "no trade"


@dataclass(frozen=True)
class TradeCandidate:
    ticker: str
    thesis: str
    direction: Direction
    instrument: Instrument
    entry_window: tuple[datetime, datetime]
    catalyst: str
    catalyst_time: datetime
    expected_move: float
    implied_move: float
    probability_positive: float
    upside: float
    downside: float
    expected_value: float
    confidence: float
    invalidation_conditions: list[str] = field(default_factory=list)
    max_risk_dollars: float = 0.0
    evidence_snapshot_id: str = ""
