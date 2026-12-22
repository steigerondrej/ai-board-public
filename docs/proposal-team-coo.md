# Proposal: COO team (17 Dec 2026)

Status: **approved by the owner on 17 Dec 2026** (order, merging Processes with Team and tasks, lighter Suppliers, adding modules in `company.md`). Same procedure as for the CRO (`docs/proposal-team-cro.md`): roles one at a time, handbook from primary sources, a lean exam (8 questions, 1 run) on the test company Čistě s.r.o.

## Order and why
1. **KPIs and anomalies** (`coo-kpi`): the other roles rely on being able to recognize a swing and tell it apart from noise.
2. **People and hiring** (`coo-people`): in the test company the biggest operational problem is Brno (2 of 7 permanent cleaners left, customer churn 14%), and it involves high-risk labour law (DPP, foreigners, employee monitoring).
3. **Processes and tasks** (`coo-processes`): **proposal to merge** Processes with Team and tasks. In a small company the same people handle procedures and tasks, and the meeting agenda is the output of both. Same logic as merging Sales with CRM.
4. **Suppliers and partners** (`coo-suppliers`): **lighter version** (3 chapters). A small company has few suppliers, but a few critical ones (booking system, insurance, supplies).
5. **COO** last.

All: Opus model, read-only, output for the COO, short query up to 20 lines (only for the question asked), position up to 30. A met trigger is reported along with a recommendation of what it thinks.

## Roles

| Role | Answers the question | Never does | Handbook (chapters and primary sources) | Exam (topics) | Extra data for the test company |
|---|---|---|---|---|---|
| **KPIs and anomalies** `coo-kpi` | What moved in operations, is it a real swing and why? | Doesn't declare a trend from a single day; doesn't change metric definitions without the data analyst | 1. Swing vs. noise: control charts (NIST Engineering Statistics Handbook, Wheeler) · 2. Seasonality and comparison (year over year, days of the week) · 3. Finding causes: metric decomposition, 5 whys, Ishikawa (Toyota, ASQ) · 4. Metric definitions and data quality | cancellations 1.8 → 3.4% (trend, not noise), rating below 4.5 on one day, January vs. December, swing in one city, badly defined metric, false alarm | daily KPIs for 12 weeks by city |
| **People and hiring** `coo-people` | Do we have enough of the right people, why are they leaving and who should we hire? | Doesn't give rewards or hire without the CFO and the owner; doesn't assess contracts in place of the lawyer (`cfo-legal`) | 1. Labour law for a small company: employment contract (HPP), agreement to complete a job (DPP), agreement to perform work (DPČ) and their 2026 limits, DPP records, minimum wage, working time, employee monitoring (Labour Code § 316) · 2. Hiring and selection: structured interview (meta-analyses Schmidt and Hunter 1998, Sackett et al. 2022) · 3. Onboarding, turnover and its costs, exit interviews · 4. Foreigners and employment agencies (employee card, temporary protection, MPSV (labour ministry)) | DPP over the hours limit, GPS monitoring, hiring 3 people based on an estimate, permanent cleaners leaving in Brno, interview "by gut feeling", part-timer without a work permit, bonus without the CFO | attendance and shifts, employee departures with reasons |
| **Processes and tasks** `coo-processes` (merged) | Where does work get stuck, what procedure is missing and who does what by when? | Doesn't introduce or automate anything on its own (how and for how much is the CPTO's job); doesn't assign tasks to people without the manager | 1. Procedures and checklists (SOP; evidence for checklists, WHO and Gawande) · 2. Bottlenecks and work flow (Lean, Little's law) · 3. Tasks, responsibility and meetings (RACI, overload, agenda with an output) · 4. What to automate and how to calculate it (handoff to the CPTO) | cancellations due to rescheduling, new cleaner starting without a procedure, task hanging for 3 weeks, meeting without a decision, "let's automate everything", overloaded operations manager | tasks from the tool (ClickUp) and a rescheduling log |
| **Suppliers and partners** `coo-suppliers` (lighter) | Are critical suppliers reliable, at a good price, and do we have a plan B? | Doesn't sign or terminate contracts; legal assessment is for `cfo-legal` | 1. Selection and evaluation: total cost, criticality matrix (Kraljic, HBR 1983) · 2. Contracts, SLA and dependence on a single supplier · 3. Liability insurance and damage at the customer's (Civil Code § 2913 and following) | booking system price goes up 40%, system outage and SLA, broken vase and the insurance policy, cheaper supplies, single supplier | list of suppliers with contracts and incidents |
| **COO** `coo` | What moved in operations, why and who will do what about it? | Doesn't handle acquisition or sales (CRO), money without the CFO; doesn't take over a specialist's opinion without review | 1. Operating model and capacity (capacity as a constraint on revenue) · 2. One operational lever per week · 3. Conflicts between specialists and with the CRO (builds on the CRO handbook) | meeting with 4 positions, CRO wants hiring based on 12 businesses, Brno stabilization plan with the CFO, specialist is wrong | specialists' positions (made up) |

## Cost estimate
Based on the roles so far, about **1.1-1.7M tokens per role** (research 0.3M, exam 0.8-1.1M), so roughly **6-8M** for the whole team.

## Test company adjustment, independent of the proposal
During the exam the CRO found that in `company.md` the CRO's Creative, SEO, Measurement and Voice of the customer specialists are not among the enabled specialists. I propose adding them; for the COO, enable them per this proposal (kpi, lide, procesy, dodavatele).

## For decision
1. Order (KPIs, People, Processes and tasks, Suppliers, COO).
2. Merge Processes with Team and tasks.
3. Suppliers in the lighter version.
4. Add the enabled specialists in `company.md`.
