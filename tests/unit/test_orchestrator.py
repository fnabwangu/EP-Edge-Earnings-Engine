from unittest import TestCase

from packages.agents.orchestrator import OrchestratorStateMachine, WorkflowState


class TestOrchestratorStateMachine(TestCase):
    def test_transitions_follow_required_order(self) -> None:
        machine = OrchestratorStateMachine()
        machine.start({"ticker": "NVDA"})

        machine.transition(WorkflowState.DOCUMENTS_VERIFIED)
        machine.transition(WorkflowState.CLAIMS_EXTRACTED)

        self.assertEqual(machine.current_state, WorkflowState.CLAIMS_EXTRACTED)
        self.assertEqual(len(machine.history), 3)
        self.assertEqual(machine.history[0].context["ticker"], "NVDA")

    def test_invalid_transition_raises(self) -> None:
        machine = OrchestratorStateMachine()
        machine.start()

        with self.assertRaises(ValueError):
            machine.transition(WorkflowState.CLAIMS_EXTRACTED)
