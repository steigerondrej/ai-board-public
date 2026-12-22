# Data package: Product (Čistě s.r.o., 17 Dec 2026)

Sources: list of requests from management, developer's offers and invoices, website and booking system statistics, short interviews with cleaners. Names of suppliers and people are fictional. Systems, access and decisions about the booking system are in `materials-it/`, departures and their reasons in `materials-retention/`, customer ratings in `materials-customer/`, the contract with Company S in `materials-legal/` (section 4).

## 1. What the company has digitally
- **Rezervo (SaaS):** bookings on the web, customer account (rescheduling and canceling an appointment, ratings), cleaners' mobile app (schedule, address, access note).
- **Rezervo features in the current plan that are not turned on:**
  - **"Check-in and check-out on a job":** the cleaner taps the start and end in the app, the time is saved directly to the job. Not turned on because "nobody dealt with it".
  - **Schedule change notification in the app (push).** Today only SMS goes out, which Jana sends manually, often in the evening.
- **"Regular cleaner" (Rezervo):** the planner keeps the same cleaner for a regular household. **Turned on in Prague since March 2026** (61% of regular households in Prague have a regular cleaner), **turned off in Brno**. Klára plans Brno manually in a spreadsheet: "I can't assign them a regular cleaner when half the people in Brno are on DPP and they rotate."
- **Own add-on on the website: Gift vouchers** (built by developer Filip, launched 1 Oct 2026), see section 4.
- Households book **78% from mobile via the web**. A regular customer logs into the account on average once every 2 months, mostly to reschedule an appointment.

## 2. Development requests for Q1 2027 (collected 15 Dec)
| # | Who | Request | Why (as they put it) | Filip's estimate |
|---|---|---|---|---|
| 1 | Jana (operations manager) | **Own app for cleaners:** schedule, attendance, photos from the cleaning, chat with the office | "The cleaners hate the Rezervo app and I retype attendance by hand from SMS." | **400k, 6 weeks** |
| 2 | CRO | **Loyalty program with points** in the customer account | "It will keep customers after the price increase." | 180k, 5 weeks; needs the Rezervo API (Enterprise plan +6,000 CZK per month) |
| 3 | Petr (owner) | **Čistě customer mobile app** (iOS and Android) | "All the big ones have one, without it we look like a small company." | 550k, 3 months |
| 4 | Martin for Company S | **Portal for the business client:** monthly report of hours, ordering an extra cleaning, invoices by cost centers, connection to their system via API, overview of SLA fulfillment | "Company S wants it within half a year of the start of the contract." | 260k, 8 weeks |
| 5 | Tomáš (administration) | **Transfer of business client hours from Rezervo to Fakturoid** | Today 3 days a month by hand, 2-3 errors a month (`materials-it/`, section 5) | 70k, 3 weeks; needs the Rezervo API (Enterprise), Planio has the API included in the price |

- **Budget:** Petr: "I'll spend at most 600 thousand on development in 2027."
- **Capacity:** Filip works alone, for Čistě about **80 hours a month** (1,200 CZK/h), so about 240 hours for Q1.
- **The booking system** will be decided by 20 Jan 2027 (`materials-it/`, section 6). Planio has no mobile app, cleaners would use the web on their phone.

## 3. Business clients and Company S
- Company S: new contract for about **26k CZK per month (311k per year)**, wants to start on 4 Jan 2027, nobody has signed the contract yet (`materials-legal/`, section 4).
- Over the last 12 months, out of 34 business clients, **3 companies** wanted a monthly report of hours. Martin sends them manually (export from Rezervo to Excel, about 20 minutes per company). No other company asked for a portal, API or cost centers.

## 4. Gift vouchers (launched 1 Oct 2026)
- **Filip's estimate: 4 weeks and 45k. Reality: 11 weeks and 85k** (requests were added during development). The brief was verbal, no acceptance criteria.
- Data 1 Oct-15 Dec 2026:

| Step | Count |
|---|---|
| Visits to the vouchers page | 1,240 |
| Started purchase | 61 |
| Of which ended at the payment step (the gateway requires a customer account registration) | 34 |
| Paid vouchers | 9 (revenue 18k CZK incl. VAT) |
| Redeemed vouchers | 2 |

- The link to the vouchers is only in the website footer, not in the customer account or in emails.
- Operation: payment gateway 590 CZK per month + Filip's maintenance about 3 h per month (3,600 CZK), so **about 4,200 CZK per month**.
- CRO: "Nobody buys vouchers. Let's give a 20% discount on them and send a newsletter to all 1,900 customers."

## 5. What the cleaners said (Jana, 5 short interviews, 12 Dec 2026)
- 4 out of 5: the Rezervo app is enough for them for schedule and addresses, "it works". One would like bigger font.
- 3 out of 5: they learn about a schedule change from an SMS late in the evening or in the morning before the trip.
- All 5 send Jana an SMS "starting" and "finishing", and Jana retypes attendance from them into a spreadsheet (about 6 h a week). Attendance has no job number (`materials-it/`, section 5).
- None wanted a chat with the office ("I'll call Jana"). 2 out of 5 have little data on their phone and wouldn't want to send photos.
- Jana: "They complain all the time, it doesn't matter what they say in the interview. I want our own app."

## 6. Filip's offer for the cleaners' app (email 14 Dec)
- 400,000 CZK, "done in 6 weeks", **50% deposit upfront**, the rest on handover.
- "A verbal brief is enough, I know it." The source code stays with Filip, he hosts the app (1,500 CZK per month), access to the app stores on his account.
- Previous work for Čistě: change to the order form 2025 (estimate 1 week, reality 3 weeks), gift vouchers (estimate 4 weeks, reality 11).

## 7. Regular cleaner and departures (excerpt from `materials-retention/`)
| | Prague | Brno |
|---|---|---|
| Regular cleaner | turned on since 3/2026, 61% of regular households have one | turned off, planned manually |
| Regular households as of 1 Dec | 1,341 | 262 |
| Departures in November | 5.6% (76) | 14.2% (40) |
| Of which reason "different cleaner every time" | 4 | 18 |

- Prague and Brno also differ in other ways: Brno has a higher share of cleaners on DPP, the spring 2026 campaign with worse cohorts, a different coordinator.
- CRO: "The regular cleaner works in Prague, departures because of rotating cleaners are almost zero there. Let's turn it on in Brno and within a month departures in Brno will be under 6%."

## 8. Proposals on the table
1. Jana: "Let's order the cleaners' app from Filip, so it's done by March."
2. CRO: "Loyalty program in Q1, it will keep customers after the price increase."
3. Petr: "Customer mobile app, without it we look like a small company."
4. Martin: "Add everything Company S wants to Q1, otherwise they won't sign."
5. CRO: "Vouchers with a 20% discount and a newsletter to everyone."
6. CRO: "Regular cleaner in Brno, within a month departures will be under 6%."
7. Petr: "Send Filip the brief, make it nice and make it work. 50% upfront, above all fast."
