# Fluctuation vs. noise
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]-[9]
Context: At a cleaning company with dozens of jobs a day, the numbers move on their own. The role must be able to tell when a movement is just normal fluctuation and when it is worth looking for a cause, otherwise the team chases ghosts or misses a real problem.

## Rules and procedures
### Two kinds of variability
- Deming splits performance variation into common causes (built into the system) and special causes (outside the system); he gives 94% common and 6% special as the usual ratio [8].
- A control chart sets limits so that no "assignable cause" is searched for where only chance is at work; a process is "in control" when all points are inside the limits and form a random pattern [1].
- Points inside the limits do not yet prove stability: a non-random pattern (runs, trends) is a signal too [1].
### Shewhart limits and the Western Electric rules
- The standard is k = 3, so limits are mean ± 3σ ("3-sigma chart") [2].
- WECO rules: 1 point beyond 3σ; 2 of the last 3 beyond 2σ; 4 of the last 5 beyond 1σ (always on the same side); 8 consecutive points on one side of the center line [2].
- Additional trend rules: 6 points in a row rising or falling; 14 points in a row alternating up and down [2].
- The price of sensitivity: with the 3σ rule alone a false alarm comes on average once every 371 points, with all WECO rules roughly once every 92 points [2]. Wheeler gives the same orders of magnitude: 370 points for 3σ, 91 for all four rules [6][7].
- 2σ limits are not a shortcut to sensitivity: a false alarm on average every 22 points, so roughly 4× more often than with all WECO rules [6].
### XmR chart (individual daily values)
- Limits = mean ± 3 × MR̄ / 1.128, where MR̄ is the average moving range (the difference between two consecutive days); 3 / 1.128 ≈ 2.66, so limits = mean ± 2.66 × MR̄ [3].
- Example: mean 80 orders a day, MR̄ = 10 → limits 53.4 to 106.6 [3] (calculation [product]).
- σ should not be computed as a global standard deviation of all the data; Wheeler calls this a faulty procedure that inflates the limits [6].
- The data do not need a normal distribution for 3-sigma limits to work; Wheeler rejects transforming the data before analysis [7].
- Upper limit of the moving range chart 3.268 × MR̄ 🟡 from general knowledge, unverified.
### p-chart for proportions (cancellations on our side)
- Limits = p̄ ± 3√(p̄(1 − p̄)/n), where n is the number of jobs that day [4]; so the limits change every day with n and are wider at smaller n (follows from the formula [4]).
- Example: p̄ = 3% cancellations. With 40 jobs the upper limit is 11.1%, with 200 jobs 6.6%; the lower limit comes out negative, so there is none [4] (calculation [product]).
### Event counts (complaints, departures)
- c-chart: limits c̄ ± 3√c̄, because for the Poisson distribution the mean equals the variance; a negative lower limit = no lower limit [5].
- Example: an average of 4 complaints a day → upper limit 10 [5] (calculation [product]).
### One day vs. a run of days
- One point beyond 3σ is a signal of a big change, but only one in ~371 points will be beyond the limit even without a change [2]. A run of 8 points on one side of the mean catches a smaller, lasting shift [2][6].
- The brief "7 days in a row above the mean": NIST and Wheeler give 8 points [2][6]; a variant with 7 points is used in practice 🟡 from general knowledge, unverified.
### Many metrics at once
- With m independent tests at level α, the chance of at least one false alarm is 1 − (1 − α)^m; for 20 tests at α = 0.05 that is about 64% [9].
- For charts the same applies over time: every new point is a new test and the combined risk is much larger than the risk of a single point [6].
- Example: 10 metrics a day with the 3σ rule ≈ 10/371 = 0.027 alarms a day, so about 1 false one a month; with all WECO rules ≈ 3 a month [2] (calculation [product]).

## How KPIs and anomalies uses this
- For daily orders and job counts by city it keeps an XmR chart (Prague and Brno separately), with limits from the last 20-30 normal days [product].
- It tracks cancellations on our side with a p-chart with daily n; "5 cancellations" at 40 jobs and at 200 jobs are judged completely differently [4].
- It counts complaints and departures as counts (c-chart), because they are rare events [5].
- It reacts to an alarm according to its strength: 1 point beyond 3σ = look right away for a specific event that day; a run of 8 points = look for a process change (new price list, new hire, new channel) [2][6].
- With 10+ metrics it reports only the 3σ rule and runs; the other WECO rules only on 2-3 main metrics, so the number of false alarms stays around one a month [2][9] [product].
- It changes nothing: it reports the signal, an estimate of the cause and its confidence, and leaves the decision to people.

## Common mistakes
- Treating every movement within the limits as news ("yesterday −12%") and looking for a cause; it is normal variability [1][8].
- Computing limits from the global standard deviation or using 2σ; both lead to a flood of false alarms [6].
- Judging the cancellation share without regard to the number of jobs that day [4].
- Turning on all WECO rules on all metrics and then ignoring the alarms because there are too many; Wheeler writes that an excess of false alarms kills charts [6].
- Recomputing limits after every swing, so that a real shift "disappears" into the new limits [product].
- Mixing Prague and Brno into one chart when they have a different level [product].

## Sources
[1] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.1 What are Control Charts?, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm, accessed 2026-12-17
[2] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts?, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm, accessed 2026-12-17
[3] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2.2 Individuals Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm, accessed 2026-12-17
[4] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.2 Proportions Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm, accessed 2026-12-17
[5] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.1 Counts Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm, accessed 2026-12-17
[6] Donald J. Wheeler (SPC Press), Contra Two Sigma: The consequences of using the wrong limits, 2013, https://www.spcpress.com/pdf/DJW255.pdf, accessed 2026-12-17
[7] Donald J. Wheeler (SPC Press), Are You Sure We Don't Need Normally Distributed Data?, 2010, https://www.spcpress.com/pdf/DJW220.pdf, accessed 2026-12-17
[8] University of Oklahoma (J. L. Mendoza), Excerpts from Deming's Out of the Crisis (W. E. Deming, 1986), https://ou.edu/faculty/M/Jorge.L.Mendoza-1/DEMIN.htm, accessed 2026-12-17
[9] Colorado State University (K. L. Henry), PSY 652: Multiple comparisons, the family-wise error problem, b. r., https://psy652.colostate.edu/site-guide/multiple-comparisons.html, accessed 2026-12-17
