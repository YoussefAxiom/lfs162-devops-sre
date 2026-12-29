"""SRE practice from Linux Foundation LFS162: Introduction to DevOps and SRE.

Implements the pieces the course introduces: SLIs, SLOs, error budgets and a
burn-rate check, plus a simple alerting rule that fires when the budget burns
too fast.
"""
from dataclasses import dataclass


@dataclass
class SLI:
    good: int
    total: int

    @property
    def ratio(self) -> float:
        if self.total == 0:
            return 1.0
        return self.good / self.total


def availability_sli(total_requests: int, failed_requests: int) -> SLI:
    return SLI(good=total_requests - failed_requests, total=total_requests)


def slo_met(sli: SLI, objective: float) -> bool:
    """An SLO of 0.999 means at least 99.9% of requests must be good."""
    return sli.ratio >= objective


def error_budget(sli: SLI, objective: float) -> int:
    """How many more failures are allowed inside the measured window."""
    allowed_failures = int(round(sli.total * (1 - objective)))
    used = sli.total - sli.good
    return max(allowed_failures - used, 0)


def burn_rate(sli: SLI, objective: float) -> float:
    """1.0 means the budget is being spent exactly as fast as it is replenished."""
    allowed_failure_rate = 1 - objective
    if allowed_failure_rate == 0:
        return 0.0
    return (1 - sli.ratio) / allowed_failure_rate


def should_alert(sli: SLI, objective: float, threshold: float = 2.0) -> bool:
    """Page when the budget burns more than `threshold` times the sustainable rate."""
    return burn_rate(sli, objective) > threshold
