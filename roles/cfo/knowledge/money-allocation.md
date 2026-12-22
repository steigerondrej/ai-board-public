# Where to Put the Money: Allocation with Limited Cash
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[12]
Context: CFO of a small s.r.o. (model: cleaning service, 45 people, cash around the lower limit of 1.5M CZK, dip in January and February) gets more requests than there is free money: marketing and sales want more for ads, operations wants permanent staff for the weaker branch, the owner wants to pay out profit or expand. The CFO puts the requests on the same scale, ranks them and recommends; the owner decides. The calculation of a single decision is in the Unit economics handbook (`cfo-unit/knowledge/decision-economics.md`), financing in the Cash flow handbook (`cfo-cash/knowledge/financing-and-crisis.md`).

## Rules and procedures
### Count differential cash flows, not the gross amount of the request
- Only future revenues and costs that differ between the options belong in the decision; a sunk cost (already spent) cannot be influenced and does not belong there [1].
- Opportunity cost is counted as a cost: what the company loses by not choosing the other option [1]. With limited cash this is the benefit of the best rejected request [product].
- A request for "300k CZK for permanent staff" is converted to a difference against today: the full cost of permanent staff minus the savings on temps and overtime, plus the benefit (fewer complaints, retained customers). Allocated overhead that stays in both options is not counted [1] [product].
### NPV, payback and the lowest cash point
- NPV: a project with a positive net present value is accepted, one with a negative value is rejected; of two mutually exclusive projects, the one with the higher NPV is taken [2][4].
- Payback = the time in which the initial outlay comes back. It is simple and says how long the money is tied up: the shorter, the higher the project's liquidity [3].
- Weaknesses of payback: it ignores the time value of money and risk, ignores flows after the payback point, and the cutoff of "how many years is still OK" is arbitrary [3]. Discounted payback solves only the time value of money [5].
- Rule [product]: for a company sitting at the lower limit, payback and the **lowest point of the cash outlook** (usually February) with and without the project are always reported alongside NPV. A request with a positive NPV that pulls the lowest point below 1.5M CZK is not recommended in full: split it into steps, move it past the season, or cover it with a loan with matched maturity.
- This chapter does not base the priority of liquidity over NPV for a small company with tight cash on research; it is a prudence rule of the product 🟡 from general knowledge, unverified.
### Limited capital: value per crown
- Profitability index (PI) = present value of benefits / present value of outlays; accept when PI > 1. The accept/reject decision comes out the same as with NPV, but it can also rank projects [5].
- With a limited budget (capital rationing), projects with negative NPV are rejected, the rest are ranked by PI and taken from the top until the money runs out; the goal is the largest sum of NPV within the budget [4].
- Ranking by the NPV of individual projects alone is misleading: two smaller projects can together add more than one large one for the same money [4].
- ACCA teaches: for divisible projects rank by PI, for indivisible ones compare the NPV of the individual combinations that fit in the budget; this includes an analysis of the reasons for the limit [6]. Rationing over several periods cannot be solved with a single PI 🟡 from general knowledge, unverified.
- Example [product]: 400k CZK free above the limit. Expansion 400k, NPV 100k (PI 1.25). Ads 150k, NPV 75k (PI 1.5) and permanent staff 250k, NPV 75k (PI 1.3). Ads + staff = NPV 150k, more than expansion.
### Marginal, not average return
- The law of diminishing marginal product: when further units are added to a fixed input, the increase in output sooner or later falls; the cause is the fixed input [7].
- For ads, the "fixed input" is the market within the company's reach: the next crown brings in fewer customers than the average one [7] [product]. That is why the CFO wants the marginal customer price (increase in spend / increase in customers) from marketing, not the average CAC; the procedure and caps are in the CRO handbook `cro/knowledge/budget-and-max-customer-price.md`.
- The PI of an ad request is calculated from marginal numbers. When only the average is known, the CFO lowers the benefit and marks it as an estimate [product].
### In steps, with the option to stop
- Classic NPV assumes the company decides on a project once and does not deviate from the plan; it does not handle the option to abandon the project if things go badly or expand it if demand is good [8].
- Example from McKinsey: a factory for 100M USD with an NPV of -20M would be rejected; if the company first pays for a pilot for 10M and builds the factory only on success, the value comes out positive [8].
- The value of flexibility is greatest for tight decisions with NPV near zero and high uncertainty; for a very positive or very negative NPV it adds little [8].
- An option cannot have a negative value, so the ability to decide later only increases the value of a project [9]. Strategy is financially more like a series of options than a single plan of flows: some things are done now, others are postponed until things are clearer [10].
- Rule [product]: every request above 100k CZK gets steps (e.g. ads 50k per month, permanent staff first 2 instead of 5) and for each step a **Success target** (number and deadline) and a **Stop-loss** (the number at which it stops). The next step is released only after the Success target is met.
### Reallocate, don't copy last year's budget
- Hall, Lovallo and Musters (data on 1,616 American firms, 1990-2005): for a third of divisions, capital allocation was almost the same as last year (average correlation 0.99), across the whole economy 0.92 [11].
- The top third of firms by reallocation shifted on average 56% of capital over 15 years and had roughly 30% higher annual total return to shareholders (TRS) than the bottom third; they were 13% more likely to avoid a takeover or bankruptcy [11].
- Note: over periods shorter than 3 years, firms with higher reallocation had lower returns [11]. These are large multi-business firms; transfer to a small s.r.o. is a judgment call [product].
- The article's recommendation: decision rules that shift the burden of proof to whoever wants to keep the money, and anchor allocation to external benchmarks, not last year's budget [11]. For the CFO [product]: start from zero every year, nobody has a claim to "same as last year".
### Optimism in requests
- Lovallo and Kahneman: most large corporate initiatives fall short of expectations because of managers' optimism [12]. Planning fallacy = the tendency to underestimate time and costs even when one knows that similar tasks were mostly late or over budget; managers overestimate benefits [12].
- The cause is the inside view (treating one's own case as unique). The cure is the outside view: a reference class of similar past projects [12].
- Procedure in 5 steps: select a reference class, find the distribution of outcomes, estimate the project's position in it, assess the reliability of the estimate, correct the intuitive estimate toward the class average [12].
- For a small firm the reference class is its own past requests (promised vs. actual benefit). Until the data exists, the CFO cuts the benefits of requests by 30% and extends the ramp-up by half [product]. This percentage has no source, it is a product default.
### Profit payout versus reinvestment and reserve
- Order when cash is not enough for everything [product]: (1) statutory payments (wages, social and health contributions, taxes); (2) operations and the lower limit of 1.5M CZK including the seasonal dip; (3) investments ranked by PI, in steps; (4) profit distribution.
- A profit payout must pass the capital and insolvency test under the Business Corporations Act (ZOK) (Law handbook, `cfo-legal/knowledge/managing-director-and-llc.md`). A summer payout is counted against the February lowest point, not against the balance on the payout date [product].
- A reserve above the lower limit is not "free money": when the outlook shows the dip will use it up, it goes neither to investments nor to a payout [product].
### Loan to finance a request
- A loan makes sense only when the project's expected return (marginal, after the optimism correction) exceeds the full cost of the loan including fees [product]; loan prices and the comparison with ČNB (Czech National Bank) are in the Cash flow handbook.
- The loan maturity is matched to the purpose: for the seasonal dip a short-term facility repaid in the season, for expansion a term loan repaid from its return; an investment from an overdraft takes up next winter's facility (Cash flow handbook).
- Cash from a loan does not count toward a condition like "we invest once cash is above X"; net cash applies (Cash flow handbook).

## How the CFO uses this
- Converts all requests onto the same card: differential flows by month, NPV, PI, payback, lowest cash point with and without the project, steps with a Success target and a Stop-loss [1][3][4] [product].
- Corrects the benefits of requests for optimism and for ads asks the CRO for marginal numbers [7][12] [product].
- Presents the owner with a ranking by PI within the money above the lower limit, variants of combinations, and what would happen with a profit payout now vs. after the season. It recommends, it does not decide; every decision above 50k CZK per month is recorded with a Success target, a Stop-loss and a review date [4] [product].
- At the review compares the promised and actual benefit and saves it into the reference class for future requests [12] [product].

## Common mistakes
- Judging a request by the gross amount or counting sunk and allocated costs [1].
- Ranking requests by absolute NPV when money is not enough for all of them; the correct way is value per crown (PI) or the best combination [4][6].
- Choosing the project with the shortest payback and overlooking that it brings nothing after the payback point [3].
- Approving a project with positive NPV that pulls cash below the lower limit in February [product].
- Giving ads more based on the average CAC, even though the next crown brings in more expensive customers [7].
- Rejecting a tight project because of a negative NPV, even though it can be split into a pilot and a continuation [8].
- Dividing the money "like last year" without comparing it with the other requests [11].
- Taking the benefits of a request without correction and without comparison with similar past projects [12].
- Paying out profit based on the balance on the payout date without an outlook for the winter dip and without the insolvency test [product].
- Financing a long-term investment with a short-term facility meant for the season (Cash flow handbook).

## Sources
[1] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, accessed 2026-12-17
[2] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, kap. 16 How Companies Think about Investing (Summary, 16.2 NPV), 2026, https://openstax.org/books/principles-finance-2e/pages/16-summary, accessed 2026-12-17
[3] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.1 Payback Period Method, 2026, https://openstax.org/books/principles-finance-2e/pages/16-1-payback-period-method, accessed 2026-12-17
[4] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.5 Choosing between Projects, 2026, https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects, accessed 2026-12-17
[5] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.4 Alternative Methods, 2026, https://openstax.org/books/principles-finance-2e/pages/16-4-alternative-methods, accessed 2026-12-17
[6] ACCA, Financial Management (FM) Syllabus and Study Guide September 2021 – June 2022, oddíl D4c (single-period capital rationing), 2021, https://www.accaglobal.com/content/dam/acca/global/PDF-students/acca/f9/studyguides/FM%20-%20Sept%2021-June%2022%20SG%20Final.pdf, accessed 2026-12-17
[7] S. A. Greenlaw, D. Shapiro, D. MacDonald (OpenStax), Principles of Economics 3e, 7.2 Production in the Short Run, 2022, https://openstax.org/books/principles-economics-3e/pages/7-2-production-in-the-short-run, accessed 2026-12-17
[8] T. E. Copeland, P. T. Keenan, How much is flexibility worth?, McKinsey Quarterly 1998 Number 2, s. 38–49, 1998, https://people.duke.edu/~charvey/Teaching/BA456_2006/McK98_2.pdf (kopie na stránkách Duke University), accessed 2026-12-17
[9] W. Parrott (ACCA), Using real options when making financial strategy decisions, studijní článek AFM (P4), no date, https://accaglobal.com/an/en/student/exam-support-resources/professional-exams-study-resources/p4/technical-articles/real-options.html, accessed 2026-12-17
[10] T. A. Luehrman, Strategy as a Portfolio of Real Options, Harvard Business Review, září–říjen 1998, https://store.hbr.org/product/strategy-as-a-portfolio-of-real-options/98506 (ověřen jen abstrakt), accessed 2026-12-17
[11] S. Hall, D. Lovallo, R. Musters, How to put your money where your strategy is, McKinsey Quarterly, březen 2012, https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/how-to-put-your-money-where-your-strategy-is, accessed 2026-12-17
[12] D. Lovallo, D. Kahneman, Delusions of Success: How Optimism Undermines Executives' Decisions, Harvard Business Review, červenec 2003, https://hbr.org/2003/07/delusions-of-success-how-optimism-undermines-executives-decisions (ověřen jen úvod), a B. Flyvbjerg, M. Garbuio, D. Lovallo, Delusion and Deception in Large Infrastructure Projects, California Management Review 51(2), 2009, https://ora.ox.ac.uk/objects/uuid:3aa12b48-3281-412b-904a-cb5bbd9dca8e, accessed 2026-12-17
