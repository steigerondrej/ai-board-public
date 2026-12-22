# Success target, Stop-loss and reversibility: how to tell in time that a decision is not working out
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[12]
Context: The Devil's advocate, on a big decision of a small or mid-sized company (10-200 people; model case: a cleaning service opens a new city), checks whether the Success target and the Stop-loss really allow stopping in time, and after the deadline checks whether the Stop-loss was triggered. What the Success target and the Stop-loss are, and what a reversible and an irreversible decision is, is in the shared chapter `roles/cro/knowledge/owner-recommendations.md`, the premortem is in `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`; here is only what is extra for the Devil's advocate. Does not apply to evaluating A/B tests or as legal advice on contracts.

## Rules and procedures
### What makes a Stop-loss usable
- A goal comes with a list of stopping criteria (kill criteria) with a measurable threshold and a time window, e.g. "I will stop development if I don't meet these milestones within two months" [1].
- A goal also comes with dates set in advance for recalculating whether it is still worth pursuing; conditions, knowledge and priorities change in the meantime [1]. 🟡 The wording "state + date" comes from A. Duke's book Quit (2022), original not opened.
- A tripwire is a signal set in advance for when the decision is reopened; example: instead of rules, plan in advance a review of complaints in 6 months [2].
- In an experiment (193 students, budget of 10M USD), a minimum set in advance, below which the approach changes, reduced further investment in the failing option from **5.1 to 3.9M**; merely writing down pros and cons did not help (5.1) [4].
- The minimum is set before the first feedback, as precisely and unambiguously as possible, so that a bad result cannot be explained away as "unclear" [4]. When the plan expects a miss, retreat is legitimate [4].
- A vague wording ("if it doesn't work", "if it doesn't prove itself") has no threshold, date or step, so it can't be declared at the deadline [1][4] [product].
- Every Stop-loss also has a **step** (stop, scale down, reverse) and **who declares it** [product].

