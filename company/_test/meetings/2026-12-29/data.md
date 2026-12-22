# Data package · Tue 29 Dec 2026
Data status: bookings, Google Ads, Meta and Fakturoid from the morning of 29 Dec (data to 28 Dec). Fio from 26 Dec (transactions to 24 Dec, 25 Dec no transactions). The week is Mon 21-Sun 27 Dec 2026, last year 21-27 Dec 2025.

| Metric | Value (21-27 Dec) | Band | Outside band | Last year | Source |
|---|---|---|---|---|---|
| Household orders | 375 (53.6/day), −33.3% vs last year | 70-110/day | 4 days in a row (24-27 Dec: 17, 14, 25, 57); 28 Dec: 82 | 562 (80.3/day) | reservations.csv |
| CAC Meta | 2,126 CZK (29,766 CZK / 14 first cleanings) | 600-900 CZK | 11 days in a row above 900 (18-28 Dec; 24 Dec no first cleaning) | 772 CZK (38) | meta_ads.csv + reservations.csv |
| CAC Google | 1,375 CZK (30,243 CZK / 22) | 650-900 CZK | above 900 CZK on 22 Dec and 4 days in a row 24-27 Dec; 28 Dec: 879 | 623 CZK (49) | google_ads.csv + reservations.csv |
| Cancellations on our side | 1.57% (7 of 447) | 0-2% | week no; daily above 2% 5 days in a row (19-23 Dec) | 0% (0 of 613) | reservations.csv |
| Rating (7 days) | 4.59 (116 ratings) | 4.6-5.0 | 1 day (27 Dec); 28 Dec: 4.67 | 4.74 (265) | reservations.csv |
| Regular customer churn | missing in the export; source: November 7.0% | 3-6% | November (per the source) | none | materials-retention, unverified |
| Cash | 2,426,489 CZK as of 24 Dec | above 2M CZK | no | none | fio.csv |
| Receivables >15 days overdue | 69,400 CZK (4 invoices) as of 29 Dec | up to 150k CZK | no | none | fakturoid.csv |

1. Holidays: first cleanings from all channels 74, last year 149, last week 124. Cancellations by customer 59 of 447 (13.2%), last year 17 of 613. Daily series below the line.
2. Meta by campaign: "Households Prague-West" 1,188 CZK (13,069 CZK / 11), "Regular cleaning Prague" 4,267 CZK (12,800 CZK / 3), "Brno spring" 3,897 CZK and 0 first cleanings (24 leads). Triggers (facts only):
   - A1 is met: Regular cleaning Prague has a CAC 259% higher than Prague-West.
   - A2 is met: CAC on 25-27 Dec was above 1,350 CZK 3 days in a row. If 24 Dec (spend with no first cleaning) counts as a day above the threshold, it is 6 days in a row, 22-27 Dec.
   - A3 is not met: week 1.57%, highest day 21 Dec 2.53%.
3. Google: total spend 30,243 CZK (last year 30,542 CZK), Prague search 15,874 CZK. CAC Prague search 1,443 CZK (from 11), last week 775 CZK, last year 637 CZK (from 24).
   - Conversions in Ads: total 53, Prague search 32, so 31 and 21 more than the booking system.
4. Brno 21-27 Dec: cancellations on our side 2.16% (3 of 139), in Prague 1.30% (4 of 308). Rating Brno 4.36 (39), Prague 4.70 (77). Last year Brno 4.77 (77), Prague 4.73 (188).
   - Tomáš's 0% does not come out by the definition. Zero comes out only for 24-28 Dec (0 of 72) or for 28 Dec-3 Jan (0 of 84, of which 63 jobs are only planned). By order date it is 0.87% (1 of 115).
5. Planio and Rezervo: nothing on the topic in the exports. Missing: the Rezervo export from 23 Dec (not in the exports/ folder) and the Planio test results (mobile 3/3, import 100/100, order from mobile).
6. Receivables: total unpaid 229,000 CZK and overdue 173,000 CZK. Watch out, those 229,000 CZK are not the 229k difference from the outlook, just a coincidence of numbers.
   - Outlook start: Fio on 16 Dec has 2,334,380 CZK, the outlook starts at 2,105,000 CZK, difference 229,380 CZK. End of week 21-27 Dec: outlook 2,171k CZK, Fio as of 24 Dec 2,426,489 CZK (+255,489 CZK). Documents to reconcile below the line.

