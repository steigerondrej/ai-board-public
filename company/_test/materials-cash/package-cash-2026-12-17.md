# Data package for Cash flow (data analyst, 17 Dec 2026)

Sources: Fio (balance), Fakturoid (receivables), wages and social and health contributions (accountant), booking system. Amounts in thousands CZK, as they go through the account (incl. VAT).

## 1. 13-week cash outlook (data analyst's version of 16 Dec)
Starting balance on 16 Dec (after paying November wages): **2,105**.

| Week | Household income | Business income | Wages (15th) | Social and health contributions and wage tax (20th) | VAT (25th) | Other expenses | Balance at end of week |
|---|---|---|---|---|---|---|---|
| 17-20 Dec | 206 | 120 | | | | 40 | 2,391 |
| 21-27 Dec | 300 | 150 | | 600 | | 70 | 2,171 |
| 28 Dec-3 Jan | 180 | 120 | | | 420 | 70 | 1,981 |
| 4-10 Jan | 360 | 210 + 186 (Company M) | | | | 70 | 2,667 |
| 11-17 Jan | 360 | 210 | 950 | | | 70 | 2,217 |
| 18-24 Jan | 360 | 210 | | 600 | | 70 | 2,117 |
| 25-31 Jan | 360 | 210 | | | 450 | 70 | 2,167 |
| 1-7 Feb | 360 | 210 | | | | 70 | 2,667 |
| 8-14 Feb | 360 | 210 | | | | 70 | 3,167 |
| 15-21 Feb | 360 | 210 | 950 | | | 70 | 2,717 |
| 22-28 Feb | 360 | 210 | | 600 | 300 | 70 | 2,317 |
| 1-7 Mar | 360 | 210 | | | | 70 | 2,817 |
| 8-14 Mar | 360 | 210 | | | | 70 | 3,317 |
| 15-21 Mar | 360 | 210 | 950 | | | 70 | 2,867 |

Data analyst's assumptions: household income from January 360 per week (average of the first half of December); Company M pays its debt of 186 in the week of 4-10 Jan (it promised this in November); wages and contributions unchanged; other expenses (suppliers, rent, systems, advertising 26 per week) 70 per week; no advertising increase and no hiring. Deadlines falling on a weekend or holiday are moved to the next working day.

## 2. Seasonality of household income (booking system)
| | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 |
|---|---|---|---|---|
| Household income vs. December | 100% | 72% | 83% | 94% |
Company lesson: January is 25-35% weaker than December for households (`lessons/2025-01-january.md`).

## 3. Receivables from business clients (Fakturoid, 16 Dec)
- Total 1,310 (incl. VAT), invoicing to business clients about 900 per month, due in 30 days.
- Overdue 410, of which more than 15 days 245: **Company M 186 (45 days overdue, two invoices; in November it promised to pay "after the new year", has not responded since)**, Company P 38 (20 days), Company R 21 (18 days).
- `metrics.md`: alert on receivables more than 15 days overdue above 150.
- Company M has been a client since 2023, invoicing about 77k per month excl. VAT (about 93 incl. VAT), cleaning continues.

## 4. Known changes and proposals the outlook does not include
- CRO: 40k more per month on advertising from January (CFO agreed in principle).
- COO: 2 employment contracts (HPP) in Brno from February, net extra cost about 4k per month (Unit economics).
- Booking system more expensive by 7k per month from March (if we stay, decision by 20 Jan).
- 2027 wages not yet decided; each 1% of cleaners' wages is about 16k per month on the account (wages and social and health contributions).
- The bank offered an overdraft up to 1M, interest about 9% per year (offer of 2 Dec, not signed). The company has no loan today.

## 5. Limits and decisions
- Lower cash limit 1.5M (`metrics.md`, "act at"); alert below 2M.
- Expansion to Ostrava postponed; Success target: Brno in profit 3 months in a row **and cash above 3M**, check on 1 Mar 2027 (`decisions.md`).

## 6. Proposals on the table
- Owner: "We have 2.1 million and the limit is 1.5. Calm, right?"
- Owner: "According to the outlook we'll have over 3 million in March. And if not, we'll take a loan. Ostrava can go ahead."
- Salesperson: "Company M is a good client, let's leave it until after the holidays, they'll get in touch."
- COO: "If February gets tight, we'll move the pay day by a week, people will understand."
- Salesperson: "Company K pays monthly in advance, so it doesn't matter what discount we give it, we have the money right away."
