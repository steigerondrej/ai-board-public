# Data package for Unit economics and pricing (data analyst, 17 Dec 2026)

Sources: wages and social and health contributions (accountant), attendance (Google Sheet), booking system, ad accounts, contracts. Prices exclude VAT. **Margin by job and by client is not connected** (`connect.md`): below are segment averages from November 2026, not the reality of individual jobs.

## 1. Labor costs (from 1 Jul 2026, after the 9% wage increase)
- **Cleaner on an employment contract (HPP):** gross wage 31,900 CZK per month, employer contributions 33.8% (accountant) → about 42,700 CZK per month. Paid hours average 168 per month (including vacation and holidays), about 140 of them at customers; the rest is travel, downtime and vacation. **Cost per customer hour about 305 CZK.**
- **Cleaner on an agreement to complete a job (DPP):** 230 CZK per hour worked, travel is reimbursed. Limit of 300 hours per year per agreement. Contributions are paid when income from the agreement in a month reaches 12,000 CZK (2026), and then **on the whole income**. Six agreement workers have had monthly income of 11,000-11,900 CZK for the last 3 months.
- Brno: part-time workers on a DPP cost about **290 CZK per customer hour** (more travel and waiting, new addresses, schedule set at the last minute).

## 2. Margin per customer hour (November 2026, segment average)
| Segment | Revenue / h | Labor cost / h | Contribution / h |
|---|---|---|---|
| Prague, households | 420 | 305 | **115** |
| Prague, business clients | 360 (contract average) | 295 | **65** |
| Brno, households | 420 | 345 | **75** |
| Brno, business clients | 360 | 335 | **25** |

- Brno has a higher cost per hour because it includes paid hours without revenue (cancellations on our side 12%, rescheduling) and more expensive travel for part-time workers.
- Large offices cleaned in the evening at one location (no travel): cost about 285 CZK per hour.
- Before the wage increase (until 30 Jun) the cost per hour in Prague was about 280 CZK, and before the price increase (until 31 Oct) the households price was 390 CZK/h.
- Overhead (office, systems, advertising) is not in these numbers.

## 3. Regular household
- Average: 1.2 cleanings per month at 2.4 hours = 2.9 hours, so about 1,220 CZK of revenue per month.
- Share of first cleanings that become a regular household: Prague 47%, Brno 40% (2026).
- How many regular households from the cohort remain (booking system):

| After months | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prague (2025 cohorts) | 92% | 88% | 82% | 78% | 74% | 70% | 67% | 64% | 61% | 59% | 57% | 55% |
| Brno (cohorts Jan-Jun 2026) | 88% | 80% | 70% | 63% | 56% | 50% | | | | | | |

- Monthly churn of regular households: Prague Sep 3.9%, Oct 4.2%, Nov 5.6%; Brno 4.8%, 5.9%, 14.2%. Total November 7.0%. In November, 20 of the 116 leaving gave price as the reason (Prague 17 of 76), in Brno 18 of 40 said "a different cleaner every time".

## 4. Customer acquisition
- CAC cap: 900 CZK **per first cleaning** (`company.md`).
- November, per booking system: CAC Google 717 CZK, Meta 840 CZK per first cleaning. Marginal cost of the next first cleaning (ads position 17 Dec): Google Prague about 667 CZK, Google Brno about 1,000 CZK, Meta Prague about 2,000 CZK.
- Spare capacity: Prague about 300 hours per month, Brno 0.

## 5. Households price increase (decision 1 Nov, review 15 Dec)
- Success target: households orders 1-14 Dec at most 5% below the same period of 2025. Stop-loss: a drop of 10% or more.
- Actual: 1,412 orders versus 1,455 in 2025 (-3%).

## 6. Proposals on the table
- **Owner:** "Churn jumped to 7%, that's because of the price increase. Let's put the price back to 390."
- **Retention:** "The value of a regular household is 22 thousand (1,220 CZK per month / churn 5.6%). We can easily spend 20 thousand on acquiring a customer."
- **Salesperson (Company K):** offices of 800 m², evenings every working day, about 63 hours per month, price list 380 CZK/h (about 287k CZK per year). The client wants a 20% discount and a 2-year contract with monthly payment in advance, otherwise they go to a competitor. The salesperson may give a discount up to 15%, contracts over 200k CZK per year are approved by the owner (`company.md`). For evening shifts, 2 Prague cleaners are willing today.
- **COO (Brno):** 2 cleaners on an employment contract (HPP) for Brno, cost 85k CZK per month. They would take over about 280 hours per month at customers that part-time workers do today. Brno has about 300 regular households.
- **Head of operations:** "Every cleaner gets a 1,000 CZK monthly bonus if they have no complaint." (39 cleaners: 22 HPP, 17 DPP.)
- **Owner:** "Calculate the margin for me for every business client, so we know who to get rid of."
- **CRO:** "Google in Brno has a marginal cost of a first cleaning of 1,000 CZK, above the cap of 900. Isn't the cap wrong?"
