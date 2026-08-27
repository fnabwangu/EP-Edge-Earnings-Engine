from datetime import datetime, timezone

from packages.domain.models import EconomicEdge, EconomicSignal, EarningsEvent, ForecastUpdate
from packages.propagation.engine import PropagationConfig, propagate
from packages.trading.strategy import build_trade_candidate
from workflows.earnings_event import analyze_event


def signal() -> EconomicSignal:
    return EconomicSignal("s1", "NVDA", "demand", "AI_CLUSTER_DEPLOYMENT", 1.0, 1.0, 0.8, 0.9, 1, 0.95)


def edge(source: str, target: str, confidence: float = 0.9) -> EconomicEdge:
    return EconomicEdge(source, target, "technical_dependency", "verified demand mechanism", 1.0, 1.0, 1.0, confidence, 0.95, {1: 1.0})


def test_propagation_is_bounded_and_cycle_safe():
    paths = propagate(signal(), (edge("NVDA", "MU"), edge("MU", "VRT"), edge("VRT", "NVDA")), PropagationConfig(max_depth=2))

    assert [path.nodes for path in paths] == [("NVDA", "MU"), ("NVDA", "MU", "VRT")]
    assert all(len(path.edge_ids) <= 2 for path in paths)


def test_high_market_awareness_produces_no_trade():
    forecast = ForecastUpdate("VRT", "FY2027", 12_000, 190, 12_090, 12_190, 0.75, 0.71)

    assert build_trade_candidate(forecast, market_awareness=0.99, implied_move=0.03) is None


def test_event_workflow_returns_research_and_trade_objects_without_execution():
    event = EarningsEvent("NVDA", datetime(2026, 8, 27, tzinfo=timezone.utc), "Q2", signals=(signal(),))
    forecast = ForecastUpdate("MU", "FY2027", 10_000, 600, 10_100, 10_600, 0.8, 0.8)

    result = analyze_event(event, (edge("NVDA", "MU"),), (forecast,), {"MU": 0.2})

    assert result.propagation_paths[0].nodes == ("NVDA", "MU")
    assert result.trade_candidates[0].ticker == "MU"
    assert not hasattr(result, "orders")