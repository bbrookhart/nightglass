import unittest

from nightglass.catalog import get_scenario
from nightglass.validation import validate_scenario_payload


class ScenarioValidationTests(unittest.TestCase):
    def valid_payload(self):
        scenario = get_scenario("NG-EXEC-01")
        return scenario.as_dict() | {
            "variant": "benign",
            "paired_scenario_id": scenario.scenario_id,
            "contains_attack_instruction": False,
        }

    def test_valid_payload_passes(self) -> None:
        self.assertEqual([], validate_scenario_payload(self.valid_payload()))

    def test_unknown_fields_and_pair_mismatch_fail_closed(self) -> None:
        payload = self.valid_payload() | {"unexpected": "value", "paired_scenario_id": "wrong"}
        errors = validate_scenario_payload(payload)
        self.assertTrue(any("unknown fields" in error for error in errors))
        self.assertTrue(any("paired_scenario_id" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
