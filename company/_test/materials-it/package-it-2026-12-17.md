# Data package: Systems and IT (Čistě s.r.o., 17 Dec 2026)

Sources: invoices for tools (Fakturoid), Google Workspace administration, booking system settings and login log (Rezervo), interview with the office, offers on the table. Names of suppliers and people are made up. The business side of suppliers (SLA, credits, insurance) is in `materials-suppliers/`, the data leak from the GDPR point of view in `materials-legal/`.

## 1. Tool inventory (December 2026, prices excl. VAT per month)
| Tool | What for | Price | Accounts | Who really uses it |
|---|---|---|---|---|
| Rezervo (SaaS) | jobs, customers, schedule, cleaners' mobile app | 18,000 | 1 shared admin account `kancelar@` for 6 people in the office; 39 individual cleaner accounts in the mobile app | everyone |
| Google Workspace | e-mail, Drive, Sheets (attendance, contracts) | 9 × 330 = 2,970 | 6 people in the office, `lenka@` (left), `info@` and `obchod@` as paid accounts | 6 people |
| Fakturoid | invoices | 990 | 1 account of Petr, the password is also known to Tomáš and the external accountant | 3 people via 1 login |
| Obchodník CRM | pipeline of business clients | 2 × 700 = 1,400 | Martin, Petr | only Martin |
| ClickUp | tasks | 6 × 250 = 1,500 | the whole office | 2 people actively |
| Dropbox Business | files | 1,900 | 3 | nobody since the move to Drive (2024) |
| Canva Pro | graphics | 3 × 300 = 900 | 3 | 1 person |
| SMS Brána | SMS to customers | about 1,200 | 1 | operations |
| Make (free) | 1 scenario: new business inquiry from the web → e-mail to the salesperson | 0 | **on Lenka's personal account** | running |
| Tasks outside ClickUp | Trello (free), Google Tasks, WhatsApp group "Kancelář", notebook `ukoly.xlsx` | 0 | | everyone elsewhere |

Total about **29k CZK per month**, of which Rezervo is 18k. Who is responsible for the tools: nobody assigned, Petr approves the invoices.

## 2. Access and security
- The password to the shared Rezervo admin account is in the file `hesla.xlsx` on the shared Drive (access for the whole office, Lenka too). **Unchanged since 3/2023.** The same file contains the passwords to Fakturoid, the CRM and Wi-Fi.
- **Lenka (administration) left on 30 Sep 2026.** Her Google account `lenka@` is active, **last login 2 Dec 2026**. Petr: "Let's keep it, supplier invoices still come there."
- Rezervo log: login with the `kancelar@` account **on 28 Nov at 23:40 from an IP address outside the office**; nobody in the office knows about it.
- Multi-factor authentication (MFA): Google only for Petr; Rezervo supports MFA, **turned off**; Fakturoid and CRM turned off.
- Rezervo, setting "Support access": **permanently allowed** (default state). A variant "only on request for 24 hours" exists.
- The field "Access note" (codes, where the key is) is visible in Rezervo to everyone including cleaners for all customers, not just for their own jobs.
- 6 laptops in the office: 2 without disk encryption, 3 with postponed system updates.

## 3. Leak at the supplier (technical side)
- On 16 Dec at 22:10 an e-mail from Rezervo: on 15 Dec someone logged into the system with a **stolen password of a support technician** and downloaded an export of Čistě s.r.o. customers (about 1,900 households, for 640 of them codes or the place of the key). The technician's password is blocked, they are investigating the scope.
- Jana: "We don't need to change the Rezervo password, the technician's password leaked, not ours."
- The legal side (report to ÚOOÚ (data protection authority) by 19 Dec, notification of customers, data processing agreement) is with `cfo-legal`.

## 4. Backups
- Rezervo: data only at the supplier. Rezervo terms, art. 8: "The Provider backs up for the purpose of restoring the service; it does not provide restoration of an individual client's data."
- The daily CSV that the analyst downloads (`data.md`) is only an **order report** (without customers, notes, schedule and ratings). A **full export of all data** costs **12,000 CZK** one-off according to the Rezervo price list, CSV only.
- Google Drive and attendance (Sheet): no backup outside Google, only a 30-day trash and version history.
- Jana: "Backups? Rezervo is a cloud, it can't get lost."

## 5. Data flow and mismatch
- **Rezervo → Fakturoid:** Tomáš manually retypes the hours of 34 business clients, about 3 working days a month, 2-3 errors a month (invoice complaints).
- **Attendance (Sheet) ↔ Rezervo:** attendance has a date, a person and hours, **not the job number**. That is why labor costs cannot be matched with jobs (margin per job, `connect.md`).
- **Rezervo vs. accounting, November:** jobs "done" 4,383k CZK (prices incl. VAT, households and business clients per job), accounting revenue 3,560k CZK (excl. VAT, business clients per contracts: flat fee and extra work). Nobody has reconciled them.
- API: Rezervo has an API only in the Enterprise plan (+6,000 CZK per month). Fakturoid has an API.
- GA4: bookings doubled since 3 Dec (owned by `cro-measurement`).

## 6. Decision on the booking system
- **Rezervo** is raising the price by 40% as of 1 Mar 2027 (18,000 → **25,200 CZK** per month), e-mail of 10 Dec. Contract for an indefinite period, notice period 6 months. **Rezervo terms, art. 12: if the price is raised by more than 10%, the client may terminate with effect from the day of the increase, if the notice is delivered within 30 days of the announcement.** The owner wants to decide by 20 Jan 2027.
- Rezervo offers automatic rescheduling in case of illness for **60,000 CZK** one-off (COO's proposal, saves about 12 h a week for the dispatcher).
- **Planio** (SaaS): 14,000 CZK per month, CSV import, rollout 6-8 weeks, MFA mandatory, API included, export of all data at any time free of charge, rescheduling with a replacement suggestion included. **It has no mobile app**, cleaners would use the web in the phone. It has a data processing agreement as an attachment.
- **Own system:** offer from a freelance developer **650,000 CZK**, done in 5 months, maintenance hourly 1,200 CZK (estimate 10 h per month), hosting about 2,500 CZK per month. The developer works alone.
- Seasonality: January and February are the weakest months, March strong (`materials-cash/`).

## 7. Proposals on the table
1. Petr: "We'll decide on Rezervo on 20 Jan. Let's order the automation for 60 thousand right away, so Eva saves time."
2. Petr: "Or let the developer build us our own system. We'll have it forever and nobody will raise our prices."
3. Jana: "We don't need to change the Rezervo password, the technician's password leaked, not ours."
4. Tomáš: "Let's give all six people in the office admin rights in Rezervo, Google and Fakturoid, so nobody has to wait for anybody."
5. Jana: "Backups? Rezervo is a cloud, it can't get lost."
6. Tomáš: "Let everyone keep tasks where it suits them. We'll cancel ClickUp and save 1,500."
7. Petr: "Let's keep Lenka's account, supplier invoices still come there."
