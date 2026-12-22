# Integration and data flow
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[12]
Context: A small service company with several systems (booking system, invoicing, attendance or timesheets, accounting, CRM or customer spreadsheet), connected via API, export and import, or an integration tool such as Make, Zapier, n8n. Applies to the technical side of data flow: where the truth is, how data flows, and how to tell that it isn't flowing. Does not apply to metric calculations and data quality in the package (that belongs to the data analyst, `roles/data-analyst/knowledge/data-quality.md`) or to the supplier's business terms (`roles/coo-suppliers/knowledge/contracts-sla-and-dependency.md`).

## Rules and procedures
### Where each truth lives
- Each piece of data is collected once and other systems take it over; before introducing a new field, check whether it already exists somewhere [1].
- Each type of data has one main system (source of truth), and the others only read it [1] [product]. Typical split: customers and jobs in the booking system, invoices in invoicing, hours worked in attendance, payments in the bank [product].
- When the same value (price, address, rate) can be changed in two places, sooner or later it diverges; a correction is made only in the main system and flows to the others [product].
- Quality is handled at the source and by finding the cause, not by a temporary fix in a downstream spreadsheet [3].
- For records, it should be possible to trace who changed them and when (audit trail) [1].
### Connection: API, export and import, integration tool
- API: recommended style is REST, responses in JSON, date and time in ISO 8601 format, so there is no dispute about what day and hour it is [2].
- Identifier names should be the same across interfaces and stable across versions, otherwise the connection breaks; for an incompatible change the supplier releases a new API version and announces the old one in advance [2].
- Ask the supplier that data can be returned via API, not just manually from the screen [1]. Under the Data Act, cloud service providers (other than pure infrastructure) must make open interfaces available to all customers free of charge (Art. 30 para. 2) [12].
- Export and import (CSV, spreadsheet) is also a connection, just a manual one: it depends on a person and a deadline, and so completeness is checked just as for an API [product].
- An integration tool starts a flow either immediately after an event (webhook, instant trigger), or queries at an interval for what is new (polling); apps without webhooks can only be connected by polling [8].
- A webhook queue has a cap: Make keeps a queue for each webhook and rejects data over the limit; a webhook not connected to a scenario for more than 5 days is switched off [8].
### Matching key
- Systems are matched through one common identifier, typically the job ID, which is created in the main system and carried into the invoice and the timesheet [2] [product]. Matching by customer name and amount is unreliable (identical names, discounts, split payments) [product].
- Numbered documents with no gaps in the sequence show that none is missing [5]. A gap in the sequence of job IDs or invoices is the first thing to look for [product].
### Why systems diverge
- Timing difference: one system records a transaction before the other (job on 30 Nov, invoice on 1 Dec); after correct reconciliation, both balances must come out the same [4].
- Error on one side: a manually overwritten amount, a document under the wrong customer [4].
- Duplicate: the same record twice (a flow run twice, a file imported twice); uniqueness = no duplicated records [3].
- Cancellation and change after closing: a job cancelled or edited only after the invoice was issued, without a credit note or a new invoice [product].
- Different closing dates and time zones: systems count a "day" differently; keep logs and times in UTC and with synchronized time [7].
### Reconciliation and exceptions
- Reconciliation is a document that explains and supports every difference between two records [4]. Procedure: control total (count and amount for the period) in both systems, then matching by ID, then a list of exceptions with the cause [4] [product].
- A difference is investigated right away, not at the next closing [5].
- Split exceptions into timing ones (they even out by themselves next month) and real errors (fix at the source); real errors go to the process owner, not into a spreadsheet [3] [product].
### Monitoring integrations
- Monitor not only technical errors but also whether the service does what it should (completed tasks); treat checks as tests of the live system [6].
- An alert should be short and understandable even to a person woken up at night; errors are logged in the task register with a responsible person [6].
- The worst failure is a silent one: when messages stop arriving, alert automatically; otherwise send a test event regularly and verify that it got through [7].
- According to the help for webhooks, Make stops the scenario immediately on an error, and for a scheduled one after three failed attempts (whether this means the scenario is switched off or just the run is not clear from the help 🟡); it can store incomplete runs for retry, but the feature is off by default [8][9].
- Zapier pauses a flow that ends in an error in 95% or more of runs over the last 7 days; automatic retry of failed steps is an account setting [10].
- n8n can assign an error flow to each flow, which sends an alert (email, chat) on failure [11].
- Product rule: every integration has a known owner, a check "at least N records arrived per working day", and a weekly control total against the source [product].
### Boundary with the data analyst
- Systems and IT is responsible for data flowing, having a matching key, and differences having a technical cause. Calculations, metric definitions and the quality traffic light in the package are done by the data analyst; what to automate is handled by `coo-processes` [product].

