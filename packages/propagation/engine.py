"""Bounded, evidence-weighted economic graph propagation."""

from dataclasses import dataclass

from packages.domain.models import EconomicEdge, EconomicSignal, PropagationPath


@dataclass(frozen=True)
class PropagationConfig:
    max_depth: int = 2
    minimum_path_confidence: float = 0.35
    minimum_economic_impact: float = 0.10
    depth_decay: tuple[float, ...] = (1.0, 0.70, 0.49, 0.34, 0.24)


def propagate(signal: EconomicSignal, edges: tuple[EconomicEdge, ...], config: PropagationConfig = PropagationConfig()) -> tuple[PropagationPath, ...]:
    """Return unique paths, stopping at cycles and configured depth."""
    adjacency: dict[str, list[tuple[str, EconomicEdge]]] = {}
    for edge in edges:
        adjacency.setdefault(edge.source_node, []).append((edge.target_node, edge))
    paths: list[PropagationPath] = []

    def visit(nodes: tuple[str, ...], edge_ids: tuple[str, ...], impact: float, confidence: float, horizon: int) -> None:
        if len(edge_ids) >= config.max_depth:
            return
        for target, edge in adjacency.get(nodes[-1], []):
            if target in nodes:
                continue
            depth = len(edge_ids) + 1
            next_confidence = confidence * edge.confidence * edge.evidence_quality
            next_impact = impact * abs(edge.direction * edge.exposure * edge.elasticity)
            next_impact *= config.depth_decay[min(depth, len(config.depth_decay) - 1)]
            if next_confidence < config.minimum_path_confidence or next_impact < config.minimum_economic_impact:
                continue
            edge_id = f"{edge.source_node}->{edge.target_node}:{edge.relationship_type}"
            next_horizon = horizon + min(edge.lag_distribution, key=edge.lag_distribution.get) if edge.lag_distribution else horizon
            paths.append(PropagationPath((*nodes, target), (*edge_ids, edge_id), next_impact, next_confidence, next_horizon))
            visit((*nodes, target), (*edge_ids, edge_id), next_impact, next_confidence, next_horizon)

    visit((signal.source_company,), (), abs(signal.direction * signal.magnitude), signal.confidence, 0)
    return tuple(paths)