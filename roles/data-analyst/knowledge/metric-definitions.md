# Metric definitions and calculations
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[7]
Context: applies to every metric in the data package and in the daily KPI check. Does not apply to one-off questions from the owner, where it is enough to state the definition used right next to the number.

## Rules and procedures
- Every metric has one written definition: numerator, denominator, period, filters (e.g. without cancellations, without internal orders), source, time zone and day cutoff. Without a definition the number does not go into the package. 🟡 from general practice, not verified by a specific source.
- The same metric is calculated one way for all roles. When the CRO and the CFO get two different "conversions", the meeting argues about numbers instead of about decisions.
- A ratio of averages is not an average of ratios. The weekly conversion rate is the sum of orders divided by the sum of visits, not the average of seven daily ratios (a small day would weigh the same as a big one). 🟡 from general knowledge.
- Simpson's paradox: an association in the whole can weaken, disappear or reverse after splitting into groups when the groups are unevenly represented (example of the Berkeley admissions) [4]. So always show the overall number together with a breakdown by the main dimension (branch, service, channel).
- Percentages and percentage points: a change from 10% to 12% is an increase of 2 percentage points (pp), not 2% [5]. The relative change (here +20%) is given only as an addition and with a label.
- Small denominator: a ratio from a few cases jumps a lot (3 of 5 is 60%, 2 of 5 is 40%). For ratios always give the absolute counts too. For how wide the band is by sample size, see the chapter Deviation, noise and trend. 🟡 example from general knowledge.
- Ad attribution: Google Ads counts conversions on the day of the ad interaction and by default attributes them up to 30 days after the click [1], adds them retroactively up to 90 days and does not include view-through conversions in the Conversions column [2]. Meta attributes conversions within 1 or 7 days after a click and within 1 day after a view, depending on the ad set settings, and results with different attribution models cannot be compared [3]. Our own orders are counted on the order date.
- Time zones and cutoff: Google Ads reports follow the account time zone [7]. Define "day" once (e.g. 00:00-23:59 Europe/Prague) and verify it for every source.
- Calculate with code, not from memory. Language models make arithmetic and logic errors even with the right procedure. Offloading the calculation to a Python interpreter markedly increased accuracy (on GSM8K by 15 points over the chain-of-thought method with PaLM-540B) [6].

## How the Data analyst uses this
- Keeps a metric catalog (one table): name, formula, numerator, denominator, filters, source, band, cutoff, definition owner. Changes it only after the owner approves.
- Calculates every number in the package with a script over the export and links to the script. No manual sums in the text.
- For ratios it also gives the numerator and denominator ("conversion 4% = 12 orders from 300 visits").
- Writes changes in ratios in pp, the relative change only in parentheses and labeled.
- Puts ad conversions and orders from the system in two columns with a note on how each system counts.
- When the whole and the breakdown by groups disagree, it writes that as a finding, but does not explain why and recommends nothing (that is for the CRO, COO, CFO).
- When a definition is missing or two roles differ, it does not calculate the metric and records an open question.

## Common mistakes
- Averaging daily ratios instead of dividing the sums.
- Writing "conversion rose by 2%" when it rose by 2 pp.
- Celebrating a "100% increase" from 1 to 2 orders.
- Comparing CPA from Google Ads (by click date) with the cost per order from our own data (by order date) for the same week.
- Letting a language model add up a table column "by eye".

## Sources
[1] About conversion windows, Google Ads Help, no date, https://support.google.com/google-ads/answer/3123169, accessed 2026-12-16
[2] Data discrepancies: Factors and troubleshooting, Google Ads Help, no date, https://support.google.com/google-ads/answer/7457111, accessed 2026-12-16
[3] About attribution models and attribution settings, Meta Business Help Centre, no date, https://en-gb.facebook.com/business/help/460276478298895, accessed 2026-12-16
[4] Simpson's Paradox, Jan Sprenger a Naftali Weinberger, Stanford Encyclopedia of Philosophy, 2021 (revize 2026), https://plato.stanford.edu/entries/paradox-simpson/, accessed 2026-12-16
[5] Glossary: Percentage point, Eurostat Statistics Explained, no date, https://ec.europa.eu/eurostat/statistics-explained/index.php/Glossary:Percentage_point, accessed 2026-12-16
[6] PAL: Program-aided Language Models, Gao, Madaan, Zhou, Alon, Liu, Yang, Callan, Neubig, 2022, https://arxiv.org/abs/2211.10435, accessed 2026-12-16
[7] About your Google Ads time zone setting, Google Ads Help, no date, https://support.google.com/google-ads/answer/17006726, accessed 2026-12-16
