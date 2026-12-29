import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slo import Day, budget, burn_rate, read_days, verdict  # noqa: E402


class BudgetTests(unittest.TestCase):
    def test_a_perfect_month_keeps_the_whole_budget(self):
        days = [Day("2026-12-01", 10000, 0)] * 30
        result = budget(days, 99.9)
        self.assertAlmostEqual(result["allowed_failures"], 300.0)
        self.assertAlmostEqual(result["remaining_failures"], 300.0)
        self.assertFalse(result["exhausted"])

    def test_spending_the_whole_budget_exhausts_it(self):
        days = [Day("2026-12-01", 10000, 100)] * 3   # 300 failures against 30 requests*10000
        result = budget(days, 99.9)
        self.assertTrue(result["exhausted"])

    def test_success_rate_is_requests_minus_failures(self):
        day = Day("2026-12-01", 1000, 10)
        self.assertAlmostEqual(day.success_rate, 99.0)

    def test_zero_requests_is_not_a_division_error(self):
        self.assertEqual(Day("2026-12-01", 0, 0).success_rate, 100.0)
        self.assertEqual(budget([Day("2026-12-01", 0, 0)], 99.9)["success_rate"], 100.0)

    def test_burn_rate_of_one_means_exactly_the_budget(self):
        days = [Day("2026-12-01", 100000, 100)]      # 0.1% failures against a 99.9% SLO
        self.assertAlmostEqual(burn_rate(days, 99.9), 1.0)

    def test_burn_rate_of_ten_is_a_stop(self):
        days = [Day("2026-12-01", 100000, 1000)]     # 1% failures, ten times the budget
        self.assertAlmostEqual(burn_rate(days, 99.9), 10.0)
        self.assertEqual(verdict(10.0), "stop releases - the budget is being spent faster than it can be replaced")

    def test_verdict_bands(self):
        self.assertTrue(verdict(0.5).startswith("healthy"))
        self.assertTrue(verdict(1.5).startswith("watch"))
        self.assertTrue(verdict(5).startswith("page"))
        self.assertTrue(verdict(50).startswith("stop"))

    def test_the_shipped_file_is_readable_and_has_a_bad_day(self):
        days = read_days(ROOT / "data" / "requests.csv")
        self.assertGreaterEqual(len(days), 28)
        self.assertTrue(any(day.failures > 30 for day in days), "the file should contain the planted bad day")

    def test_the_shipped_file_misses_the_slo(self):
        days = read_days(ROOT / "data" / "requests.csv")
        result = budget(days, 99.9)
        self.assertLess(result["success_rate"], 99.9)


if __name__ == "__main__":
    unittest.main()