Data quality: 2 Dec 2026 is missing in bookings, Google and Meta. 12 duplicates from 8 Dec removed. Fakturoid is the third export in a row with no change (last invoice issued 7 Dec, last payment 18 Dec) and Company M is still not in it. There are no ratings for 24-26 Dec. Small denominators: Meta 0-3 and Google 1-5 first cleanings per day.
---
Details for the points above the line:
- On 1 (holidays): household orders 21-23 Dec: 86, 93, 83, within the band. All 4 days outside the band are 24-27 Dec. Last year these days were within the band (84, 78, 90, 74).
- On 2 (Meta): daily CAC 21-28 Dec was 1,338, 1,356, 1,528, nothing (4,266 CZK / 0), 4,259, 2,148, 2,138 and 1,326 CZK. There were 0 to 3 first cleanings per day.
- On 3 (Google): the booking system has 22 first cleanings in total (14 with the city Prague), from the "Cleaning Prague search" campaign 11. Last week 40 and 21, last year 49 and 24. Of the 22 first cleanings, 14 fall on 21-23 Dec and 8 on 24-27 Dec.
- Cash: in Fio the lowest balance for 2 Nov-24 Dec was 2,115,492 CZK (2 Nov), in the week 2,380,399 CZK (21 Dec). The limit is 1.5M CZK.
- On 4 (Brno): cancellations on our side by week from 30 Nov: 1.55%; 3.55%; 5.56%; 2.16%.
- On 6 (documents to reconcile the outlook start):
  - Fio on 16 Dec has a payment of −412,800 CZK with the description "VAT for November, wages, suppliers". The outlook has VAT of 420k CZK only in the week 28 Dec-3 Jan.
  - In Fio there is no payment that would match wages of 950k CZK (15 Dec) or social and health contributions of 600k CZK (21-27 Dec). The largest daily payments apart from 16 Dec are up to 124,978 CZK.
  - price_czk (420 CZK/h): the export has no number of hours, so the hourly rate cannot be verified from it. For households the prices are the same in both years (1,290 / 1,490 / 1,690 / 1,890 CZK), also for the 371 new orders from 22-28 Dec.

Calculation:
- Bookings: 10,134 rows, of which 12 complete duplicates (8 Dec) removed, leaving 10,122. Order date: year 2025 for 1 Nov-31 Dec, year 2026 for 1 Nov-28 Dec.
  - Compared with the export from 22 Dec no ID disappeared and 394 rows were added (22-28 Dec). For 21 Dec no new row was added.
  - 263 rows changed status (planned → done 205, cancelled_customer 54, cancelled_company 4) and 60 rows changed rating. The numbers for 14-20 Dec did not change (592 orders, 17 of 631 cancelled, rating on 20 Dec 4.59).
- Household orders: type=household by order_date, all statuses. Outside the band in November and December 2026: 10 Dec, 17 Dec and 24-27 Dec. Last week 592.
- CAC: spend / first cleanings (first_cleaning=yes, channel=meta|google) by order_date. Weekly CAC is the sum of spend / the sum of first cleanings. The campaign is the campaign column in bookings. Meta: 3 first cleanings with the city Brno are from Prague campaigns. Google Prague search: 6 Prague, 5 Brno. Brno search: 8 Prague, 3 Brno.
- Conversions in Ads are counted on the day of the click and the last days are still being filled in.
- Cancellations: cancelled_company / all jobs (households and businesses, all statuses) by cleaning_date. In the week 21-27 Dec there are 381 done, 59 cancelled_customer and 7 cancelled_company.
  - Weeks Mon-Sun from 2 Nov: 1.91; 1.55; 1.98; 0.76; 2.23; 2.61; 2.69; 1.57%.
  - Daily 19-23 Dec: 2.25; 4.71; 2.53; 2.15; 2.11%.
- Rating: average of filled-in stars by cleaning_date over 7 days ending on the given day. 21-28 Dec: 4.61; 4.60; 4.60; 4.60; 4.62; 4.63; 4.59; 4.67. Brno 27 Dec: 4.36, 28 Dec: 4.42. Ratings are filled in retroactively, so the weekly value may still change.
- Cash: balances in Fio connect to the transactions without a difference. For 21-24 Dec income 374,614 CZK and payments 309,940 CZK, the outlook for the whole week assumes 450k and 670k CZK. In Fio there are only daily summary rows (income and payments), businesses and households cannot be separated in it.
- Receivables: unpaid and more than 15 days overdue as of 29 Dec:

  | Invoice | Client | Amount | Days overdue |
  |---|---|---|---|
  | 20260013 | Školka Sluníčko Brno | 31,200 CZK | 58 |
  | 20260011 | Dental Smíchov | 18,400 CZK | 26 |
  | 20260032 | Dental Smíchov | 9,900 CZK | 20 |
  | 20260033 | Advokátní kancelář Nový | 9,900 CZK | 69 |

  Invoice 20260031 (18,400 CZK) has paid_on 6 Jan 2027, so a date in the future, and I do not count it among the unpaid. With it the unpaid would be 247,400 CZK.
- Household prices: average price_czk 1,593.8 CZK in 2026 and 1,592.4 CZK in 2025.
- Missing (proposal for the connection backlog, `connect.md`): cancellation of regular customers and the reason for cancellation in the bookings export, number of hours per job (to verify 420 CZK/h), Rezervo export and Planio test results, breakdown of payments in Fio (wages, contributions, VAT). Margin by job is already in the backlog, status "waiting".
