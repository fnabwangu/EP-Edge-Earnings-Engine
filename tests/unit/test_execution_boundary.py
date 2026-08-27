from unittest import TestCase

from packages.domain.entities.order_proposal import OrderProposal


class TestOrderProposal(TestCase):
    def test_order_requires_approval_by_default(self) -> None:
        order = OrderProposal(
            symbol="VRT",
            asset_type="equity",
            side="BUY",
            quantity=10,
            order_type="limit",
            limit_price=100.0,
            maximum_slippage=0.01,
            thesis_id="thesis-1",
            risk_decision_id="risk-1",
        )

        self.assertTrue(order.requires_user_approval)
        order.validate()

    def test_rejects_invalid_order_values(self) -> None:
        order = OrderProposal(
            symbol="VRT",
            asset_type="equity",
            side="HOLD",
            quantity=-1,
            order_type="market",
            limit_price=None,
            maximum_slippage=-0.1,
            thesis_id="thesis-1",
            risk_decision_id="risk-1",
        )

        with self.assertRaises(ValueError):
            order.validate()
