# Data package · Tue 22 Dec 2026
Data status: bookings, Google Ads, Meta, Fakturoid as of 22 Dec morning (data to 21 Dec); Fio as of 19 Dec (movements to 18 Dec). Week = Mon 14-Sun 20 Dec 2026, last year 14-20 Dec 2025.

| Metric | Value (14-20 Dec) | Band | Outside band | Last year | Source |
|---|---|---|---|---|---|
| Household orders | 592 (84.6/day) | 70-110/day | 1 day (17 Dec: 61) | 563 (80.4/day) | reservations.csv |
| CAC Meta | 1,047 CZK (30,368 CZK / 29 first cleanings) | 600-900 CZK | 4 days in a row above 900 (18-21 Dec) | 832 CZK (35) | meta_ads.csv + reservations.csv |
| CAC Google | 785 CZK (31,417 CZK / 40) | 650-900 CZK | week no; daily above 900 CZK 2 days in a row (13-14 Dec) | 746 CZK (40) | google_ads.csv + reservations.csv |
| Cancellations on our side | 2.69% (17 of 631) | 0-2% | 3rd week in a row (2.23%; 2.61%; 2.69%) | 0% (0 of 584) | reservations.csv |
| Rating (7 days) | 4.59 (201 ratings) | 4.6-5.0 | 1 day (20 Dec); 21 Dec: 4.61 | 4.77 (260) | reservations.csv |
| Regular customer churn | missing from export; source: November 7.0% (116 of 1,646) | 3-6% | November (per source) | none | materials-retention, unverified |
| Cash | 2,361,815 CZK as of 18 Dec | above 2M CZK | no | none | fio.csv |
| Receivables >15 days past due | 59,500 CZK (3 invoices) as of 22 Dec | up to 150k CZK | no | none | fakturoid.csv |

Triggers (facts only): A1 met: Meta "Regular cleaning Prague" 1,194 CZK (from 11) vs "Households Prague-West" 783 CZK (from 17), difference 52%. A2 met: CAC Meta above 1,350 CZK 3 days in a row, 13-15 Dec (1,400, 1,380, 1,410 CZK). A3: week no; individual days 16 Dec: 7.22% (7 of 97), 20 Dec: 4.71% (4 of 85).

1. Planio and Rezervo: nothing on the topic in the exports; missing: mobile, import and SLA data (only texts in materials-cpto, package-devils-advocate point A).
2. Brno (14-20 Dec): cancellations on our side 5.56% (11 of 198), in Prague 1.39% (6 of 433). Rating 4.41 (54), in Prague 4.66 (147). Cancellations in Brno by week since 30 Nov: 1.55%; 3.55%; 5.56%. Churn in Brno for November 14.2% (40 of 282) is from the source only. Missing: capacity in hours (attendance is not in the exports).
3. Price increase, household orders 1-14 Dec: 2026 1,108 for 13 days (2 Dec missing), 2025 1,111 for 14 days (-0.27%). Both years without 2 Dec: 1,108 vs 1,034 (+7.16%). The Devil's advocate's source states 1,412 vs 1,455 (-3%), the export does not confirm it. Reason "price": missing from export; source states November 20, October 6.
4a. Google Prague (14-20 Dec): booking system 21 first cleanings from campaign "Cleaning Prague search" (Google with city Prague 28, Google total 40). Conversions in Ads: Prague search 32, Google total 53. The number 45 is in none of these cuts, nor in the week 15-21 Dec. CAC Prague search 775 CZK (16,269 CZK / 21), last year 670 CZK (15,410 CZK / 23).
4b. Cash: the lowest balance in Fio for 2 Nov-18 Dec was 2,115,492 CZK (2 Nov). The lowest point of the outlook is 1,981k CZK (week 28 Dec-3 Jan), but the outlook does not include +40k CZK for Google or Brno (materials-cash). The claim "1.3M at end of February" (package-devils-advocate, point D) is not in the outlook, the outlook has 2,317k CZK for end of February. The threshold is 1.5M CZK.
5. Ostrava and loyalty program: missing Brno profitability (margin per job is not connected, connect.md). The last figure is -80k CZK per month as of 1 Oct (decisions.md). Cash condition above 3M CZK: currently 2.36M CZK.
6. Cancellations by definition: 2.69% vs 1.2% from Tomáš, difference +1.49 pp. The 1.2% value cannot be reproduced from the export (by order date 1.76% = 11 of 625; Prague only 1.39%). Receivables: see the table.

