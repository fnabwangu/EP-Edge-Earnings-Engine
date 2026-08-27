from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum


class WorkflowState(str, Enum):
    EARNINGS_DETECTED = "EARNINGS_DETECTED"
    DOCUMENTS_VERIFIED = "DOCUMENTS_VERIFIED"
    CLAIMS_EXTRACTED = "CLAIMS_EXTRACTED"
    SHOCKS_IDENTIFIED = "SHOCKS_IDENTIFIED"
    GRAPH_PROPAGATED = "GRAPH_PROPAGATED"
    TARGETS_FILTERED = "TARGETS_FILTERED"
    CONTRADICTIONS_CHECKED = "CONTRADICTIONS_CHECKED"
    FORECASTS_UPDATED = "FORECASTS_UPDATED"
    MARKET_AWARENESS_ESTIMATED = "MARKET_AWARENESS_ESTIMATED"
    OPPORTUNITIES_RANKED = "OPPORTUNITIES_RANKED"
    TRADE_CANDIDATES_GENERATED = "TRADE_CANDIDATES_GENERATED"
    PORTFOLIO_RISK_CHECKED = "PORTFOLIO_RISK_CHECKED"
    ORDER_PROPOSED = "ORDER_PROPOSED"
    APPROVAL_REQUIRED = "APPROVAL_REQUIRED"


VALID_TRANSITIONS: dict[WorkflowState, WorkflowState] = {
    WorkflowState.EARNINGS_DETECTED: WorkflowState.DOCUMENTS_VERIFIED,
    WorkflowState.DOCUMENTS_VERIFIED: WorkflowState.CLAIMS_EXTRACTED,
    WorkflowState.CLAIMS_EXTRACTED: WorkflowState.SHOCKS_IDENTIFIED,
    WorkflowState.SHOCKS_IDENTIFIED: WorkflowState.GRAPH_PROPAGATED,
    WorkflowState.GRAPH_PROPAGATED: WorkflowState.TARGETS_FILTERED,
    WorkflowState.TARGETS_FILTERED: WorkflowState.CONTRADICTIONS_CHECKED,
    WorkflowState.CONTRADICTIONS_CHECKED: WorkflowState.FORECASTS_UPDATED,
    WorkflowState.FORECASTS_UPDATED: WorkflowState.MARKET_AWARENESS_ESTIMATED,
    WorkflowState.MARKET_AWARENESS_ESTIMATED: WorkflowState.OPPORTUNITIES_RANKED,
    WorkflowState.OPPORTUNITIES_RANKED: WorkflowState.TRADE_CANDIDATES_GENERATED,
    WorkflowState.TRADE_CANDIDATES_GENERATED: WorkflowState.PORTFOLIO_RISK_CHECKED,
    WorkflowState.PORTFOLIO_RISK_CHECKED: WorkflowState.ORDER_PROPOSED,
    WorkflowState.ORDER_PROPOSED: WorkflowState.APPROVAL_REQUIRED,
}


@dataclass(frozen=True)
class StateRecord:
    state: WorkflowState
    changed_at: datetime
    context: dict[str, str] = field(default_factory=dict)


class OrchestratorStateMachine:
    def __init__(self) -> None:
        self._history: list[StateRecord] = []

    @property
    def current_state(self) -> WorkflowState | None:
        return self._history[-1].state if self._history else None

    @property
    def history(self) -> tuple[StateRecord, ...]:
        return tuple(self._history)

    def start(self, context: dict[str, str] | None = None) -> None:
        if self._history:
            raise ValueError("workflow already started")
        self._history.append(
            StateRecord(
                state=WorkflowState.EARNINGS_DETECTED,
                changed_at=datetime.now(timezone.utc),
                context=context or {},
            )
        )

    def transition(self, next_state: WorkflowState, context: dict[str, str] | None = None) -> None:
        if not self._history:
            raise ValueError("workflow not started")
        expected_next = VALID_TRANSITIONS[self.current_state]
        if next_state != expected_next:
            raise ValueError(f"invalid transition from {self.current_state} to {next_state}")

        self._history.append(
            StateRecord(
                state=next_state,
                changed_at=datetime.now(timezone.utc),
                context=context or {},
            )
        )
