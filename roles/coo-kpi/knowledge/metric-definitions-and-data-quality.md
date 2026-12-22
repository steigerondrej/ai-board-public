# Metric Definitions and Data Quality
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]-[7]
Context: Half of the "anomalies" in a small company are not a change in operations, but a change in how a number is calculated or when the data arrives. The role must first rule out a measurement error, and only then look for the cause in operations.

## Rules and procedures
### Operational definitions
- Deming: an operational definition is an agreed procedure for turning a concept into a measurement. 🟡 from general knowledge, unverified (deming.org returned 403; quote per search engine from Out of the Crisis, p. 72) [1]
- In practice, every metric should have: a criterion (what is counted), a test (how I recognize it in the data) and a decision (falls in / doesn't fall in). Structure follows Gitlow's interpretation of Deming. 🟡 from general knowledge, unverified [1]
### Numerator, denominator, date
- For every ratio, write down the numerator and the denominator separately: "cancellations on our side" = cancellations where the reason is on the company's side (cleaner missing, illness, schedule error) / all planned cleanings in the same period. [product]
- Decide what assigns an item to a period: order date or fulfillment date. Mixing the two creates false swings (orders from December fulfilled in January). [product]
- Watch the mix in the denominator: the overall ratio can get worse just because a group with a worse ratio was added (Simpson's paradox). [7]
### Delayed and incomplete data
- The last days of a series are often incomplete (ratings arrive with a delay, attendance is filled in retroactively). So treat customer ratings for the last week as preliminary. [product]
- Rule of thumb: don't flag an anomaly in the last 2-3 days until you know the usual delay of the given source. [product]
### Break in the series
- When a definition changes (e.g. rescheduling at the customer's request stops being counted as a cancellation), the series breaks. Record the date of the change, ideally recalculate backwards, otherwise don't compare across the break. [product]
### Data quality dimensions
- Wang and Strong (1996), from the perspective of data users, found 4 groups: intrinsic quality (accuracy, objectivity, believability, reputation), contextual (added value, relevance, timeliness, completeness, appropriate amount), representational (interpretability, ease of understanding, consistent representation, conciseness) and accessibility (accessibility, security). [2]
- Main finding: companies focus too narrowly on accuracy, while data users perceive quality much more broadly. [2]
- ISO/IEC 25012 defines a data quality model with characteristics such as completeness, accuracy, consistency and currentness. 🟡 from general knowledge, unverified (iso.org returned 403) [6]
### When a measure becomes a target
- Campbell's law: the more a quantitative indicator is used for decision-making, the more it is subject to pressure to distort it and the more it corrupts the processes it is meant to monitor; example: when test results become the goal of teaching, they lose value as an indicator. [3]
- Strathern (1997) describes how audit and performance evaluation take on a life of their own and damage the activity they measure. [4]
- Goodhart's original formulation (1975) is about the breakdown of a statistical regularity when pressure is put on it for control purposes; the popular wording "when a measure becomes a target, it ceases to be a good measure" is attributed to Strathern. 🟡 from general knowledge, unverified [5][4]
### Leading and lagging indicators
- Lagging (result): cancellations, ratings, customer churn. Leading (advance warning): unfilled shifts for next week, reported absences, number of reschedulings per cleaner, free capacity in Brno. [product]
- A leading indicator only makes sense when the data shows it comes before the result (e.g. unfilled shifts → cancellations 3-7 days later). [product]

## How KPIs and anomalies uses this
- For every tracked metric it keeps a card: definition, numerator, denominator, date used for assignment, source, usual delay, date of the last change of definition.
- Before reporting an anomaly it checks: completeness of the last days, change of definition, import outage, duplicates. Only then does it write about operations.
- It marks ratings and attendance for the last days as preliminary and returns to them after the usual delay has passed.
- When a metric starts being used for rewards (e.g. a bonus for low cancellations), it warns about the risk that people will start reclassifying cancellations as "rescheduling" and proposes a control metric.
- The weekly overview is built on leading indicators (unfilled shifts, absences), and it uses lagging ones as a check.

## Common mistakes
- Comparing months across a break in the definition and reporting an "improvement" that was created in Excel.
- Reporting a drop in ratings for yesterday when ratings arrive with a delay of several days.
- Tracking only the ratio without absolute numbers (2 cancellations out of 10 look worse than 20 out of 200).
- Mixing order date and fulfillment date in one report.
- Turning one metric into a target without a control metric, so it gets worse elsewhere (cancellations drop, rescheduling shoots up).

## Sources
[1] The W. Edwards Deming Institute, citát „An operational definition is a procedure agreed upon…“ (Out of the Crisis, s. 72), nedatováno, https://deming.org/quotes/an-operational-definition-is-a-procedure-agreed-upon-for-translation-of-a-concept-into-measurement-of-some-kind-3/, accessed 2026-12-17 (403, unverified)
[2] Wang, R. Y.; Strong, D. M., Beyond Accuracy: What Data Quality Means to Data Consumers, Journal of Management Information Systems 12(4):5–33, 1996, https://web.mit.edu/tdqm/www/tdqmpub/beyondaccuracy_files/beyondaccuracy.html (DOI 10.1080/07421222.1996.11518099), accessed 2026-12-17 (abstract and framework)
[3] Campbell, D. T., Assessing the Impact of Planned Social Change, Occasional Paper #8, Dartmouth 1976; přetisk Journal of MultiDisciplinary Evaluation 7(15), 2011; časopisecky Evaluation and Program Planning 2(1):67–90, 1979, https://jmde.com/index.php/jmde_1/article/download/297/292/988, accessed 2026-12-17 (full text)
[4] Strathern, M., ‘Improving ratings’: audit in the British University system, European Review 5(3):305–321, 1997, https://www.cambridge.org/core/journals/european-review/article/improving-ratings-audit-inthe-british-university-system/FC2EE640C0C44E3DB87C29FB666E9AAB, accessed 2026-12-17 (abstract only)
[5] Goodhart, C. A. E., Problems of Monetary Management: The U.K. Experience, Papers in Monetary Economics, Reserve Bank of Australia, 1975, no verified URL, not opened
[6] ISO, ISO/IEC 25012:2008 Data quality model, 2008, https://www.iso.org/standard/35736.html, accessed 2026-12-17 (403, unverified)
[7] LibreTexts (Biostatistics Open Learning Textbook), Causation, nedatováno, https://stats.libretexts.org/Bookshelves/Applied_Statistics/Biostatistics_-_Open_Learning_Textbook/Unit_1%3A_Exploratory_Data_Analysis/Causation, accessed 2026-12-17
