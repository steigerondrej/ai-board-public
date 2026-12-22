# System replacement: stay, buy another, build your own
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17; after 12 Jan 2027 check that the fees for changing provider have really disappeared) · Sources: [1]–[11]
Context: A small service company (up to about 50 people) deciding what to do with a key system (booking, invoicing, attendance) when it gets more expensive, stops being enough or the contract ends. Applies to the technical side: total cost of ownership (TCO) over 3 years, build vs buy, data migration, timing and return. The supplier's business side (price, SLA, contract notice periods, plan B) is covered by `roles/coo-suppliers/knowledge/contracts-sla-and-dependency.md`, contracts and law by `cfo-legal`. Does not apply to companies with their own IT team, where in-house development is a different task.

## Rules and procedures
### Three options and what is counted
- Always compare at least three variants: stay (also with a negotiated price), buy another ready-made system (SaaS), build your own [product].
- Only future costs and revenues that differ between the variants belong in the decision; the already paid introduction of the current system is a sunk cost and is not counted [5].
- The lost opportunity is counted: people's time spent on migration is missing elsewhere [5].
- Make or buy: the relevant costs are those that differ and fixed costs that can be avoided; alongside the numbers, it is assessed that when buying, the company depends on the supplier for quality, deadlines and price [6].
- Count the fullest possible price of building and of buying, and set a cap in advance for the most the result is worth to the company [1]. The goal is the lowest TCO including the risk of dependence on the supplier [2].
- Buying makes sense when a ready-made product covers most of the needs; building gives more control over requirements [1]. It is better to configure a ready-made product than to customize it, since customizations then block updates and leaving [1].
### Maintenance of in-house development
- Development is not the end of the costs: in empirical studies, maintenance and further development make up 60% to over 90% of the total cost of software over its lifetime [8]. The US federal government spends roughly 80% of its IT spending on operating and maintaining existing systems [9].
- The annual volume of maintenance corresponds to the share of code that is added or changed in a year (maintenance change factor in the COCOMO II model) [7].
- For the TCO estimate we take annual maintenance of 15-20% of the development price 🟡 from general knowledge, unverified (I did not find a primary source with this number). That is why sensitivity at 10% and 30% is also calculated [product].
- IT projects overrun: in a sample of 1,471 projects the average budget overrun was 27% and one project in six overran by an average of 200% and the deadline by about 70% [10]. A development offer is therefore also counted with a reserve [product].
### Dependence on one developer
- A system that only a few people understand is a risk: according to the GAO, a shortage of experts to maintain a critical system is a significant risk and the company pays a premium for them [9].
- Loss of people, unclear ownership and missing documentation slow down and raise the cost of migration, because the system must first be understood again [4].
- Minimum for in-house development: source code and access (hosting, domain, database) on the company's accounts, documentation and a second person who has tried the deployment [product].
### Data migration
- In a migration the data is almost always transferred, so it needs a plan just like the system; the company should have an inventory of what data it has and where [4].
- Exportable data under the Data Act is input and output data including metadata that the customer created; data and tools protected as the provider's intellectual property or trade secret are not included (Art. 2 point 38) [11]. Settings, templates and links inside the system therefore may not be transferable [product].
- What usually works: customers, addresses, future bookings, price list. What often does not work or only as a spreadsheet: order history with links, ratings, sent SMS, automations 🟡 from general knowledge, unverified.
- Test: trial import of a sample, then the full import and checksums (number of customers, number and total of orders per month) against the old system, procedure in `integration-and-data-flow.md` [product].
- Before switching, try the new system live: send queries to both the new and the old one and compare the results (dark launch) [3]. The prototype should be realistic, not a simplified model [3].
### Timing, reversibility and return plan
- The day the old system is shut down is agreed in advance; a reserve of a month or two of slip, no more [3].
- Do not schedule the switch right before the end of the old system's contract or license; with a slip it would have to be extended [3]. Contracts, where possible, with notice at the latest after 2 years and with low exit costs [1].
- Switch outside the season and outside the monthly close (invoicing, wages) [product].
- Return plan: until when you can go back, who decides and based on what (e.g. more than N missing bookings per week); the old system stays in read-only operation until then [product].
### Data Act technically (deadlines and contracts see coo-suppliers)
- A cloud service provider must not obstruct the transfer of exportable data to another provider (Art. 23) and the contract must contain a list of data that can be transferred (Art. 25 para. 2 letter e) [11].
- From 12 Jan 2027 the provider must not charge any fees for switching providers; until then only reduced ones, at most the direct costs of the switch (Art. 29) [11].
- Where common standards are missing, the provider exports all exportable data on request in a structured, commonly used and machine-readable format (Art. 30 para. 5) [11].
- Services developed to order and not offered in the catalog are exempt from some of the obligations, among others from the ban on fees (Art. 31) [11]. For in-house development, the export and handover must be secured by a contract with the developer [product].