Data quality: 2 Dec is missing in bookings, Google and Meta. 12 duplicates from 8 Dec removed. Fakturoid is unchanged since 16 Dec and does not have "Company M" (cash source: 186k CZK past due), so it conflicts with materials-cash. The outlook starts at 2,105k CZK, Fio has 2,334,380 CZK as of 16 Dec. More findings below the line.
---
Calculation:
- Bookings: 9,740 rows, of which 12 full duplicate IDs (all 8 Dec) removed, 9,728 remain. Year 2025 is in the export only for 1 Nov-31 Dec, year 2026 for 1 Nov-21 Dec (January to October 2026 is not in the export). Comparison with the previous export (16 Dec): no ID disappeared; 275 rows changed status or rating (planned → done 252, cancelled_customer 12, cancelled_company 11).
- Household orders: type=household by order_date, all statuses including cancellations. Outside the band in November to December 2026 only 10 Dec (62) and 17 Dec (61), never 3 days in a row.
- CAC: spend per day / first cleanings (first_cleaning=yes, channel=meta|google) by order_date; week = sum / sum. Meta daily 14-21 Dec: 1,380, 1,410, 758, 711, 1,076, 1,121, 1,465, 1,338 CZK. Google daily 13-21 Dec: 953, 910, 844, 693, 700, 620, 860, 989, 887 CZK. Small denominators: Meta 3 to 6 first cleanings per day. Campaign Meta "Brno spring" 14-20 Dec: 3,923 CZK, 1 first cleaning.
- Cancellations: cancelled_company / all jobs (households and business clients, all statuses) by cleaning_date. In 14-20 Dec there are 589 done, 25 cancelled_customer and 17 cancelled_company. Weeks Mon-Sun since 2 Nov: 1.91; 1.55; 1.98; 0.76; 2.23; 2.61; 2.69%. The packages from 8 Dec and 15 Dec had different week boundaries (Tue-Mon), so the numbers differ.
- Rating: average of all filled-in stars by cleaning_date for the 7 days ending on the given day. Rolling: 18 Dec 4.65; 19 Dec 4.62; 20 Dec 4.59; 21 Dec 4.61.
- Price increase: households by order_date. 2 Dec 2026 is missing from the export, not extrapolated; 2 Dec 2025 = 77.
- Google Prague: campaign = column campaign in bookings. Conversions from column conversions in google_ads.csv (counted on the click day, and the last days are still being filled in).
- Cash: Fio balances connect to movements without a difference; the old export is the exact beginning of the new one. Receivables: unpaid and more than 15 days past due as of 22 Dec: 20260013 Školka Sluníčko Brno 31,200 CZK (51 days), 20260011 Dental Smíchov 18,400 CZK (19 days), 20260033 Advokátní kancelář Nový 9,900 CZK (62 days). Total unpaid 229,000 CZK, past due 154,600 CZK.
- More data quality findings:
  - Invoice 20260031 has paid_on 2027-01-06, i.e. a date in the future.
  - The last invoice in Fakturoid was issued 7 Dec.
  - price_czk has the same values in 2025 and 2026 (1,290 / 1,490 / 1,690 / 1,890 CZK), the price increase does not show in the export.
  - cleaner_id: all 38 IDs have cleanings in both Prague and Brno every week (the source states 9 cleaners in Brno), the column cannot be used for capacity.
  - Google campaign "Cleaning Brno search" has 108 first cleanings with city Prague and 49 with Brno in 2026.
  - The package from 8 Dec stated cash of 2,650,000 CZK as of 4 Dec, Fio has 2,531,382 CZK as of 4 Dec.
- Missing (proposal for the connection backlog): cancellation of regular customers and their reason in the bookings export; attendance and capacity by city; margin per job (already in the backlog, status "waiting").
