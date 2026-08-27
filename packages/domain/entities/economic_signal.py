from __future__ import annotations

from dataclasses import dataclass, field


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
    evidence_ids: list[str] = field(default_factory=list)
