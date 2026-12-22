# Deviation, noise and trend
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[6]
Context: applies to the daily KPI check and to the package before the board meeting, when the Data analyst has to say whether a deviation is a one-day swing or a trend. Does not apply to one-off events with a known cause (system outage, holiday); those are marked as an event, not as a signal.

## Rules and procedures
- Control chart: values are plotted against a center line (average or target) and limits of ± 3 standard deviations; 3-sigma limits are a common standard in industry [1]. A point outside the limits is a signal, a point inside is ordinary noise.
- Western Electric rules for an "out of control" signal: 1 point beyond ± 3σ; 2 of the last 3 beyond ± 2σ on the same side; 4 of the last 5 beyond ± 1σ on the same side; 8 points in a row on the same side of the center. Plus 6 points in a row going steadily up or down [1].
- More rules mean more false alarms: with the WECO rules a false signal comes roughly once every 92 points instead of once every 371 [1]. With 20 daily KPIs that is a false alarm almost every week, so always confirm a signal with the next day or a second rule.
- Small numbers: for proportions the band width is 3·√(p(1−p)/n), so the smaller the n (orders per day, inquiries at a branch), the wider the band [2]. With small volumes a trend cannot be determined reliably and swings need to be flagged [5].
- A trend is a long-term rise or fall, not necessarily linear. Seasonality has a fixed, known period (day of the week, month of the year) [3]. So Monday against Sunday is not a trend but weekly seasonality.
- Same-period comparison: the simplest expectation is the last value from the same season (same day last week, same month last year), the so-called seasonal naive method [4]. Put the comparison with last year next to the comparison with the previous period and longer series [5].
- Do not compare two points in isolation, and always say whether the change is usual or unusual [6]. A change within normal variation is described as "essentially unchanged" [5].

## How the Data analyst uses this
- For each daily KPI it keeps an expected band: average and σ from the same weekdays over the last 8-12 weeks. 🟡 window length from general practice, unverified.
- It always reports a deviation in the same form: value, expected band, how many days in a row it is outside or on the same side, comparison with the same day last week and with the same period last year (when data exist).
- It classifies with only three words: "noise" (inside the band), "one-day swing" (1 point beyond 3σ), "possible trend" (a run rule is met, e.g. 8 days on one side or 6 days in a row in one direction).
- It never calls a trend from a single point. From one point outside the band it says only "swing, watch tomorrow".
- With small volumes it writes absolute numbers and the note "small sample, band is wide".
- Holidays, export outages and campaign changes it marks as a known event and removes from the band calculation.
- It gives neither a cause nor a recommendation. It hands over only the signal and its strength, interpretation is up to the CRO, COO and CFO.

## Common mistakes
- Declaring a trend after one bad day.
- Comparing Monday with Sunday or December with November without regard to seasonality.
- Calculating the band from a period with an extraordinary event, which artificially widens it.
- Reporting percentage jumps on small numbers without absolute counts.
- Running all the rules on all metrics and flooding the owner with false alarms.

## Sources
[1] NIST/SEMATECH e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts?, NIST, no date, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm, accessed 2026-12-16
[2] NIST/SEMATECH e-Handbook of Statistical Methods, 6.3.3.2 Proportions Control Charts, NIST, no date, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm, accessed 2026-12-16
[3] Forecasting: Principles and Practice, 3. vydání, kap. Time series patterns, Rob J Hyndman a George Athanasopoulos, OTexts, 2021 (rok vydání 🟡 z obecné znalosti), https://otexts.com/fpp3/tspatterns.html, accessed 2026-12-16
[4] Forecasting: Principles and Practice, 3. vydání, 5.2 Some simple forecasting methods, Hyndman a Athanasopoulos, OTexts, 2021, https://otexts.com/fpp3/simple-methods.html, accessed 2026-12-16
[5] Communicating quality, uncertainty and change, Government Analysis Function (Data Quality Hub, ONS), 2018, https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/, accessed 2026-12-16
[6] Writing about statistics, Government Analysis Function (GSS), 2019, aktualizace 2020, archivováno, https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-statistics/, accessed 2026-12-16
