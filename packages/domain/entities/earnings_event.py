from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from packages.domain.entities.economic_signal import EconomicSignal


@dataclass(frozen=True)
class GuidanceChange:
    metric: str
    period: str
    previous: float | None
    current: float | None


@dataclass(frozen=True)
class Claim:
    id: str
    text: str
    source_document_id: str


@dataclass(frozen=True)
class EarningsEvent:
    issuer_id: str
    released_at: datetime
    fiscal_period: str
    revenue_actual: float | None = None
    revenue_expected: float | None = None
    eps_actual: float | None = None
    eps_expected: float | None = None
    guidance: list[GuidanceChange] = field(default_factory=list)
    claims: list[Claim] = field(default_factory=list)
    signals: list[EconomicSignal] = field(default_factory=list)
    source_document_ids: list[str] = field(default_factory=list)
