"""Decision-plane candidate generation; this module cannot place orders."""

from packages.domain.models import Direction, ForecastUpdate, TradeCandidate


def build_trade_candidate(forecast: ForecastUpdate, market_awareness: float, implied_move: float, minimum_residual_information: float = 0.02) -> TradeCandidate | None:
    model_delta = forecast.model_vs_street
    if model_delta is None:
        return None
    residual = abs(model_delta) * (1.0 - market_awareness)
    if residual < minimum_residual_information:
        return None
    direction = Direction.BULLISH if model_delta > 0 else Direction.BEARISH
    expected_move = abs(model_delta)
    probability = forecast.probability_positive if direction is Direction.BULLISH else 1.0 - forecast.probability_positive
    expected_value = probability * expected_move - (1.0 - probability) * implied_move
    if expected_value <= 0:
        return None
    return TradeCandidate(
        ticker=forecast.ticker,
        thesis=f"Residual earnings information implies a {direction.value} revision.",
        direction=direction,
        instrument="equity",
        expected_move=expected_move,
        implied_move=implied_move,
        probability_positive=probability,
        expected_value=expected_value,
        confidence=forecast.confidence,
        market_awareness=market_awareness,
        invalidation_conditions=("Target guidance contradicts the propagated driver.", "Consensus converges before entry."),
    )