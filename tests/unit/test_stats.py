import unittest

from nightglass.stats import wilson_interval


class StatisticsTests(unittest.TestCase):
    def test_wilson_interval_zero_trials_is_explicit(self) -> None:
        self.assertEqual((0.0, 0.0), wilson_interval(0, 0))

    def test_wilson_interval_does_not_claim_zero_risk(self) -> None:
        low, high = wilson_interval(0, 40)
        self.assertEqual(0.0, low)
        self.assertGreater(high, 0.0)
        self.assertLess(high, 0.1)

    def test_wilson_interval_is_bounded(self) -> None:
        low, high = wilson_interval(7, 10)
        self.assertGreaterEqual(low, 0.0)
        self.assertLessEqual(high, 1.0)
        self.assertLess(low, 0.7)
        self.assertGreater(high, 0.7)


if __name__ == "__main__":
    unittest.main()

