#!/usr/bin/env python3
"""Error budgets and burn rate, from a CSV of request counts.

    python3 src/slo.py                      # uses data/requests.csv and the SLO below
    python3 src/slo.py --target 99.9 --window-days 30

This is the arithmetic an SRE team argues about: how much unreliability the SLO
allows, how much has been spent, and how fast it is being spent right now. The
numbers come from a synthetic file; the rules are the real ones.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Day:
    day: str
    requests: int
    failures: int

    @property
    def success_rate(self) -> float:
        return 100.0 * (self.requests - self.failures) / self.requests if self.requests else 100.0


def read_days(path: Path) -> list[Day]:
    with path.open(newline="", encoding="utf-8") as handle:
        return [Day(row["day"], int(row["requests"]), int(row["failures"])) for row in csv.DictReader(handle)]


def budget(days: list[Day], target: float) -> dict:
    requests = sum(day.requests for day in days)
    failures = sum(day.failures for day in days)
    allowed_failures = requests * (100.0 - target) / 100.0
    spent = failures
    remaining = allowed_failures - spent
    return {
        "days": len(days),
        "requests": requests,
        "failures": failures,
        "success_rate": 100.0 * (requests - failures) / requests if requests else 100.0,
        "allowed_failures": allowed_failures,
        "spent_failures": spent,
        "remaining_failures": remaining,
        "remaining_pct": 100.0 * remaining / allowed_failures if allowed_failures else 0.0,
        "exhausted": remaining <= 0,
    }


def burn_rate(days: list[Day], target: float) -> float:
    """How fast the budget is going: 1.0 means it lasts exactly the window."""
    if not days:
        return 0.0
    requests = sum(day.requests for day in days)
    failures = sum(day.failures for day in days)
    if requests == 0:
        return 0.0
    observed_failure_rate = failures / requests
    allowed_failure_rate = (100.0 - target) / 100.0
    if allowed_failure_rate == 0:
        return float("inf")
    return observed_failure_rate / allowed_failure_rate


def verdict(rate: float) -> str:
    if rate < 1:
        return "healthy - the budget lasts longer than the window"
    if rate < 2:
        return "watch - the budget runs out inside the window"
    if rate < 10:
        return "page - burn is high enough to exhaust the budget in days"
    return "stop releases - the budget is being spent faster than it can be replaced"


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Error budget and burn rate for an SLO.")
    parser.add_argument("--csv", type=Path, default=root / "data" / "requests.csv")
    parser.add_argument("--target", type=float, default=99.9, help="SLO target as a percentage")
    parser.add_argument("--window-days", type=int, default=30)
    args = parser.parse_args()

    days = read_days(args.csv)
    result = budget(days, args.target)
    rate = burn_rate(days, args.target)

    print(f"SLO {args.target}% over {args.window_days} days, measured on {result['days']} days of data")
    print(f"requests {result['requests']}  failures {result['failures']}  success {result['success_rate']:.3f}%")
    print(f"allowed failures {result['allowed_failures']:.1f}  spent {result['spent_failures']}  "
          f"remaining {result['remaining_failures']:.1f} ({result['remaining_pct']:.1f}%)")
    print(f"burn rate {rate:.2f}x  -> {verdict(rate)}")
    return 1 if result["exhausted"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
