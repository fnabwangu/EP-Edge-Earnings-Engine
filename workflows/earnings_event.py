"""Small synchronous MVP workflow for a verified earnings event."""

from packages.domain.models import EconomicEdge, EarningsEvent, ForecastUpdate, ResearchObject
from packages.propagation.engine import PropagationConfig, propagate
from packages.trading.strategy import build_trade_candidate


def analyze_event(
    event: EarningsEvent,
    edges: tuple[EconomicEdge, ...],
    forecasts: tuple[ForecastUpdate, ...],
    market_awareness: dict[str, float],
    config: PropagationConfig = PropagationConfig(),
) -> ResearchObject:
    paths = tuple(path for signal in event.signals for path in propagate(signal, edges, config))
    candidates = tuple(
        candidate
        for forecast in forecasts
        for candidate in [build_trade_candidate(forecast, market_awareness.get(forecast.ticker, 1.0), implied_move=0.03)]
        if candidate is not None
    )
    return ResearchObject(event, paths, forecasts, market_awareness, candidates)