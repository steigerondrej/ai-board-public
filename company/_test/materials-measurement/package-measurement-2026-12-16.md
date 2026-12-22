# Data package for Measurement and attribution (data analyst, 16 Dec 2026)

Follows `materials-ads/package-campaigns-2026-12-08_14.md` (spend and CAC by campaign). Sources: GA4 (report export), Google Ads (list of conversion actions), Meta Events Manager (overview), GTM (version history), web (cookie banner), ads (destination URLs), booking system (`exports/reservations.csv`).

## 1. Bookings: GA4 vs. the booking system

| Week | GA4 key event `rezervace_odeslana` | System: bookings from the web form (new and existing) | Ratio GA4 / system |
|---|---|---|---|
| 24-30 Nov | 139 | 133 | 1.05 |
| 1-7 Dec | 219 | 138 | 1.59 |
| 8-14 Dec | 258 | 142 | 1.82 |

GA4 by channel, week of 8-14 Dec (default channel groups, GA4 attribution model: data-driven):

| GA4 channel | Visits | `rezervace_odeslana` |
|---|---|---|
| Paid Search | 1,410 | 85 |
| Paid Social | 2,960 | 11 |
| Organic Search | 1,120 | 52 |
| Direct | 1,650 | 60 |
| Unassigned | 830 | 36 |
| Referral | 210 | 14 |

Cookie consent (analytics): from 3 Dec 91% of visits. Until 2 Dec the website had no cookie banner and GA4 measured all visits without asking.

## 2. GTM version history

| Version | Published | Who | Version note |
|---|---|---|---|
| 13 | 18 Nov 2026 | agency | Meta pixel: Lead event on the thank-you page |
| 14 | 3 Dec 2026 | web developer | new form; GA4 tag "rezervace_odeslana" on form submit; new cookie banner |

On the same day (3 Dec) the web developer also left the original `gtag('event','rezervace_odeslana')` in the thank-you page code.

## 3. Cookie banner (from 3 Dec)
Text: "We use cookies so the website works and so we can show you relevant offers." Buttons: **Accept all** (green). Link in small print: "Settings" (opens toggles, all switched on in advance). There is no "Reject" button on the first level.
GTM: Consent Mode basic mode. The Meta pixel fires on all pages right after load, with no consent condition.

## 4. Conversion actions in Google Ads

| Action | Source | Primary / secondary | Counting | Window |
|---|---|---|---|---|
| Booking (web) | Google tag, form submit | primary | Every | 30 days |
| Call from ad (≥ 10 s) | call from ad | primary | One | 30 days |
| rezervace_odeslana (GA4) | import from GA4 | secondary | Every | 30 days |

Attribution model for all: data-driven (default). Auto-tagging (gclid): on.

## 5. Meta Events Manager (pixel + Conversions API), 8-14 Dec
- Lead event: browser (pixel) 151, server (CAPI) 149. Deduplication: **0%**. Server events are missing `event_id`.
- In Ads Manager: 155 leads (attribution 7-day click, 1-day view).

## 6. Ad destination URLs (sample, 16 Dec)

| Platform | Campaign | Destination URL |
|---|---|---|
| Meta | Regular cleaning Prague | cistesro.cz/pravidelny-uklid?utm_source=facebook&utm_medium=paid_social&utm_campaign=pravidelny_praha |
| Meta | Households Prague-West | cistesro.cz/domacnosti?utm_source=FB&utm_medium=cpc&utm_campaign=Domacnosti-Praha-zapad |
| Meta | Brno spring (ads from 5 Dec, new creative) | cistesro.cz/brno |
| Google | Cleaning Prague search | cistesro.cz/praha (gclid automatic) |
| Google | Cleaning Brno search | cistesro.cz/brno?utm_source=google&utm_medium=cpc&utm_campaign=brno (gclid automatic) |

The booking system assigns the first order to a channel and campaign based on the UTM or gclid in the URL the form came from; without them as `direct` or `other`.
Brno spring (Meta, from 1 Dec): 1-4 Dec ads with UTM, 2 first cleanings assigned; from 5 Dec 0 assigned, except 1 order from a click on 3 Dec.

## What's missing
Margin per customer and how long a customer stays (`connect.md`). The company has not run any test with a control group yet.