### The Stop-loss must come before irreversible damage
- Postpone big commitments until evidence from the previous milestone shows that the next step is justified; each milestone comes with a list of assumptions that can be verified at it [3].
- Verify assumptions as cheaply as possible (subcontracting, buying a small plant instead of a new factory); weak ideas can be abandoned long before big investments [3].
- A system of indicators should contain outcome indicators and their driver indicators, linked by cause and effect [11]. For the Stop-loss: a branch's profit shows up in half a year, while inquiries, signed contracts and people leaving show up in weeks [product].
- **Reachability test** [product]: a Stop-loss that cannot occur by the review date (the indicator doesn't exist by then, or is measured only after a long contract is signed) is fake. The Devil's advocate compares the Stop-loss date with the date of the first irreversible step: end of the probation period, lease extension, equipment order, data migration.

### Noise and small numbers
- A control chart has a center line and limits, usually 3 sigma; in a stable process almost all points lie inside. A point outside or a non-random pattern (25 of 30 points above the average) is a signal to investigate [7].
- Other rules: 2 of 3 points beyond 2 sigma, 4 of 5 beyond 1 sigma, 8 in a row on one side. More rules mean more false alarms: on average 1 per **91.75** points instead of 1 per **371** [8].
- Reliable limits need at least **15 points**; with fewer points, only a run chart. The boundary between chance and cause is **6-7 points** in a row; with monthly data you can react after 6 points, with weekly data it is better to wait longer [9].
- Comparing two numbers ("last month 88%, now 89%") says nothing. When the target lies between the limits, the process hits it and misses it by chance [9].
- Consequence [product]: a threshold inside normal variation decides nothing. A monthly indicator gives 6 points only after half a year; a Stop-loss at 3 months must therefore be measured weekly, or have its threshold outside limits calculated from the last 15+ points.
- A share from a small sample is uncertain: 4 of 20 gives an exact (binomial) 90% bound of roughly **7-40%** [10]. The Wilson interval calculation is in [10].

### Why Stop-losses are not kept
- Escalation of commitment: staying with a losing course even after very bad news, first described by Staw 1976 [5][6].
- Meta-analysis of 166 independent samples: personal responsibility for the original decision increases escalation (ρ = **0.26**; 54 samples, 8,625 people), closeness to completion more (**0.39**), threat to reputation most (**0.47**) [5].
- Sunk costs alone are weaker than is said: without simultaneous information about "almost done", the confidence interval contains zero [5]. The more dangerous argument is "we're already 80% done" [5].
- Escalation is reduced by anticipated regret (ρ = −0.43), information about missed opportunity (−0.38) and information gathering (−0.35) [5]. With high personal responsibility, however, information about missed opportunity strengthened escalation [5].
- Shared authority (the decision is checked by several people) strengthened escalation (ρ = 0.49 versus 0.26; only 4 samples, take with caution) [5].
- Evaluation by outcome raised further investment to **5.8M**, evaluation by process lowered it to **4.0M**, and reassurance that the outcome says nothing about ability to 4.3M (baseline 5.1) [4]. 🟡 A later replication did not confirm the effects of evaluation by process (seen only in a search summary, unverified).
- **Who declares the Stop-loss:** research advises moving the decision to continue to someone other than the person who started [5], and appointing a keeper of the assumptions, whose formal task is to verify assumptions at each milestone; without them nobody does it under pressure [3]. For us [product]: the role that owns the data measures (COO, CFO), the Devil's advocate states at the review whether the Stop-loss was triggered, the owner decides. The proposer neither declares nor cancels it.

### Reversibility in practice
- What makes a step irreversible [product]: contracts for an indefinite period with a long notice period, people past the probation period, data migration with no way back, promises to customers (price, scope, deadline), public announcement.
- Labour Code (zákoník práce): probation period at most **4 months** (managers 8), fixed term at most **3 years** and renewable at most twice, notice period at least **2 months** and it runs from the day the notice is delivered [12]. So hiring is reversible mainly until the end of the probation period [12] [product].
- How to make a step reversible: a pilot or trial version (one district, one customer), subcontracting before own capacity [3]; fixed term with an option instead of indefinite, running the old and new system in parallel until the Stop-loss date, a written return plan (who, what, for how much, by when) [product].
- Reversibility costs something (a shorter lease tends to be pricier). The Devil's advocate compares it with the loss the company would bear if the Stop-loss occurred and the step could no longer be reversed [product].

## How the Devil's advocate uses this
- It goes through the Stop-loss of every big decision with a checklist and writes the findings as tripwires, not as its own strategy [product]. **A good Stop-loss:**
  1. **Threshold:** an indicator and a number, not a feeling [1][4].
  2. **Deadline before the irreversible step:** the review date lies before the end of the probation period, the lease extension, the migration [3].
  3. **Leading indicator:** measures what drives the result, not only the result half a year later [11].
  4. **Outside the noise:** the threshold lies outside normal variation, or there are enough points (weekly instead of monthly) [9].
  5. **Step:** what is done when it triggers, including a return plan [4] [product].
  6. **Who:** who measures and who declares; not the proposer [3][5].
  7. **Written in advance:** in the decision log before the first numbers arrive [4].
- **Example.** Bad: "Stop-loss: if the Brno branch isn't profitable by the end of the year, we'll consider closing it." The threshold is missing (what is "profitable"), profit shows up late, "consider" is not a step, and a 5-year lease is signed right away.
- Corrected: "Stop-loss: as of 31 Mar (12 weeks from the 1 Jan start) fewer than 15 signed regular customers, or 4 weeks in a row with inquiries below the lower limit from the pilot (6 per week). Step: we don't hire the second crew, we move the 3 people in probation to Prague or part ways with them, we don't extend the 6-month fixed-term lease. Measured by the COO from the CRM, declared at the review by the Devil's advocate, decided by the owner." The 31 Mar deadline lies before the end of the probation period (30 Apr) and of the lease (30 Jun) [12] [product].
- At the review after the deadline, it compares reality with the Stop-loss written in advance. It does not accept a threshold moved after the fact without new data; it flags the arguments "we're almost done" and "we've put so much into it" as known sources of escalation [4][5].

## Common mistakes
- A Stop-loss without a number or without a deadline ("if it doesn't work out, we'll consider") [1][4].
- A Stop-loss that measures only the outcome, which shows up after the irreversible step (the branch's annual profit, a 5-year lease signed in advance) [3][11].
- A threshold inside normal variation, so the Stop-loss triggers or doesn't by chance; deciding by comparing two months [9].
- Taking 3 monthly points as a trend; limits need at least 15 points [9].
- Presenting a share from a small sample as an exact number ("4 of 20 = 20%") [10].
- Letting the person who proposed the decision and defends it declare the Stop-loss [5].
- Moving the threshold after a miss ("let's give it another month") instead of declaring [4][5].
- Evaluating people by the outcome of the decision instead of by the process, thereby pushing them toward escalation [4].
- Relying on more reviewers to prevent escalation; shared authority strengthened it in the meta-analysis [5].
- Treating hiring after the probation period or an indefinite-term contract as a reversible step [12].

## Sources
[1] Wharton Executive Education (příspěvek Annie Duke, podle knihy Quit: The Power of Knowing When to Walk Away, Portfolio/Penguin 2022), It's Not You, It's Your Goals: Knowing When to Quit, Nano Tools for Leaders, 2023, https://executiveeducation.wharton.upenn.edu/wp-content/uploads/2023/05/NanoTool-2023-05.pdf (kill criteria, intervaly přepočtu), accessed 2026-12-17
[2] ICMA (shrnutí vystoupení Dana Heatha, spoluautora knihy Decisive, Crown 2013), Decisive, 2014-09-16, https://icma.org/articles/article/decisive (pojistka, revize za 6 měsíců; kniha sama neotevřena), accessed 2026-12-17
[3] Rita Gunther McGrath, Ian C. MacMillan, Discovery-Driven Planning, Harvard Business Review, 1995 (reprint 95406), https://hbr.org/1995/07/discovery-driven-planning (plný text přes kopii reprintu; milníky, odklad velkých závazků, strážce předpokladů), accessed 2026-12-17
[4] Itamar Simonson, Barry M. Staw, Deescalation Strategies: A Comparison of Techniques for Reducing Commitment to Losing Courses of Action, Journal of Applied Psychology 77(4), 419–426, 1992, https://doi.org/10.1037/0021-9010.77.4.419 (plný text; minimální cíle, hodnocení postupu proti výsledku), accessed 2026-12-17
[5] Dustin J. Sleesman, Donald E. Conlon, Gerry McNamara, Jonathan E. Miles, Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment, Academy of Management Journal 55(3), 541–562, 2012, https://doi.org/10.5465/amj.2010.0696 (plný text; tabulky 2 a 3), accessed 2026-12-17
[6] Barry M. Staw, Knee-deep in the big muddy: A study of escalating commitment to a chosen course of action, Organizational Behavior and Human Performance 16(1), 27–44, 1976, https://doi.org/10.1016/0030-5073(76)90005-2 (ověřeny jen bibliografické údaje přes OpenAlex, obsah podle [4] a [5]), accessed 2026-12-17
[7] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.1 What are Control Charts?, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm (meze 3 sigma, signály), accessed 2026-12-17
[8] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts? (pravidla Western Electric), https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm (pravidla a četnost planých poplachů), accessed 2026-12-17
[9] NHS England, Making data count: The Essentials, 2023, https://www.wsh.nhs.uk/asset-library/making-data-count-the-essentials.pdf (aspoň 15 bodů, 6–7 bodů po sobě, srovnání dvou čísel, cíl mezi mezemi), accessed 2026-12-17
[10] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals, https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm (Wilsonův interval, příklad 4 z 20), accessed 2026-12-17
[11] Robert S. Kaplan, David P. Norton, Linking the Balanced Scorecard to Strategy, California Management Review 39(1), 1996, https://cmr.berkeley.edu/1996/11/39-1-linking-the-balanced-scorecard-to-strategy (jen abstrakt: výsledné a hnací ukazatele), accessed 2026-12-17
[12] Zákon č. 262/2006 Sb., zákoník práce, § 35, § 39 odst. 2, § 51, znění účinné od 1. 11. 2026, https://www.zakonyprolidi.cz/cs/2006-262, accessed 2026-12-17
