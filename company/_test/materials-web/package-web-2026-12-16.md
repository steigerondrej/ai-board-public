# Data package for Web and conversion (data analyst, 16 Dec 2026)

Sources: booking form log (measured by the server, independent of cookies and GA4), Search Console (Core Web Vitals, field data), A/B testing tool, website. Do not use GA4 bookings since 3 Dec (duplicated, see `materials-measurement/`).

## 1. Booking form step by step (form log)
New form since 3 Dec 2026: step 2 has a new calendar, step 3 now has mandatory registration (account with password). The cleaning price is shown only in step 4 (before, in step 1).

| Step | 24-30 Nov (old form) mobile | desktop | 8-14 Dec (new) mobile | desktop |
|---|---|---|---|---|
| Opened the form | 1,030 | 490 | 1,160 | 530 |
| 1 Address and scope | 820 | 410 | 930 | 450 |
| 2 Date | 610 | 330 | 560 | 390 |
| 3 Contact (since 3 Dec with registration) | 380 | 250 | 260 | 300 |
| 4 Summary and price | 120 | 105 | 82 | 115 |
| Submitted a booking | 66 | 67 | 37 | 105 |
| **Completion (submitted / opened)** | **6.4%** | **13.7%** | **3.2%** | **19.8%** |

Total submitted: 133 (24-30 Nov), 142 (8-14 Dec). Booking system: same numbers.

## 2. Core Web Vitals (Search Console, field data, 28 days to 14 Dec, mobile)
| Metric | Value (75th percentile) | Status in Search Console |
|---|---|---|
| LCP | 3.9 s | needs improvement |
| INP | 280 ms | needs improvement |
| CLS | 0.31 | poor |
Desktop: all three good. Since 3 Dec the site has a new cookie banner (slides in from the top and pushes the content down) and a new calendar (loaded by a supplier's script). The day tiles in the calendar on mobile are 20 × 20 px.

## 3. Running A/B test (landing page `/brno`)
Variant A: current page. Variant B: photo of the Brno team and 3 reviews above the form. Started on Thursday 10 Dec at 14:00, split 50 : 50.

| Variant | Visits | Submitted bookings | Conversion |
|---|---|---|---|
| A | 1,210 | 38 | 3.1% |
| B | 1,190 | 52 | 4.4% |
The tool shows: "Probability that B wins: 94%". Nobody determined the sample size or the test duration in advance.

## 4. Ad that leads to `/brno` (Meta, Brno spring)
Text: "Regular cleaning in Brno from 420 CZK/h. The same cleaner every time. Book in 2 minutes."
The `/brno` page today: headline "Professional cleaning services", 3 buttons (Order, Price list, Contact), price list on a separate page, 4-step form with registration.

## Company
45 people, turnover 38M CZK for 2025 (`company.md`). Households order through the website.
