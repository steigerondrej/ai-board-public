# Company data

Everything is read-only. Writes to the systems only after the owner's "yes". Exports are in the `exports/` folder (column descriptions in `exports/README.md`).

| Source | What it contains | Access | Roles that read it | Known gotchas |
|---|---|---|---|---|
| Booking system | orders, cancellations, regularity, customer ratings (1-5), who did the cleaning | CSV export daily | CRO, COO, Data analyst | **the only source of truth for the number of orders** |
| Google Ads | spend, clicks, "conversions" | connector | CRO ads | conversions also count phone calls shorter than 30 s, overstates by roughly a quarter (lessons/2026-06-ads-conversions.md) |
| Meta Ads | spend, leads | connector | CRO ads | |
| Fakturoid | issued invoices, payments, debtors | connector | CFO | business clients pay with a 30-day due date |
| Fio bank | balance, transactions | weekly export | CFO cash | |
| Attendance and shifts (Google Sheet) | hours worked per person, shifts | read | COO | agreement to complete a job (DPP) limit 300 h per year per person |
| Contracts with companies (Google Sheet) | client, rate, hours per month, contract end | read | CRO sales, CFO | |
| **Margin per job** | **not connected** | | | labor costs are not matched to jobs (see connect.md) |
