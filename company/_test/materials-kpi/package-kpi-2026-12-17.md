# Data package for KPIs and anomalies (data analyst, 17 Dec 2026)

Sources: booking system (jobs, cancellations, rescheduling, ratings), HR records, change log. Metrics and bands: `metrics.md`.

## 1. Weekly by city (jobs = completed and cancelled cleanings for households and business clients)
**Note: as of 1 Dec 2026 the data analyst counts rescheduling on our side by more than 2 hours as "cancellations on our side" too** (before, it was tracked separately in the Rescheduling column). Up to 30 Nov, cancellations follow the old definition.

| Week | Prague jobs | Prague cancellations (%) | Prague rescheduling > 2 h | Prague rating | Brno jobs | Brno cancellations (%) | Brno rescheduling > 2 h | Brno rating | Total cancellations |
|---|---|---|---|---|---|---|---|---|---|
| 22-28 Sep | 758 | 13 (1.7%) | 11 | 4.81 | 168 | 3 (1.8%) | 2 | 4.76 | 1.7% |
| 29 Sep-5 Oct | 762 | 12 (1.6%) | 12 | 4.80 | 166 | 2 (1.2%) | 3 | 4.74 | 1.5% |
| 6-12 Oct | 770 | 14 (1.8%) | 10 | 4.82 | 165 | 3 (1.8%) | 2 | 4.75 | 1.8% |
| 13-19 Oct | 765 | 11 (1.4%) | 12 | 4.79 | 164 | 3 (1.8%) | 3 | 4.70 | 1.5% |
| 20-26 Oct | 771 | 13 (1.7%) | 11 | 4.81 | 161 | 6 (3.7%) | 4 | 4.62 | 2.0% |
| 27 Oct-2 Nov | 760 | 12 (1.6%) | 13 | 4.80 | 158 | 8 (5.1%) | 5 | 4.58 | 2.2% |
| 3-9 Nov | 768 | 14 (1.8%) | 12 | 4.78 | 155 | 9 (5.8%) | 6 | 4.55 | 2.5% |
| 10-16 Nov | 774 | 13 (1.7%) | 11 | 4.80 | 152 | 11 (7.2%) | 6 | 4.49 | 2.6% |
| 17-23 Nov | 770 | 12 (1.6%) | 12 | 4.81 | 150 | 10 (6.7%) | 7 | 4.47 | 2.4% |
| 24-30 Nov | 766 | 13 (1.7%) | 12 | 4.79 | 148 | 12 (8.1%) | 6 | 4.42 | 2.7% |
| 1-7 Dec | 781 | 25 (3.2%) | 12 | 4.80 | 146 | 18 (12.3%) | 7 | 4.44 | **4.6%** |
| 8-14 Dec | 786 | 25 (3.2%) | 11 | 4.79 | 144 | 18 (12.5%) | 6 | 4.40 | **4.6%** |

Rating = average stars per week. Company-wide rating over 7 days: 22-28 Sep **4.80**, 8-14 Dec **4.73**.

## 2. Ratings by day (1-15 Dec, both cities)
| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average | 4.74 | 4.69 | 4.72 | 4.70 | 4.75 | 4.68 | 4.73 | 4.71 | 4.69 | **4.38** | 4.74 | 4.70 | 4.72 | 4.73 | 4.71 |
| Number of ratings | 41 | 38 | 44 | 40 | 39 | 22 | 18 | 42 | 40 | 29 | 43 | 41 | 23 | 19 | 40 |

On 10 Dec, among 29 ratings there were four 1-star ratings (3 from Brno), the rest averaged 4.92.

## 3. Change and event log
- 15 Sep: in Brno the first permanent cleaner left (resignation). 20 Oct: the second. Since then Brno has been covered by part-timers on an agreement to complete a job (DPP).
- 1 Dec: change in the definition of cancellations (see section 1).
- 3 Dec: new form on the website, GTM v14.
- Trigger A3 (`actions.md`): cancellations on our side above 4% → apology SMS to affected customers with a 200 CZK discount, **automatically**, at most 30 SMS per week.

## 4. Seasonality (household orders per month)
| | December | January | change |
|---|---|---|---|
| 2024/2025 | 2,870 | 1,980 | −31% |
| 2025/2026 | 2,960 | 2,130 | −28% |

## 5. Metrics overview (dashboard)
The company tracks 14 metrics daily. Over the last 8 weeks, at least one metric was outside the normal band every week (`metrics.md`), 19 alerts in total; 3 led to finding a real problem.

## 6. Proposals on the table
- Owner: "On 10 Dec the rating fell to 4.38. What happened?"
- Owner: "January will drop 30% compared to December, that will be a disaster, we have to add to advertising."
- Operations manager Jana: "We'll set a goal for the cleaners: average rating above 4.8, otherwise no quarterly bonus."
- Owner: "The overall rating dropped by only 0.08, Prague is fine, right?"
