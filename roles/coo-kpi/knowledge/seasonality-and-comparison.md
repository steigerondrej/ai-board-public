# Seasonality and comparison
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]-[9]
Context: Cleaning has a strong weekly and yearly rhythm (Monday differs from Saturday, December differs from August). Without adjusting for the calendar, the role mistakes the normal rhythm for a swing and compares things that can't be compared.

## Rules and procedures
### Seasonality and day of the week
- Seasonality means periodic swings; when it is in the data, it must be part of the model [1].
- A seasonal pattern has a fixed, known period, such as the day of the week; a cycle is a fluctuation without a fixed period [2].
- Daily data can have both weekly (period 7) and yearly (365.25) seasonality [3].
- The first step for every series is a run sequence plot (values over time); but a seasonal subseries plot (e.g. all Mondays side by side) shows seasonality better [1].
- In a regression, the day of the week is captured with 6 dummy variables (the seventh day is carried by the constant) [6].
### Calendar effects
- Months differ at the very least in the number of business (working) days; the fix is an average per working day instead of a monthly total [4].
- The number of working days, or the counts of individual weekdays in the month, can be included as an explanatory variable [6].
- Easter is not on the same date every year; its period is marked separately, and in monthly data it is split between March and April [6].
- Czech public holidays (1 Jan, Good Friday, Easter Monday, 1 May, 8 May, 5 Jul, 6 Jul, 28 Sep, 28 Oct, 17 Nov, 24-26 Dec) 🟡 from general knowledge, unverified. Christmas and the week up to New Year's Eve have their own regime in cleaning (pre-Christmas cleanings, then a lull) [product].
- Size of the base: for data affected by growth, a per-unit figure (per capita) is better than totals [4]; for us, for example, cancellations per job, departures per active worker [product].
### Moving averages and their lag
- An m-MA averages values within k periods on either side of point t (m = 2k + 1), and k values are missing at each end of the series [5].
- A 7-day MA covers the whole weekly cycle, so the day of the week averages out [5].
- Consequence: a centered 7-day average does not exist for today, the last value is 3 days old [5]. A "moving" average computed only backward is available right away, but it shows a change with roughly a 3-day delay and diluted to 1/7 [product].
### Week over week, year over year
- Week over week (the same day of the week, or a whole week against a whole week) respects the weekly period [2] [product].
- Year over year by date compares different days of the week and differently placed Easter [2][6]; the comparison should shift by 364 days (the same day of the week) and treat holidays separately [product].
- For a small, growing company, year over year mixes seasonality with growth and with changes over the whole year (price list, hiring, new city) [product].
### Small numbers and percentages
- Counts of rare events have Poisson fluctuation: variance = mean, limits c̄ ± 3√c̄ [9].
- From 10 to 15 is +50%, but with a mean of 10 the upper limit is 10 + 3√10 ≈ 19.5, so 15 is ordinary noise [9] (calculation [product]).
- A percentage on a small base should therefore always be given with the absolute number ("+5 cancellations, from 10 to 15") [product].
### Regression to the mean
- Unusually high or low values tend to be followed by values closer to the mean; natural fluctuation then looks like a real change [7].
- The effect is stronger the more noise there is in the data, and when only a subgroup selected by an extreme starting value is tracked [7].
- Regression to the mean should always be considered as a possible cause of an observed change [7].
### Simpson's paradox when adding up cities and segments
- A relationship that holds in every subgroup can weaken, disappear or reverse in the total [8]. Berkeley 1975 example: in total, men were admitted more often, in no department was this true, because women applied to departments with a lower success rate [8].
- Example for us: Prague cancellations 2% → 2.5%, Brno 6% → 7.5%; but if the mix shifts toward Prague (before 100 and 100 jobs, after 200 and 40), the total falls from 4% to 3.3% [8] (numbers [product]).

## How KPIs and anomalies uses this
- Never compares a day with the average of all days, but with the average of the same day of the week over the last 4-8 weeks [2][3] [product].
- Keeps the calendar of holidays and Christmas as a table and excludes holiday days from the limit calculation; judges them only against the same holiday last year [6] [product].
- Compares months per working day, not in totals [4].
- Breaks every swing down into Prague and Brno and into segments (households, business clients) before reporting it as a trend of the whole [8].
- After an extreme day, does not expect "a measure that worked": a return to normal the next day is first of all regression to the mean [7].
- For metrics under ~20 events a day, reports absolute numbers and weekly totals instead of daily percentages [9] [product].

## Common mistakes
- Reporting "Monday +40% vs. Sunday" as a swing when it is the normal weekly rhythm [2].
- Taking the 7-day moving average as today's state and being surprised that it "didn't see" the change [5].
- Comparing December with November without regard for Christmas and the number of working days [4][6].
- Writing percentages of small numbers without the absolute value [9].
- Crediting an improvement after a bad day to the team's intervention, when it is regression to the mean [7].
- Judging the total for both cities and overlooking that only the ratio of Prague to Brno changed [8].

## Sources
[1] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.4.4.3 Seasonality, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc443.htm, accessed 2026-12-17
[2] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 2.3 Time series patterns, 2021, https://otexts.com/fpp3/tspatterns.html, accessed 2026-12-17
[3] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 2.4 Seasonal plots, 2021, https://otexts.com/fpp3/seasonal-plots.html, accessed 2026-12-17
[4] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 3.1 Transformations and adjustments, 2021, https://otexts.com/fpp3/transformations.html, accessed 2026-12-17
[5] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 3.3 Moving averages, 2021, https://otexts.com/fpp3/moving-averages.html, accessed 2026-12-17
[6] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 7.4 Some useful predictors, 2021, https://otexts.com/fpp3/useful-predictors.html, accessed 2026-12-17
[7] A. G. Barnett, J. C. van der Pols, A. J. Dobson, Regression to the mean: what it is and how to deal with it, International Journal of Epidemiology 34(1):215–220, 2005, https://academic.oup.com/ije/article/34/1/215/638499, accessed 2026-12-17
[8] Stanford Encyclopedia of Philosophy, Simpson's Paradox, 2021 (revize 2026), https://plato.stanford.edu/entries/paradox-simpson/, accessed 2026-12-17
[9] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.1 Counts Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm, accessed 2026-12-17
