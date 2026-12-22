# Role card: KPIs and anomalies

What the role rests on, so every recommendation can be traced back to its source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (32 sources: NIST/SEMATECH e-Handbook, Wheeler, Hyndman and Athanasopoulos FPP3, IHI, BMJ Quality & Safety, AHRQ PSNet, Journal of Management Information Systems, JMDE, university courses) are in the chapters.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-17

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | Common and special cause variation | Don't react to noise, do react to a signal | Shewhart, Deming; NIST | spike-vs-noise |
| 2 | Limits from the metric's own history | XmR: mean ± 2.66 × average moving range; for proportions by count | NIST, Wheeler | spike-vs-noise |
| 3 | A signal can be a run, not just one point | 8 points on one side of the mean | NIST, Wheeler | spike-vs-noise |
| 4 | More metrics and rules = more false alarms | 3σ: 1 in 371 points; all rules: 1 in 92 | NIST | spike-vs-noise |
| 5 | Compare with the same period and day | Season, day of the week, holidays | Hyndman and Athanasopoulos (FPP3) | seasonality-and-comparison |
| 6 | Group totals can mislead | Split by city and segment | Simpson's paradox | seasonality-and-comparison |
| 7 | Breakdown and change timeline before the cause | Where and since when it changed | [product], IHI | root-cause-search |
| 8 | 5 Whys has limits | One line of causes, depends on who is asking | Card, BMJ QS 2017 | root-cause-search |
| 9 | Operational definition and a break in the series | A changed definition = a non-comparable series | Deming (🟡), [product] | metric-definitions-and-data-quality |
| 10 | The measure a target is built on gets bent | Watch out for targets and bonuses tied to metrics | Campbell (JMDE 2011), Goodhart (🟡) | metric-definitions-and-data-quality |

## Unverified claims 🟡
- List of Czech holidays; upper limit of the moving range chart 3.268; Deming's operational definition and ASQ on root cause analysis (websites block reading); ISO/IEC 25012; Goodhart's original wording.

## Sources
Full citations with URLs and access dates are in the handbook chapters.
