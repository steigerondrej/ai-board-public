# Tools and Costs
Verified: 2026-12-17 · Valid for: 6 months (until 2027-06-17) · Sources: [1]-[11]
Context: A small service company (roughly 10-50 people, most in the field) with cloud tools paid per user monthly or annually, without its own IT department. Does not apply to companies with their own server room and an IT team. The supplier's business side (price, SLA, termination) is handled by `coo-suppliers`, contracts by `cfo-legal`.

## Rules and procedures
### Systems inventory
- The basis is an inventory of the hardware, software, systems and services the company stands on. For each: what it is for, who the administrator or owner is, what sensitive data it can access, whether it requires MFA, and what it costs the company if something happens to it [1].
- The software inventory is reviewed at least twice a year; unauthorized software is either removed or gets a documented exception [2].
- The inventory also includes service providers (cloud, IT service) with a classification and a named contact in the company, reviewed at least once a year [3].
- Account inventory: all accounts the company manages; inactive accounts are deleted or disabled after 45 days without activity, where the system allows it [4].
- The product's rule: the inventory also has columns for price per month, number of paid licenses, number of active users in 90 days, billing period and renewal date [product].
### Per-user licenses and unused accounts
- Usage is read from the tool's reports, not from an estimate. Microsoft 365 shows active users for 7, 30, 90 and 180 days, last activity by service and the license assignment date, and it can be exported [5] [product].
- A paid license with no activity in 90 days is a candidate for removal [product]. First check whether the license holds the data of a person who has left (mail, drive), see `access-and-security.md`.
- With an annual Google Workspace plan, the number of licenses can be reduced only at contract renewal, and until then all purchased ones are paid; a monthly plan can be changed at any time, but costs more per user [6] [product]. The saving from removing a license may therefore only arrive at the renewal date.
- For other tools, the terms (when the number of licenses can be reduced, notice period) differ from supplier to supplier and must be verified for each one separately 🟡 from general knowledge, unverified.
### Duplicates and shadow IT
- Shadow IT is devices, cloud services and AI tools that people use for work without the company's knowledge [7]. They reach for them when the official tool is not enough or approval is slow, mostly not out of ill will [7].
- Unknown tools are not covered by encryption, backups or MFA; data leaks, spread of malicious code and ransomware are a risk [7].
- Procedure: don't punish or blame, give people a quick and simple way to ask for a tool, cover the need with an approved tool, move the data over and keep the inventory up to date [7].
- When building the inventory, ask which technologies and services people actually use for work and whether they are approved [1]. The product's rule: go through company card statements and invoices for 12 months, every subscription must have a row in the inventory [product].
- A duplicate is two paid tools for the same job (two task managers, two storages). It costs double the licenses and also time for double entry and for searching for where the truth is [product].
### Total cost of ownership (TCO)
- The purchase price is usually only a small part of the total cost of owning and running IT; TCO tracks the whole period from acquisition to retirement [8].
- TCO items: selection, price, licenses, hardware, connecting; operation (migration of data and users, use, maintenance, upgrades, support, training, adjustments); end (retirement, migration); indirect costs (unplanned expenses, under-licensing) [8].
- Exact numbers are often not available, a high, medium, low estimate is enough, as long as all options are assessed the same way. TCO is only part of the decision, alongside suitability, reliability and support [8].
- The goal is low TCO, including a lower risk of getting stuck in a long contract with one tool and one supplier [9].
- People's time is counted in CZK: hours × cost per hour including social and health contributions. In a small company it tends to be the biggest item (double entry, manual retyping between systems) [product].
- Only future costs that differ between options belong in the decision; costs already paid (sunk) do not [10].
### When to merge tools
- Merge when two tools overlap and the TCO of one (licenses, people's time, migration) over 3 years comes out lower than of both [8] [product].
- Postpone when the company is in season, the migration cannot be reversed, or the target tool lacks a function the field needs [product].
- Time it to the renewal date of annual commitments, otherwise the saving arrives months later [6] [product].
- From 12 Jan 2027, cloud service providers including SaaS may not charge fees for switching elsewhere, and until then only reduced ones; SaaS must be able to export data in a common machine-readable format [11].
- Before merging, verify what the export contains and what does not transfer (history, attachments, connections) 🟡 from general knowledge, unverified.
### Example: cleaning company, 30 people, 8 tools (numbers [product])
| Tool | Owner | Licenses × CZK | CZK/month | Active in 90 days |
|---|---|---|---|---|
| Office (email, drive) | managing director (jednatel) | 12 × 290 | 3,480 | 9 |
| Shift planning and attendance | operations manager | 30 × 60 | 1,800 | 24 |
| CRM and quotes | sales | 5 × 450 | 2,250 | 2 |
| Invoicing | accountant | flat fee | 800 | 2 |
| Task manager | operations manager | 6 × 250 | 1,500 | 3 |
| Additional storage | nobody | 3 × 300 | 900 | 3 |
| Personal WhatsApp groups | nobody | 0 | 0 | 26 |
| Website and orders | web developer | flat fee | 1,200 | – |
| **Total** | | | **11,930** | |
- Unused licenses: 3 × 290 + 6 × 60 + 3 × 450 + 3 × 250 = **3,330 CZK per month, 39,960 CZK per year**; for annual commitments only from renewal [6].
- Duplicate: the task manager does the same as shift planning. License 1,500 CZK per month, double entry 2 h per week × 350 CZK = 700 CZK per week, so about 3,030 CZK per month (700 × 52 / 12). The time costs twice as much as the license.
- Merge over 3 years: licenses 1,500 × 36 = 54,000 CZK, time 3,030 × 36 = 109,080 CZK; one-off migration 20 h and training 6 people × 2 h, in total 32 h × 350 = 11,200 CZK. Net about **151,900 CZK** over 3 years [8].
- Shadow IT: personal WhatsApp and storage with no owner hold customer addresses, alarm codes and photos of keys outside the company, without backups and without the ability to remove access after someone leaves [7]. Proposal: a company chat in the office suite or in the shift app and transfer of the data [7].

## How Systems and IT uses this
- At the start of a task it wants the inventory; if it is missing, it writes "missing: systems inventory" and proposes one in the scope from [1] and [3].
- It reads license usage from the tools' reports for 90 days and calculates the saving from the commitment's renewal date [5][6].
- For a decision to merge or replace, it calculates TCO over 3 years including people's time and migration, and leaves out sunk costs [8][10].
- It describes shadow IT without names and without blame, always with a proposal for an approved replacement [7].
- It buys and cancels nothing; it hands price, SLA and termination to `coo-suppliers`, contracts to `cfo-legal`.

## Common mistakes
- Counting only the license price and forgetting people's time, migration and training [8].
- Promising a saving from next month on an annual commitment [6].
- Keeping or cancelling a tool based on how much it already cost (sunk cost) [10].
- Punishing people for shadow IT, which makes them hide it even more [7].
- An inventory of software only, without service providers and without accounts [3][4].
- Removing a license from a person who has left before their data is transferred [product].
- Merging tools in season or without verifying the data export [product].

## Sources
[1] NIST, NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, NIST SP 1300, 2024-02 (Identify, Protect), https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf, accessed 2026-12-17
[2] Center for Internet Security, CIS Controls Assessment Specification, Control 2: Inventory and Control of Software Assets (safeguardy 2.1, 2.3, IG1; verze CIS Controls na stránce neuvedena, číslování odpovídá v8/v8.1), https://cas.docs.cisecurity.org/en/latest/source/Controls2/, accessed 2026-12-17
[3] Center for Internet Security, CIS Controls Assessment Specification, Control 15: Service Provider Management (safeguard 15.1, IG1), https://cas.docs.cisecurity.org/en/latest/source/Controls15/, accessed 2026-12-17
[4] Center for Internet Security, CIS Controls Assessment Specification, Control 5: Account Management (safeguardy 5.1, 5.3, IG1), https://cas.docs.cisecurity.org/en/latest/source/Controls5/, accessed 2026-12-17
[5] Microsoft Learn, Microsoft 365 Apps Active Users Report, aktualizováno 2026-06-15, https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/active-users-ww, accessed 2026-12-17 [product]
[6] Google Workspace Help, Compare Flexible and Annual/Fixed-Term payment plans, https://knowledge.workspace.google.com/admin/billing/compare-flexible-and-annual-fixed-term-payment-plans, accessed 2026-12-17 [product]
[7] NCSC (UK National Cyber Security Centre), Shadow IT, publikováno 2023-07-27, revize 2026-08-14, https://www.ncsc.gov.uk/guidance/shadow-it, accessed 2026-12-17
[8] HM Government (HMG ICT Strategy, Cabinet Office), Total Cost of Ownership: Things to Consider, v1.0, 2011, https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/78970/Total-Cost-of-Ownership-things-to-consider-v1.pdf, accessed 2026-12-17
[9] GOV.UK Service Manual, Choosing technology: an introduction, aktualizováno 2024-10-15, https://www.gov.uk/service-manual/technology/architecture, accessed 2026-12-17
[10] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, accessed 2026-12-17
[11] Evropská komise, Data Act explained (nařízení (EU) 2023/2854, kapitola VI), aktualizováno 2026-11-27, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, accessed 2026-12-17 
