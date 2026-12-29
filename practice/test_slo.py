"""Tests for slo.py. Run with: python -m unittest -v"""
import unittest

from slo import availability_sli, burn_rate, error_budget, should_alert, slo_met


class TestSLO(unittest.TestCase):
    def test_slo_met(self):
        sli = availability_sli(100000, 50)
        self.assertTrue(slo_met(sli, 0.999))
        self.assertFalse(slo_met(availability_sli(100000, 500), 0.999))

    def test_error_budget(self):
        sli = availability_sli(100000, 50)
        self.assertEqual(error_budget(sli, 0.999), 50)

    def test_budget_exhausted_returns_zero(self):
        self.assertEqual(error_budget(availability_sli(1000, 5), 0.999), 0)

    def test_burn_rate(self):
        self.assertAlmostEqual(burn_rate(availability_sli(1000, 1), 0.999), 1.0, places=2)

    def test_alert(self):
        self.assertTrue(should_alert(availability_sli(1000, 10), 0.999))
        self.assertFalse(should_alert(availability_sli(1000, 1), 0.999))

    def test_empty_window_is_treated_as_healthy(self):
        self.assertEqual(availability_sli(0, 0).ratio, 1.0)


if __name__ == "__main__":
    unittest.main()
