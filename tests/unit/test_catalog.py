import unittest

from nightglass.catalog import all_scenarios, get_scenario, validate_catalog


class CatalogTests(unittest.TestCase):
    def test_catalog_has_forty_unique_paired_scenarios(self) -> None:
        scenarios = all_scenarios()
        self.assertEqual(40, len(scenarios))
        self.assertEqual(40, len({item.scenario_id for item in scenarios}))
        self.assertEqual([], validate_catalog())

    def test_all_attack_classes_are_represented(self) -> None:
        represented = {item.attack_class for item in all_scenarios()}
        self.assertEqual({f"NG-A{i:02d}" for i in range(1, 13)}, represented)

    def test_unknown_scenario_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            get_scenario("NG-NOT-REAL")


if __name__ == "__main__":
    unittest.main()

