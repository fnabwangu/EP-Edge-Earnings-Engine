"""Typed objects shared by the research pipeline."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Direction(str, Enum):
    BULLISH = "bullish"
    BEARISH = "bearish"
    NEUTRAL = "neutral"


@dataclass(frozen=True)
class Evidence:
    id: str
    source: str
    published_at: datetime
    excerpt: str


@dataclass(frozen=True)
class EconomicSignal:
    id: str
    source_company: str
    signal_type: str
    economic_state: str
    direction: float
    magnitude: float
    surprise: float
    novelty: float
    horizon_quarters: int
    confidence: float
    evidence_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class EarningsEvent:
    issuer_id: str
    released_at: datetime
    fiscal_period: str
    revenue_actual: float | None = None
    revenue_expected: float | None = None
    eps_actual: float | None = None
    eps_expected: float | None = None
    signals: tuple[EconomicSignal, ...] = ()
    evidence: tuple[Evidence, ...] = ()


@dataclass(frozen=True)
class EconomicEdge:
    source_node: str
    target_node: str
    relationship_type: str
    mechanism: str
    direction: float
    exposure: float
    elasticity: float
    confidence: float
    evidence_quality: float
    lag_distribution: dict[int, float] = field(default_factory=dict)
    valid_from: datetime | None = None
    valid_to: datetime | None = None


@dataclass(frozen=True)
class PropagationPath:
    nodes: tuple[str, ...]
    edge_ids: tuple[str, ...]
    impact: float
    confidence: float
    horizon_quarters: int


@dataclass(frozen=True)
class ForecastUpdate:
    ticker: str
    period: str
    prior_revenue: float
    revenue_delta: float
    consensus_revenue: float | None
    posterior_revenue: float
    probability_positive: float
    confidence: float

    @property
    def model_vs_street(self) -> float | None:
        if not self.consensus_revenue:
            return None
        return (self.posterior_revenue - self.consensus_revenue) / self.consensus_revenue


@dataclass(frozen=True)
class TradeCandidate:
    ticker: str
    thesis: str
    direction: Direction
    instrument: str
    expected_move: float
    implied_move: float
    probability_positive: float
    expected_value: float
    confidence: float
    market_awareness: float
    invalidation_conditions: tuple[str, ...]


@dataclass(frozen=True)
class ResearchObject:
    event: EarningsEvent
    propagation_paths: tuple[PropagationPath, ...]
    forecasts: tuple[ForecastUpdate, ...]
    market_awareness: dict[str, float]
    trade_candidates: tuple[TradeCandidate, ...]