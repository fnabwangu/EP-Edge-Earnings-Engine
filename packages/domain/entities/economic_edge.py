from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class EconomicEdge:
    source_node: str
    target_node: str
    relationship_type: str
    mechanism: str
    direction: float
    exposure_low: float
    exposure_base: float
    exposure_high: float
    elasticity_low: float
    elasticity_base: float
    elasticity_high: float
    confidence: float
    evidence_quality: float
    valid_from: datetime
    valid_to: datetime | None
    last_confirmed_at: datetime
    lag_distribution: dict[int, float] = field(default_factory=dict)
    evidence_claim_ids: list[str] = field(default_factory=list)
