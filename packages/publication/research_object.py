from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class ResearchEvent:
    source: str
    type: str
    timestamp: datetime


@dataclass(frozen=True)
class ResearchObject:
    event: ResearchEvent
    primary_signals: list[dict] = field(default_factory=list)
    affected_states: list[dict] = field(default_factory=list)
    propagation_paths: list[dict] = field(default_factory=list)
    target_companies: list[dict] = field(default_factory=list)
    historical_target_states: list[dict] = field(default_factory=list)
    contradictions: list[dict] = field(default_factory=list)
    forecast_updates: list[dict] = field(default_factory=list)
    market_awareness: list[dict] = field(default_factory=list)
    ranked_opportunities: list[dict] = field(default_factory=list)
    trade_candidates: list[dict] = field(default_factory=list)
    risk_decisions: list[dict] = field(default_factory=list)
