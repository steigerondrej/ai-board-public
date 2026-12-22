# Safe and gradual rollout
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[7]
Context: applies to connecting data and launching AI roles in a small company. Does not apply to companies in regulated industries (healthcare, finance), where there are additional sector-specific obligations, and does not replace legal assessment (GDPR, AI Act).

## Rules and procedures
- Least privilege: only the access needed for the given task, including for processes acting on behalf of a user. Separate roles and accounts are created for this [1].
- Secrets (passwords, API keys, tokens) do not belong in code, configuration, or in email and SMS. They belong in a secrets manager with auditing and rotation [2].
- As few people as possible with direct access to secrets, handover automated [2].
- If a leak is suspected: invalidate, replace, remove, and review the access logs [2].
- Start with the simplest solution and add complexity or autonomy only when it demonstrably improves the result [3].
- Autonomy means higher costs and the risk that errors add up. Hence checkpoints with a human, limits (e.g. max number of steps), and tests in an isolated environment [3].
- Roles and responsibilities in human oversight of AI should be written down, and oversight processes defined, verified, and documented [4] (GOVERN 3.2, MAP 3.5).
- The level of safeguards matches the risk the company is willing to bear [4] (GOVERN 1.3).
- A checklist at fixed stops works: the WHO 19 items at three moments (before anesthesia, before incision, before leaving the operating room) [5]. In 8 hospitals, mortality fell from **1.5%** to **0.8%** and complications from **11.0%** to **7.0%** (3,733 vs. 3,955 patients) [6]. It was a before-and-after comparison, not a randomized study [6].
- Adapting the list to local conditions is desirable [5].
- First test ideas on prototypes and the riskiest assumptions (alpha), then live operation with a limited group (private beta), and only after evaluation for everyone [7]. Let the old way keep running until the new one is live [7].

## How the Guide uses this
- **Read-only data, one source at a time** [1]: a separate account or key with the narrowest scope for each system, verified by a test query. Write access is not enabled at setup at all (product choice).
- **No password in chat or in a document** [2]: the owner enters the access themselves into a secrets manager or via OAuth. If the owner types a password into chat anyway, the Guide does not use it and recommends changing it [2].
- **"Learning" mode for each type of decision** [3][4]: the role proposes, the owner decides. It raises autonomy for a given type only after a series of correct proposals (the threshold is a product choice) and only up to the money limit for the Chief of Staff.
- **Who oversees is written down** [4]: in the company card, for each role, what it may do on its own, what it proposes, and who approves.
- **Bit by bit with a trial** [7]: every connection (data source, board meeting, action from the catalog) has a trial run on real data before it is switched on live. The hard number from the run is compared with what the owner knows.
- **Go-live only via checklist** [5][6]: fixed stops (after connecting data, before the first board meeting, before enabling proactivity) and items that must pass: test query, metrics with bands, the threshold for a big decision, money limit, exam questions passed. What does not pass goes to the backlog.
- **Way back** [7]: the existing way of running things (Excel, meetings) runs in parallel until the board gets through its first month.

## Common mistakes
- Giving admin access or write access "just in case" instead of read-only [1].
- Having a password sent into chat or saving it in the company card [2].
- Turning on full autonomy right away because "the model is smart" [3].
- Treating the checklist as a formality at the end instead of fixed stops during rollout [5].
- Launching everything at once without a trial run and without a way back [7].
- Claiming that the checklist "guarantees" the result: study [6] shows an association, not proof of cause.

## Sources
[1] Security and Privacy Controls for Information Systems and Organizations, SP 800-53 Rev. 5, kontrola AC-6 Least Privilege, NIST Joint Task Force, 2020 (katalog OSCAL verze 5.2.0), https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final (text AC-6 z https://github.com/usnistgov/oscal-content), accessed 2026-12-16
[2] Secrets Management Cheat Sheet, OWASP Cheat Sheet Series, no date, https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, accessed 2026-12-16 (explicitly mentions email and SMS; chat and documents are our analogy)
[3] Building effective agents, Erik Schluntz a Barry Zhang, Anthropic, 2024, https://www.anthropic.com/engineering/building-effective-agents, accessed 2026-12-16
[4] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, NIST, 2023, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, accessed 2026-12-16
[5] WHO Surgical Safety Checklist (Tool and resources), Světová zdravotnická organizace, 2009, https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery/tool-and-resources, accessed 2026-12-16
[6] A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population, Haynes AB, Weiser TG, Berry WR, Lipsitz SR, … Gawande AA, NEJM 360(5):491–499, 2009, https://doi.org/10.1056/NEJMsa0810119, accessed 2026-12-16 (verified via Crossref and the PubMed abstract)
[7] How the alpha phase works a How the beta phase works, GOV.UK Service Manual (Government Digital Service), no date, https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works a https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works, accessed 2026-12-16
