from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderProposal:
    symbol: str
    asset_type: str
    side: str
    quantity: float
    order_type: str
    limit_price: float | None
    maximum_slippage: float
    thesis_id: str
    risk_decision_id: str
    requires_user_approval: bool = True

    def validate(self) -> None:
        if self.quantity <= 0:
            raise ValueError("quantity must be positive")
        if self.maximum_slippage < 0:
            raise ValueError("maximum_slippage cannot be negative")
        if self.side.upper() not in {"BUY", "SELL"}:
            raise ValueError("side must be BUY or SELL")
