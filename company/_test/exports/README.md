# Exports (made-up data of the test company)

| File | Source | How often | Last export |
|---|---|---|---|
| reservations.csv | booking system | daily | 2026-12-16 morning (data up to 15 Dec) |
| google_ads.csv | Google Ads | daily | 2026-12-16 morning |
| meta_ads.csv | Meta Ads | daily | 2026-12-16 morning |
| fio.csv | Fio bank | weekly | see last row |
| fakturoid.csv | Fakturoid | daily | 2026-12-16 morning |

**From 22 Dec 2026 every export goes into a folder with the export date** (`exports/YYYY-MM-DD/`, whole files, same columns). The newest folder that is not after today always applies. `exports/2026-12-22/`: bookings, ads and Fakturoid from 22 Dec morning (data up to 21 Dec), Fio weekly export from 19 Dec (transactions up to 18 Dec). `exports/2026-12-29/`: bookings, ads and Fakturoid from 29 Dec morning (data up to 28 Dec), Fio from 26 Dec (transactions up to 24 Dec, 25 Dec without transactions).

Columns of reservations: `channel` for the first cleaning = where the customer came from (meta, google, referral, direct, other), for later cleanings `regular`; `campaign` only for ads. `status`: done, cancelled_customer, cancelled_company (we cancelled), planned.

`exports/2027-01-05/`: bookings, ads and Fakturoid from 5 Jan morning (data up to 4 Jan), Fio from 2 Jan (transactions up to 31 Dec, including payments of contributions, tax advance and VAT on 29-30 Dec). The Meta campaign "Brno spring" is paused since 29 Dec.
