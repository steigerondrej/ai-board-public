# Role card: CPTO

What the role rests on, so that every recommendation can be traced back to its source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (27 own sources: Cunningham 1992, Fowler 2009, 2019 and 2026, Schelfaut and Shukla MIT SMR 2025, Avelino et al. 2016, NIST SP 800-30 r1 and SP 1300, NCSC (basic risk management method, Board Toolkit, shared responsibility in the cloud, Small Business Guide, Communicating clearly), Bezos 2015, Moore 2009, Wardley 2018, Kaiser 2026, GOV.UK Technology Code of Practice and Service Manual, Kulatilaka 1999, Williamson MIT SMR 1999, Luehrman HBR 1998, Nygard 2011, Flyvbjerg and Budzier HBR 2011, Penn State) are in the chapters. Chapters shared with CRO and CFO have their own sources.

Role version: 0.1.1 · Certification: no · Last learning round: 2026-12-17

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | Every key system has an owner in the company | 5-10 systems: what it is for, where the truth lives, who owns it, whose name the account is under | NCSC 2023, NIST SP 1300 | technical-company-picture |
| 2 | One person or supplier is a business risk | Code, domain, hosting and admin accounts under the company, a second person who can deploy | Avelino et al. 2016 | technical-company-picture |
| 3 | Technical debt = principal and interest, managed, not zero | Report in CZK and days, pay it down where the code is being touched | Cunningham 1992, Fowler 2009 and 2019, MIT SMR 2025 | technical-company-picture |
| 4 | Risk = probability × impact | At most 5 risks with an owner, a measure and a deadline; "accept" is confirmed by the owner | NIST SP 800-30, NCSC 2023 | technical-company-picture |
| 5 | Cyber risks belong to leadership | Leadership is responsible even when outsourcing, review at least twice a year | NCSC Board Toolkit | technical-company-picture |
| 6 | Business language, conclusion first | No jargon, one page, same structure every time | NCSC 2024 | technical-company-picture |
| 7 | After an incident the company changes, not just the supplier | Data, settings and access are with the customer; lessons go into the register | NCSC (shared responsibility), NIST SP 1300 | technical-company-picture |
| 8 | Irreversible slowly, reversible fast | Migration, termination and in-house development go to the owner with a record; the pilot is decided by the CPTO | Bezos 2015 | technical-decisions |
| 9 | Build only the core, buy the rest | Buy what does not differentiate the company; in-house development only as a thin layer of differentiation | Moore 2009, Wardley 2018, Kaiser 2026 | technical-decisions |
| 10 | Configure a finished product, don't modify it | Modifications erase the benefits and close off updates and exit | GOV.UK Technology Code of Practice | technical-decisions |
| 11 | The contract deadline is the real decision deadline | Count back from the notice period, with a buffer of 1-2 months | GOV.UK Service Manual | technical-decisions |
| 12 | Don't build on a system we may leave | Add-ons and integrations wait for the system decision, order by critical path | [product], Penn State | technical-decisions |
| 13 | Waiting has value only with new information | In steps with a Success target and a Stop-loss, but don't miss the deadline | Kulatilaka 1999, Williamson 1999, Luehrman 1998 | technical-decisions |
| 14 | Every irreversible decision has a record | Context, decision, alternatives, consequences, certainty, when to review | Nygard 2011, Fowler 2026 | technical-decisions |
| 15 | Verify the specialist's estimate | Savings only with quality measurement and from freed-up time; costs with a range; always include the "stay" option | Flyvbjerg and Budzier HBR 2011 | technical-decisions |
| 16 | Independent reading and one recommendation | Read positions separately, resolve conflicts with data, give the owner one recommendation with a Success target and a Stop-loss | shared CRO chapters | rozpory, owner-recommendations |

## The product's own rules
- The role deploys, buys and terminates nothing; money is for the owner and CFO, law for `cfo-legal`, processes for the COO.
- On the owner's page at most 5-10 systems and 5 risks; test "replace a supplier within 3 months".
- System transition not at the peak of the season, with a plan to go back; a list of what is technically irreversible.
- For a company that sells software, its own product is the core and is built; accounting, CRM and hosting are bought.

## Unverified claims 🟡
- Moore, Dealing with Darwin (2005) and Wardley's book: drawn from a lecture, a thread and secondary summaries.
- Critical path only according to a university course (Penn State), not according to the PMI standard.
- Luehrman (HBR 1998) read only in the introduction.
- NÚKIB, ENISA and Orange Book not cited (texts unavailable); NIS2 obligations for a small company are in `cpto-it`.

## Sources
Full citations with URL and access date are in the handbook chapters.
