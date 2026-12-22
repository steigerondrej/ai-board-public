# Handbook: Systems and IT

Read only the chapters the task needs. Markers: 🟡 unverified, [product] = a product rule, not from sources. The business side of suppliers (price, SLA, plan B, Data Act deadlines) is in `roles/coo-suppliers/knowledge/`, GDPR and legal aspects of a data leak are in `roles/cfo-legal/knowledge/gdpr-controller.md`.

| Chapter | About | Valid until | When to use it |
|---|---|---|---|
| [tools-and-costs.md](tools-and-costs.md) | Inventory of systems (owner, data, MFA, price, active users), inactive accounts and licenses, 3-year TCO, sunk costs, shadow IT, merging tools | 2027-06-17 | "what does IT cost us", duplicate tools, canceling licenses |
| [access-and-security.md](access-and-security.md) | MFA and its order, passwords per NIST SP 800-63B-4, personal accounts instead of shared ones, a person leaving the same day, admin and supplier access, 3-2-1 backups and restore test, shared responsibility in SaaS, fraudulent payments, NIS2 (Act 264/2025 Coll.) for a small company | 2027-06-17 (law until 2027-12-17) | access, a leak, a person leaving, backups, "does cybersecurity apply to us" |
| [integration-and-data-flow.md](integration-and-data-flow.md) | One data item, one source of truth, matching key, reconciliation and exceptions, time differences, gaps in series, monitoring for silent integration failure, Make, Zapier, n8n | 2027-12-17 | systems don't match, manual retyping, connecting |
| [system-replacement.md](system-replacement.md) | Stay, buy another, or build your own; differential costs and 3-year TCO including maintenance, reserve for overruns, single-developer risk, migration with a test and parallel run, timing and return, export and fees under the Data Act | 2027-12-17 (verify fees after 12 Jan 2027) | price increase, replacing a system, custom development |
