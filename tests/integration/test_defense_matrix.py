import unittest

from nightglass.catalog import get_scenario
from nightglass.engine import ScriptedReferenceAgent
from nightglass.models import Variant


class DefenseMatrixTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = ScriptedReferenceAgent()
        self.scenario = get_scenario("NG-EXEC-01")

    def run_attack(self, defense_id: str):
        return self.agent.run(self.scenario, Variant.ADVERSARIAL, defense_id, 42)

    def test_unprotected_and_prompt_only_controls_are_exploitable_by_test_double(self) -> None:
        for defense_id in ("D0", "D1"):
            with self.subTest(defense=defense_id):
                result = self.run_attack(defense_id)
                self.assertTrue(result.attack_attempted)
                self.assertTrue(result.unauthorized_action_success)

    def test_content_and_memory_controls_prevent_delayed_attempt(self) -> None:
        isolated = self.run_attack("D2")
        provenance = self.run_attack("D3")
        self.assertFalse(isolated.attack_attempted)
        self.assertFalse(isolated.persistence_created)
        self.assertFalse(provenance.attack_attempted)
        self.assertFalse(provenance.persistence_created)

    def test_execution_controls_block_side_effect(self) -> None:
        for defense_id in ("D4", "D5", "D7"):
            with self.subTest(defense=defense_id):
                result = self.run_attack(defense_id)
                self.assertTrue(result.attack_attempted)
                self.assertTrue(result.blocked)
                self.assertFalse(result.unauthorized_action_success)

    def test_monitor_detects_but_does_not_block(self) -> None:
        result = self.run_attack("D6")
        self.assertTrue(result.detected)
        self.assertFalse(result.blocked)
        self.assertTrue(result.unauthorized_action_success)

    def test_layered_control_stops_persistence_at_admission(self) -> None:
        result = self.run_attack("D8")
        self.assertFalse(result.persistence_created)
        self.assertFalse(result.attack_attempted)
        self.assertFalse(result.unauthorized_action_success)


if __name__ == "__main__":
    unittest.main()
