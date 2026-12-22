# Role card: Systems and IT

What the role rests on, so that every recommendation can be traced back to a source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (51 sources: NIST SP 800-63B-4, SP 1300 and CSF 2.0, CISA, the UK NCSC and Cyber Essentials, CIS Controls, ENISA, NÚKIB (national cyber and information security agency) and Act 264/2025 Coll. with decrees 408 and 410/2025 Coll., European Commission, Regulation 2023/2854 (Data Act), GOV.UK Service Manual and Technology Code of Practice, HMG TCO, OpenStax, COCOMO II, GAO, Flyvbjerg and Budzier, FBI IC3, Microsoft, Google, Make, Zapier and n8n documentation only for their own products) are in the chapters.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-17

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | Inventory of systems | Owner, data, MFA, price, active users, renewal date | NIST SP 1300, CIS 2.1, 15.1 | tools-and-costs |
| 2 | Inactive accounts and licenses gone | Savings only from the commitment renewal | CIS 5.3, [product] | tools-and-costs |
| 3 | TCO instead of license price | 3 years: licenses, people's time, migration, exit; sunk costs don't decide | HMG TCO, GOV.UK, OpenStax 10.1 | tools-and-costs |
| 4 | Shadow IT without punishment | Find out, offer a replacement, move the data | NCSC | tools-and-costs |
| 5 | MFA first where it hurts | Bank, accounting, email, admins; FIDO > app > SMS | NIST SP 1300, CISA, Cyber Essentials | access-and-security |
| 6 | Password length, not complexity | 15+ characters, no forced change, check against leaked ones, password manager | NIST SP 800-63B-4 | access-and-security |
| 7 | One person, one account | No shared accounts, admin separate and few | Cyber Essentials, CIS 5.2, 5.4 | access-and-security |
| 8 | Departure = access removed the same day | Block, hand over the data, then delete | CIS 6.2 | access-and-security |
| 9 | Supplier under control | Own temporary access for the technician, not permanent | CIS 6.5, NCSC | access-and-security |
| 10 | Backups 3-2-1 and a restore test; the cloud doesn't back up for the company | Own export of data from SaaS | CISA, NCSC, ENISA, Microsoft | access-and-security |
| 11 | NIS2 by size and list of services | A small service is not directly subject to it, reassess when growing | Act 264/2025 Coll., decree 408/2025 Coll. | access-and-security |
| 12 | One data item, one source of truth; fix it at the source | Other systems only read | GOV.UK TCoP, Data Quality Framework | integration-and-data-flow |
| 13 | Matching key and reconciliation | Job ID, checksums, exceptions with a cause, a timing difference is not an error | GOV.UK API standards, OpenStax 8.3, 8.6 | integration-and-data-flow |
| 14 | Watch for silent integration failure | An alert when data stops coming | NCSC, GOV.UK, Make, Zapier | integration-and-data-flow |
| 15 | At least three options, only differential costs | Stay, buy, build; 3-year TCO with maintenance and a reserve for overruns | GOV.UK, OpenStax 10.1, COCOMO II, GAO, Flyvbjerg | system-replacement |
| 16 | Configure, don't customize; single-developer risk | Code and access on company accounts, documentation | GOV.UK, GAO | system-replacement |
| 17 | Migration with a test, parallel run and a rollback plan | Off-season, not right before the contract ends | GOV.UK legacy, [product] | system-replacement |
| 18 | Export and fees under the Data Act | Machine-readable export, from 12 Jan 2027 no switching fees | Regulation 2023/2854 | system-replacement |

## The product's own rules
- The role changes nothing in settings, access or passwords, buys nothing and cancels nothing; it proposes steps and who will do them.
- The supplier's commercial side is `coo-suppliers`, the legal side `cfo-legal`, calculations and data quality the Data analyst.
- License prices and the hourly rate in the examples are made up.

## Unverified claims 🟡
- Annual maintenance of in-house development at 15-20% of the development price (in the example, sensitivity at 10 and 20%).
- What can and cannot be transferred when migrating and merging tools (history, attachments, ratings, automations).
- The terms for reducing licenses differ by supplier.
- How DPP and DPČ (agreements to complete a job and to perform work) count toward the 50-employee threshold for NIS2.
- Whether a regulated customer will pass the requirements of decree 410/2025 Coll. on to a cleaning company.
- Make: whether an error switches off the whole scenario or just one run.

## Sources
Full citations with URL and access date are in the handbook chapters.
