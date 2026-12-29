# Status

| item | status | evidence |
| --- | --- | --- |
| LFS162 badge issued | done | Credly page, issued 29 December 2026 |
| Badge record | done | `badge/badge.json`, checked in CI |
| SLO / error-budget tool | done | `src/slo.py`, runs on `data/requests.csv` |
| Tests | done | 9 tests, run in CI on every push |
| Badge on LinkedIn Licenses & Certifications | **not done here** — the LinkedIn account is handled by another agent | hand over: the Credly URL above |
| Skills on LinkedIn | **not done here** | suggested: DevOps, Site Reliability Engineering, Kubernetes, CI/CD, Observability |

The course itself is theory plus this one practical piece. Nothing here claims a lab environment, a cluster, or a deployment that did not happen.

## Mastery

| level | state | evidence |
| --- | --- | --- |
| Uploaded | done | this repository: badge record and the SLO tool |
| Explained | done | the README explains the error budget and the burn rate with the real output on 28 days of data |
| Practiced | done | `src/slo.py` runs on a real file and exits non-zero when the budget is gone |
| Mastered | **not claimed** | would need the tool pointed at a real service's metrics and a decision actually changed by it |
