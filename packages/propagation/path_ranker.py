from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class PropagationPath:
    path_id: str
    depth: int
    source_shock: float
    edge_transmission: float
    exposure: float
    timing_fit: float
    evidence_strength: float
    confidence: float
    nodes: tuple[str, ...]
    target_company: str


@dataclass(frozen=True)
class PropagationConfig:
    max_depth: int
    minimum_path_confidence: float
    minimum_economic_impact: float
    decay_by_order: dict[int, float]
    cycle_detection: bool = True
    redundant_path_discount: bool = True


@dataclass(frozen=True)
class RankedPath:
    path: PropagationPath
    impact: float


class PathRanker:
    def __init__(self, config: PropagationConfig) -> None:
        self.config = config

    def rank(self, paths: list[PropagationPath]) -> list[RankedPath]:
        target_counts = Counter(path.target_company for path in paths)
        ranked: list[RankedPath] = []

        for path in paths:
            if path.depth > self.config.max_depth:
                continue
            if path.confidence < self.config.minimum_path_confidence:
                continue
            if self.config.cycle_detection and len(set(path.nodes)) != len(path.nodes):
                continue

            depth_decay = self.config.decay_by_order.get(path.depth, 0.0)
            uniqueness_adjustment = 1.0
            if self.config.redundant_path_discount:
                uniqueness_adjustment = 1.0 / target_counts[path.target_company]

            impact = (
                path.source_shock
                * path.edge_transmission
                * path.exposure
                * path.timing_fit
                * path.evidence_strength
                * depth_decay
                * uniqueness_adjustment
            )

            if abs(impact) < self.config.minimum_economic_impact:
                continue

            ranked.append(RankedPath(path=path, impact=impact))

        return sorted(ranked, key=lambda item: abs(item.impact), reverse=True)
