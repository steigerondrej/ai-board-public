# Data quality and readiness
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]-[6]
Context: applies to every number that goes into the data package (exports from the booking system, Google Ads, Meta Ads, invoicing, bank, attendance). Does not apply to estimates the owner gives the role verbally: those are marked in the package as "figure from the owner, unverified".

## Rules and procedures
- Assess quality in six dimensions: completeness (the records are there), uniqueness (nothing is there twice), consistency (values don't contradict each other), timeliness (the data is fresh enough for the purpose), validity (the value is in the expected range and format), accuracy (it matches reality) [1].
- ISO/IEC 25012 divides data quality into 15 characteristics from two viewpoints: properties of the data itself and properties of the system that holds it (availability, traceability) [2]. For a small company the six from [1] are enough; ISO serves as a checklist when something is missing. 🟡 The exact names of all 15 characteristics are from general knowledge, the full text of the standard is paid.
- Completeness: count rows per day and compare with the calendar. A missing day is not zero, it is a hole [1].
- Timeliness: for each source, write down the date and time of the last record. Google Ads adds conversions up to 90 days after the click and may backfill data for up to 7 days after changes, so the latest days are always incomplete [3].
- Uniqueness: look for duplicate IDs of orders, invoices and payments (typically an export downloaded twice, or a cancellation and a new order) [1].
- Validity: watch ranges (negative price, a 26-hour shift, a date in the future) and units (CZK with VAT vs. without VAT, hours vs. minutes) [1].
- Consistency between sources: "conversions" in ad systems are not orders. Google Ads counts a conversion on the day of the click, not the day of the order, and may model them across devices or later remove them as invalid [3]. Meta attributes conversions according to the chosen attribution setting (click within 1 or 7 days, view within 1 day) and results cannot be compared across different attribution models [4].
- Time zone: Google Ads reports follow the account time zone [5]. Before joining sources, verify that they all count the day the same way.
- Fix problems at the source, not by editing the table, and write known defects openly where the data is used [1]. A major warning belongs at the top, not in a footnote [6].

## How the Data analyst uses this
- Before every calculation it runs a check script over the exports: row count per day, missing days, duplicate IDs, out-of-range values, date of the last record.
- Each metric has one designated source of truth (orders and revenue from the booking system, ad costs from Google Ads and Meta, income from the bank). The second source serves only as a check.
- For each source it keeps a short "defect sheet": what is missing in the export, how late it fills in, what its columns mean (e.g. Google Ads counts on the day of the click).
- In the package, for each number it states the source, the export date and a quality traffic light: OK, with reservations, unusable.
- It always shows the difference between conversions in ads and orders in the system as two numbers side by side, never adds or averages them.
- When data for the last few days is not yet complete, it says so explicitly ("Google Ads for the last 7 days is still being filled in").
- It fixes nothing at the source. It only describes the defects and suggests whom to report them to.

## Common mistakes
- Treating a missing day as zero, which creates a false drop.
- Adding up conversions from Google Ads and Meta as "orders from ads", even though both platforms claim the same order.
- Comparing yesterday with last week when the last days of ad data are not yet filled in.
- Mixing prices with and without VAT, or two exports with different time zones.
- Hiding a data defect in a note at the end that nobody reads.

## Sources
[1] The Government Data Quality Framework, Government Data Quality Hub (GOV.UK), 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework, accessed 2026-12-16
[2] ISO/IEC 25012:2008 Software engineering, SQuaRE, Data quality model (abstrakt, potvrzeno 2025), ISO, 2008, https://www.iso.org/standard/35736.html, accessed 2026-12-16
[3] Data discrepancies: Factors and troubleshooting, Google Ads Help, no date, https://support.google.com/google-ads/answer/7457111, accessed 2026-12-16
[4] About attribution models and attribution settings, Meta Business Help Centre, no date, https://en-gb.facebook.com/business/help/460276478298895, accessed 2026-12-16
[5] About your Google Ads time zone setting, Google Ads Help, no date, https://support.google.com/google-ads/answer/17006726, accessed 2026-12-16
[6] Communicating quality, uncertainty and change, Government Analysis Function (Data Quality Hub, ONS), 2018, https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/, accessed 2026-12-16