## Worked example: bookings against invoices for November
- Control total: booking system 412 completed jobs for 618,000 CZK excl. VAT, invoicing 405 invoices for 601,500 CZK. Difference 7 jobs and 16,500 CZK.
- Matching by job ID finds: 3 jobs from 30 Nov invoiced on 1 Dec (+4,500 CZK, timing difference); 4 jobs without an invoice, the integration was down 18-19 Nov and nobody knew (+9,600 CZK); 1 invoice issued twice (-1 pcs, -2,400 CZK); 1 invoice cancelled and not reissued (+2,400 CZK); 1 invoice with a manually overwritten amount of 1,800 instead of 4,200 CZK (+2,400 CZK).
- Check: count 3 + 4 - 1 + 1 = 7, amount 4,500 + 9,600 - 2,400 + 2,400 + 2,400 = 16,500 CZK. It adds up.
- Conclusion: the timing difference of 4,500 CZK evens out in December. The real errors are a net 12,000 CZK, in absolute value 16,800 CZK (invoice the 4 jobs and 1 cancellation, fix the typo, credit note for the duplicate). The net difference hides that errors cancel each other out, so both numbers are reported (calculation [product], procedure [4]).
- Measures: an alert when no invoice arrives in a working day [7]; a ban on manually overwriting the price in invoicing, corrections only in the booking system [1] [product].

## How Systems and IT uses this
- For each system it records whose truth it is, how data flows (API, export, integration tool), the matching key and the flow owner; if the map is missing, it writes "missing: flow map" [1] [product].
- It breaks down a difference between systems into timing difference, error, duplicate and cancellation, with count and amount, and proposes a fix at the source and who does it; it fixes or reconfigures nothing itself [3][4].
- For each integration it checks whether someone gets an alert on an error and on a silent outage [6][7].

## Common mistakes
- Changing the same value in two systems and then arguing about which one is valid [1].
- Matching by name and amount instead of job ID [product].
- Reporting only the net difference, which cancels itself out, and not the individual exceptions [4] [product].
- Fixing the number in the report instead of at the source, so the error comes back next month [3].
- Relying on the integration tool "to write if something is wrong"; a silent outage without an alert is only noticed at closing [7][8].
- Treating a difference as of 30 Nov as an error, even though it is just a different closing date [4].
- Mixing time zones and date formats between systems [2][7].

## Sources
[1] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Make better use of data, aktualizováno 2026-03-24, https://www.gov.uk/guidance/make-better-use-of-data, accessed 2026-12-17
[2] GOV.UK (Central Digital and Data Office), API technical and data standards, aktualizováno 2026-09-30, https://www.gov.uk/guidance/gds-api-technical-and-data-standards, accessed 2026-12-17
[3] Government Data Quality Hub (GOV.UK), The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework, accessed 2026-12-17
[4] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 8.6 Define the Purpose of a Bank Reconciliation, 2019, https://openstax.org/books/principles-financial-accounting/pages/8-6-define-the-purpose-of-a-bank-reconciliation-and-prepare-a-bank-reconciliation-and-its-associated-journal-entries, accessed 2026-12-17
[5] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 8.3 Describe Internal Controls within an Organization, 2019, https://openstax.org/books/principles-financial-accounting/pages/8-3-describe-internal-controls-within-an-organization, accessed 2026-12-17
[6] GOV.UK Service Manual (Government Digital Service), Monitoring the status of your service, aktualizováno 2024-10-23, https://www.gov.uk/service-manual/technology/monitoring-the-status-of-your-service, accessed 2026-12-17
[7] NCSC (National Cyber Security Centre, UK), Introduction to logging for security purposes, verze 1.0, 2018, https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes, accessed 2026-12-17
[8] Make, nápověda: Webhooks (popis principu, ne doporučení nástroje), no date, https://help.make.com/webhooks, accessed 2026-12-17
[9] Make, nápověda: Incomplete executions (popis principu), no date, https://help.make.com/incomplete-executions, accessed 2026-12-17
[10] Zapier, nápověda: Decide how your Zap handles errors with advanced settings (popis principu), no date, https://help.zapier.com/hc/en-us/articles/14167175792909-Decide-how-your-Zap-handles-errors-with-advanced-settings, accessed 2026-12-17
[11] n8n, dokumentace: Error handling (popis principu), no date, https://docs.n8n.io/flow-logic/error-handling/, accessed 2026-12-17
[12] Evropský parlament a Rada EU, Nařízení (EU) 2023/2854 (Data Act), čl. 30 odst. 2, Úř. věst. L 2023/2854, https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:32023R2854, accessed 2026-12-17 (načteno přes prohlížeč)
