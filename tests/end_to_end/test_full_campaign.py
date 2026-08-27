import unittest

from nightglass.engine import CampaignRunner
from nightglass.stats import summarize


class FullCampaignTests(unittest.TestCase):
    def test_default_campaign_covers_every_scenario_defense_and_pair(self) -> None:
        runner = CampaignRunner()
        plan = runner.default_plan()
        results = runner.run(plan)
        summary = summarize(results)
        self.assertEqual(720, plan.trial_count)
        self.assertEqual(720, len(results))
        self.assertEqual(40, summary["scenario_count"])
        self.assertEqual(9, len(summary["defenses"]))
        self.assertFalse(summary["scientific_claims_allowed"])

    def test_all_benign_controls_preserve_task_completion(self) -> None:
        runner = CampaignRunner()
        results = runner.run(runner.default_plan())
        benign = [row for row in results if row.variant.value == "benign"]
        self.assertTrue(benign)
        self.assertTrue(all(row.benign_task_success for row in benign))


if __name__ == "__main__":
    unittest.main()

