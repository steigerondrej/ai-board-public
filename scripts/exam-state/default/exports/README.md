# Exports (made-up data of the test company)

| File | Source | How often | Last export |
|---|---|---|---|
| reservations.csv | booking system | daily | 2026-12-16 morning (data up to 15 Dec) |
| google_ads.csv | Google Ads | daily | 2026-12-16 morning |
| meta_ads.csv | Meta Ads | daily | 2026-12-16 morning |
| fio.csv | Fio bank | weekly | see the last row |
| fakturoid.csv | Fakturoid | daily | 2026-12-16 morning |

Reservation columns: `channel` for a first cleaning = where the customer came from (meta, google, referral, direct, other), for later cleanings `regular`; `campaign` only for ads. `status`: done, cancelled_customer, cancelled_company (we cancelled), planned.
