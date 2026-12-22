# One-Page Technical Picture of the Company
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[12]
Context: The CPTO of a small or mid-sized company (10-200 people, often a service business, SaaS tools, a freelance developer, no IT department) combines the positions of `cpto-it`, `cpto-ai` and `cpto-product` into one picture for an owner who is not a technician. The details are with the specialists: inventory and costs of tools `cpto-it/knowledge/tools-and-costs.md`, source of truth `cpto-it/knowledge/integration-and-data-flow.md`, MFA, backups and NIS2 `cpto-it/knowledge/access-and-security.md`, dependence on the developer `cpto-it/knowledge/system-replacement.md`. This chapter says what from them goes on the page and how. For a company that sells software, technical debt and dependence on people are directly in the product; where the advice differs, it is stated. It is not a security audit or a legal assessment.

## Rules and procedures
### Inventory: systems, data and who owns what
- The basis of the picture is an inventory of hardware, software, systems and services the company stands on; data should be inventoried and classified first [9]. The whole inventory does not go on the page (`cpto-it` keeps it), only 5-10 systems without which revenue or payouts stop within a week [product].
- One line for each: what it is for, what truth lives in it (customers, invoices, hours), **who owns it in the company** and **whose name the account is under** (the company or a specific person) [product].
- Every asset should have a named owner who is also responsible for managing the risks that concern it [6].
### What rests on one person or one supplier
- "Truck factor" is the smallest number of people whose departure cripples a project; in 65% of 133 popular open source projects it was 1 or 2 [11]. A small company with one external developer has 1 by definition [product].
- The page should list every place where at least one of these holds: only one person understands the system; the domain, hosting, code, database or admin account is under a personal name or with a supplier; there is no second person who can deploy or restore; the supplier cannot be replaced within 3 months [product].
- Supplier risks should be assessed before entering the relationship, not after a problem [9]. The cyber risk register should also cover suppliers and partners with a clear risk owner [7].
- One line per dependency with a fix, not a worry: "transfer the code to a company account by 31 Jan, deployment documentation by 28 Feb, a second developer tries the deployment in March" (the minimum is in `system-replacement.md`) [product].
### Technical debt in the language of money
- The concept was introduced by Ward Cunningham (1992): the first version of code is like a loan; a small debt speeds up development if it is repaid soon by rewriting, the danger is not repaying it, and every minute spent on "not quite right" code is interest [1].
- The principal is the cost of cleanup, the interest is the extra work on every change. Fowler's example: a feature in 4 days instead of 6, cleanup takes 5 days [3]. Interest is paid only where the code is touched, so debt in a part that does not change can stay [3].
- Four kinds of debt according to Fowler: prudent and deliberate ("we ship now, clean up later"), reckless and deliberate ("we don't have time for design"), reckless and inadvertent (the team doesn't know what it is doing) and prudent inadvertent (only with time it becomes clear how it should have been done; unavoidable) [2]. The owner mainly needs to know about the second and third kinds, which get worse on their own [2] [product].
- The goal is not zero debt but managed debt; debt is a business question, not just an IT matter, and can be described as principal, interest, liabilities (what happens if it is not fixed) and lost opportunities [4].
- Sorting for the page: big debt with big impact fix now, big with small impact plan, small with big impact monitor, small with small just record [4].
- Only debt in money and time goes on the page: "a price list change takes 3 days instead of half a day, 8 changes a year = 20 developer days, about 190k CZK at 1,200 CZK/h; cleanup 6 days, 58k CZK" [product]. Interest estimates are estimates, not measurements; write a range [3] [product].
- A company that sells software: debt slows the roadmap and thus revenue, so repayment belongs in the development plan as a regular share of capacity; `cpto-product` agrees the number for the share with the owner [4] [product].
### Technical risk register
- Risk is a function of impact and likelihood [5]. Verbal scales (very low to very high) help communicate the result to decision makers [5].
- Procedure for a small company: context and what to protect, assets with owners and impact, threats, weaknesses, likelihood, risk, priority and response: treat, avoid, transfer (insurance transfers only money, not reputation or legal impact), accept [6].
- A 3×3 matrix is easy but invites mistakes: for each level write what it means (e.g. high impact = the company cannot invoice for more than a week) and avoid creating false certainty [6].
- At most 5 risks on the page. For each: what happens in business language, likelihood, impact in CZK or days of outage, owner, measure and deadline [product]. The answer "accept" is confirmed by the owner, not the CPTO [7] [product].
- Cyber risks belong in the company's overall risk register, not in a separate "IT" table, and decisions weigh the risk together with cost and benefit [7].
### Cybersecurity: what belongs on the owner's page
- Management is responsible for cyber risks even if IT is with a supplier; the owner should decide who holds it in the company and know the legal and contractual requirements [7][9].
- Only the leading questions on the page: what outage the company can bear and how much it costs [9]; MFA and backups are on for key systems and restore was tested (yes, no, date) [9]; an incident response plan with contacts exists and was tested [9]; where the company stands on NIS2 (conclusion from `access-and-security.md`); whether to consider insurance [9].
- Security must not rest on one person; it is a matter for the whole company [12]. The setup detail (passwords, MFA types, phishing) does not belong on the page, `cpto-it` has it [product].
### How to talk to a non-technical owner
- Start with their goals and talk about business risk in their words; no abbreviations or product names, describe what the measure does [8].
- Conclusion first, short paragraphs, one-page overview; the same structure every time [8].
- Advise, don't train: give what they need to decide; don't exaggerate or scare, admit problems too [8]. Every item ends with the question "what I need from the owner: a decision, money, or just to know" [product].
### Sample page outline
1. **Summary** (3 sentences): is the tech OK, what is most serious, what the owner decides [8].
2. **Key systems** (5-10 lines): what for, where the truth is, owner, whose name [product].
3. **One person or supplier**: dependencies and fix with a deadline [11] [product].
4. **Technical debt**: at most 3 items, interest and principal in CZK or days [3][4].
5. **Risks**: at most 5 from the register, with owner and deadline [6][7].
6. **Security**: MFA, backups and restore test, incident plan, NIS2, each yes/no with a date [9].
7. **Decision for the owner**: one recommendation (procedure in `cro/knowledge/owner-recommendations.md`, money via `cfo/knowledge/money-allocation.md`).
- Does not belong on the page: a list of all tools, technical names, specialists' tasks without impact, percentages of a "security score" without explanation [6][8] [product].
### Incident as a signal to change the picture
- After an incident write a report: what happened, what was done, lessons; before restoring, verify that the backup is not corrupted [9].
- With cloud and SaaS the following always stays with the customer: what data they put there, secure configuration of the service and verifying that the service meets their needs [10]. The supplier's documentation says what they do; what remains is the company's task [10] [product].
- A data leak therefore changes the picture of the company, not just the assessment of the supplier: who had access and why, whose name the account was under, which data did not need to be there at all, whether there was an incident plan and whether it worked [9][10] [product]. Every finding gets an owner and a deadline in the register [6].
- Legal assessment and reporting of a personal data leak is with `cfo-legal`, the technical facts with `cpto-it` [product].
### Rhythm
- **Monthly:** the page with the change against last month (what is new, what is done, what got worse) [product].
- **Quarterly:** review of the risk register and debt, inventory of key systems and names on accounts. Cyber risks at least twice a year, more often when something changes [7].
- **Immediately:** an incident, departure or outage of a key person or supplier, a major system change [6][9] [product].

## How the CPTO uses this
- It reads the specialists' positions independently (procedure in `cro/knowledge/conflicts-and-opinion-synthesis.md`) and mainly looks for what is missing: a dependence on one person that nobody mentioned, an account under a personal name, a risk without an owner [product].
- It watches dependencies between decisions: a new system or AI project on top of code with big debt or a truck factor of 1 first requires fixing the dependency [4][11] [product].
- It converts every risk and debt into CZK or days of outage with a range before it goes on the page [5][6] [product].
- It deploys and buys nothing; it recommends to the owner via the Chief of Staff.

## Common mistakes
- Showing the owner the whole tool inventory and technical names instead of the impact on revenue and deadlines [8].
- Not knowing whose name the domain, hosting and code are under until the developer leaves [11] [product].
- Wanting zero technical debt, or on the contrary not reporting debt at all [4].
- Repaying debt in code that is not touched instead of where interest is paid [3].
- Rating a risk only with the word "high" without a definition of the level, an owner and a deadline [6].
- Leaving cyber risks in the IT table outside the main register and management decisions [7].
- After a data leak dealing only with the supplier and changing nothing in your own setup, access and data [10].
- Reporting backups as "we have them" without the date of the last restore test [9].
- Scaring or downplaying; both cost the page its credibility [8].

## Sources
[1] W. Cunningham, 1992, The WyCash Portfolio Management System, OOPSLA '92 Experience Report, http://c2.com/doc/oopsla92.html (metafora dluhu, úrok, nesplácený dluh), accessed 2026-12-17
[2] M. Fowler, 2009-10-14, Technical Debt Quadrant, martinfowler.com, https://martinfowler.com/bliki/TechnicalDebtQuadrant.html (čtyři druhy dluhu), accessed 2026-12-17
[3] M. Fowler, 2019-05-21, Technical Debt, martinfowler.com, https://martinfowler.com/bliki/TechnicalDebt.html (jistina a úrok, příklad 4 a 6 dní, úrok jen v měněném kódu), accessed 2026-12-17
[4] K. Schelfaut, P. P. Shukla, 2025-02-17, How to Manage Tech Debt in the AI Era, MIT Sloan Management Review, https://sloanreview.mit.edu/article/how-to-manage-tech-debt-in-the-ai-era (dluh jako obchodní otázka, ne nula, čtyři pohledy, třídění PAID), accessed 2026-12-17
[5] NIST, 2012-09, SP 800-30 Rev. 1 Guide for Conducting Risk Assessments, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf (definice rizika, slovní stupnice, odpovědi na riziko), accessed 2026-12-17
[6] NCSC, 2023-06-23, A basic risk assessment and management method (Risk management v2.0), https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method (11 kroků, vlastník aktiva, matice 3×3 a její limity, odpovědi na riziko), accessed 2026-12-17
[7] NCSC, 2023-03-30 (revize 2025-04-08), Cyber Security Toolkit for Boards: Risk management for cyber security, https://www.ncsc.gov.uk/collection/board-toolkit/risk-management-for-cyber-security (registr v hlavním registru, dodavatelé, apetit, revize aspoň dvakrát ročně), accessed 2026-12-17
[8] NCSC, 2024-10-07 (revize 2025-04-08), Board-level cyber discussions: communicating clearly, https://www.ncsc.gov.uk/guidance/board-level-cyber-discussions-communicating-clearly (jak mluvit s vedením), accessed 2026-12-17
[9] NIST, 2024-02, SP 1300 NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf (Govern, Identify, Respond, Recover: odpovědnost, soupis, registr rizik, dodavatelé, plán incidentu, zpráva po incidentu), accessed 2026-12-17
[10] NCSC, 2022-05-10 (revize 2023-06-07), Cloud security shared responsibility model, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/cloud-security-shared-responsibility-model (co zůstává na zákazníkovi u SaaS), accessed 2026-12-17
[11] G. Avelino, L. Passos, A. Hora, M. T. Valente, 2016, A Novel Approach for Estimating Truck Factors, ICPC 2016, https://arxiv.org/abs/1604.06766v1 (definice truck factor, 65 % ze 133 projektů má 1–2), accessed 2026-12-17
[12] NCSC, 2026-04-09 (revize 2026-07-21), Small Business Guide, https://www.ncsc.gov.uk/collection/small-business-guide (bezpečnost není věc jednoho člověka), accessed 2026-12-17