## Worked example: the booking system gets 40% more expensive
- Starting point: the booking system for 4,500 CZK a month gets 40% more expensive, to 6,300 CZK. The difference is 1,800 CZK a month, 64,800 CZK over 3 years. That is the amount at stake.
- A) Stay: 6,300 × 36 = 226,800 CZK.
- B) Another SaaS for 4,200 CZK a month: 4,200 × 36 = 151,200 CZK, migration (export, import, test, training, internal hours) 40,000 CZK, 1 month of running the old system in parallel 6,300 CZK. Total 197,500 CZK, 29,300 CZK less than A.
- C) In-house development, offer 450,000 CZK, 4 months of development: old system during development 4 × 6,300 = 25,200 CZK, hosting 1,500 CZK × 32 months = 48,000 CZK, maintenance 20% a year = 90,000 CZK × 32/12 = 240,000 CZK. Total 763,200 CZK.
- Sensitivity of C: maintenance 10% → 643,200 CZK; with the average 27% overrun on development (571,500 CZK) and maintenance 20% → 884,700 CZK [10]. Even in the best case C is about 2.8× more expensive than A.
- Conclusion: B saves 29,300 CZK over 3 years, but only if the migration does not exceed 40,000 CZK and the company loses nothing; the migration cap at which B still pays off is (6,300 − 4,200) × 36 − 6,300 = 69,300 CZK. The first step is to negotiate the price with the current supplier, with the offer of B in hand; C makes sense only when ready-made systems do not cover the need, not because of price (calculation [product], principle [1][5][6]).

## How Systems and IT uses this
- For every "stay or change" question it gives a table of three variants with the 3-year TCO, maintenance sensitivity and a reserve for overruns, and names who does what; the CPTO decides, money above the limit the CFO and the owner [1][10] [product].
- Before recommending a change, it technically verifies the export from the current system (what can go out, in what format, what is missing) [11].
- It proposes a switch date outside the season and the close, with a reserve and well before the end of the contract, and a return plan [3] [product].
- For in-house development it insists on code and access on the company's accounts and on documentation [4][9] [product].
- It buys, terminates and migrates nothing; it hands the business negotiation over to `coo-suppliers`.

## Common mistakes
- Comparing only the monthly price and forgetting migration, parallel running and internal time [1][5].
- Counting in-house development without maintenance or with maintenance "when it's needed" [7][8].
- Trusting a development offer without a reserve for overruns [10].
- Counting in the decision how much the introduction of the current system already cost [5].
- Finding out what cannot be exported only after giving notice [4][11].
- Switching in the season or a week before the end of the old system's contract [3].
- Leaving the source code and hosting on the developer's account [9] [product].

## Sources
[1] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Define your purchasing strategy, aktualizováno 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy, accessed 2026-12-17
[2] GOV.UK Service Manual (Government Digital Service), Choosing technology: an introduction, aktualizováno 2024-10-15, https://www.gov.uk/service-manual/technology/choosing-technology-an-introduction, accessed 2026-12-17
[3] GOV.UK Service Manual (Government Digital Service), Moving away from legacy systems, 2016, https://www.gov.uk/service-manual/technology/moving-away-from-legacy-systems, accessed 2026-12-17
[4] GOV.UK (Central Digital and Data Office), Managing legacy technology, aktualizováno 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology, accessed 2026-12-17
[5] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, accessed 2026-12-17
[6] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.3 Evaluate and Determine Whether to Make or Buy a Component, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-3-evaluate-and-determine-whether-to-make-or-buy-a-component, accessed 2026-12-17
[7] B. Boehm a kol. (University of Southern California), COCOMO II Model Definition Manual, verze 1.4, odd. 2.3.5 Applications Maintenance, https://www.cs.montana.edu/courses/spring2004/352/public/cocomo/modelman.pdf, accessed 2026-12-17
[8] J. Koskinen (University of Eastern Finland), Software Maintenance Costs, přehled empirických studií, 2015, https://ocw.unican.es/pluginfile.php/2171/course/section/2000/SMCOSTS.pdf, accessed 2026-12-17
[9] U.S. Government Accountability Office, GAO-25-107795 Information Technology: Agencies Need to Plan for Modernizing Critical Decades-Old Legacy Systems, 2025-07-17, https://files.gao.gov/reports/GAO-25-107795/index.html, accessed 2026-12-17
[10] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (plný text v otevřené verzi arXiv:1304.0265), https://arxiv.org/abs/1304.0265, accessed 2026-12-17
[11] Evropský parlament a Rada EU, Nařízení (EU) 2023/2854 (Data Act), čl. 2 bod 38, čl. 23, 25, 29, 30, 31, https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:32023R2854, accessed 2026-12-17 (načteno přes prohlížeč)
