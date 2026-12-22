# Capacity and operating model
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]-[10]
Context: A cleaning company sells hours of specific people at a specific time. The COO must be able to say how much work the company can carry, where the reserve is, and when growth in orders starts to damage quality and the team.

## Rules and procedures
### A service cannot be stored
- The literature on capacity management was written mainly for manufacturing, and services are not just "goods with a few peculiarities" [1]. An unused cleaner hour on Tuesday morning is lost, it cannot be moved to Friday 🟡 from general knowledge, unverified.
- Sasser proposed two basic strategies: capacity chases demand (chase) and constant capacity with demand management (level). Armistead and Clark added a third, "coping" (surviving a peak that cannot be covered) [2].
- How well a company matches capacity to demand directly affects service quality and people's productivity. According to research, companies often handle the "coping" situation badly [2].
### Chase vs. level in practice
- Chase: more shifts and part-timers at the peak, fewer outside it. Level: a stable team, and demand is pushed into free windows (pricing, discounts on less popular days, regular slots) 🟡 from general knowledge, unverified.
- For cleaning with regular clients (weekly and biweekly cleanings, offices), it makes sense to have a level core plus a small flexible layer for one-off and seasonal jobs (spring cleaning, Christmas, moving) [product].
### Utilization and reserve
- When utilization approaches 100%, delays and queue length grow without limit; full utilization is therefore not achievable in practice [3].
- By the standard M/M/1 queue formula, the average number waiting is ρ/(1−ρ): roughly 2 at 70% utilization, 4 at 80%, 9 at 90%, 19 at 95%. Moving from 80 to 90% thus roughly doubles the waiting 🟡 from general knowledge, unverified.
- For a cleaning company this means: plan the schedule at about 80-85% of available hours, the rest is a reserve for delays, travel between jobs, complaints and absences [product].
### Absence and reserve in the schedule (shrinkage)
- In the Czech Republic in 2025, an average of **214k people per day** were on sick leave, with **16.6 days** of sick leave per insured person per year, and the average case lasted **31.2 days** [4]. 16.6 days out of 365 is roughly **4.5% of calendar time** (own calculation from [4]).
- Cases are increasing: **53.1 new sick notes per 100 insured people**, 31% more than in 2019, but they are shorter [4].
- Women had more sick notes in 2023 (1,401k) than men (1,134k) at a similar share of the insured (50.6%) [5]. The cleaning team is mostly female, so expect above average [product].
- Shrinkage (the share of paid or planned hours when a person is not working) = sickness + vacation + training + downtime 🟡 from general knowledge, unverified. For 39 people: sickness ~4.5% plus vacation (for employees at least 4 weeks, i.e. ~8%) gives a reserve of **12-15%**, so on average **5-6 people** are missing each day [product].
- For agreement to complete a job (DPP) workers and self-employed persons, sick leave may not be visible in the company's data, but the absence is the same. Measure actual absences, not just sick notes [product].
### Staff continuity at the client
- A systematic review of 22 studies: 18 of them (81.8%) found lower mortality with higher continuity of care by the same doctor; all the evidence is observational, not causal [6].
- Home care, New York, 3,864 clients: higher continuity of the same caregiver was associated with fewer falls, better functional fitness and fewer depressive symptoms; continuity was lowest among clients with the most care hours [7].
- Cleaning is not health care, but the mechanism (trust, knowledge of the household, keys, habits) is similar. Transfer to cleaning is a hypothesis [product].
### The service-profit chain
- Heskett et al. (HBR 1994, reprinted 2008): top service companies do not focus on profit and market share, but on customers and front-line people; the levers are investment in people, technology for the front line, hiring and training, and pay based on performance [8].
- The chain: internal service quality → employee satisfaction → their retention and productivity → value for the customer → satisfaction → loyalty → profit 🟡 from general knowledge, unverified (order of the links).
- It is a model, not a law. A meta-analysis confirmed that all the links are statistically significant, but their strength varies considerably by type of service, and a company should not always maximize employee satisfaction at any cost [9].
- The link employee satisfaction → customer satisfaction is fully mediated by service quality as perceived by the customer; the link is stronger for personal and relationship services [10].
### Capacity as a cap on growth
- Until there are free hours of trained people, a new client means overloading the existing ones. Capacity and hiring first, then marketing [product].
- Fix one bottleneck at a time: when hiring is the brake, further customer acquisition only raises utilization and errors [product].

## How the COO uses this
- Every week it calculates utilization by city (Prague, Brno): scheduled hours / available hours after subtracting absences. Above 85% it reports the risk to the owner, below 65% an excess [product].
- It recommends a level core (permanent cleaners for regular clients) and a small pool of substitutes for sickness and one-off jobs, instead of chasing every peak [2] [product].
- It holds "one cleaner = permanent clients" as the default rule and tracks how many clients per month got a different person than usual [7] [product].
- It assembles positions: KPIs and anomalies supplies utilization and absences, People and hiring supplies capacity over time (who is starting, who is leaving), Processes and tasks supplies travel between jobs and cleaning durations, Suppliers and partners supplies materials. When KPIs wants more orders and People and hiring reports departures, capacity takes priority [product].
- Before every campaign or large business order, it checks whether there are people for it, and presents the owner with numbers, not a feeling [product].

## Common mistakes
- Planning the schedule at 100% of hours: the first sickness breaks the whole week and cleanings start being cancelled [3] [4].
- Calculating the reserve from sick notes only. Vacation, travel between jobs and short-term absences of DPP workers are not in them [product].
- Sending the client a different cleaner each time for the sake of a more convenient schedule; trust and knowledge of the household are lost [7] [product].
- Taking the service-profit chain as proof ("satisfied people = profit"). It is a model with links of varying strength [9].
- Taking on customers faster than people are hired and trained [product].
- Tackling all bottlenecks at once and not knowing what helped [product].

## Sources
[1] W. Earl Sasser, Match Supply and Demand in Service Industries, Harvard Business Review, 1976, https://hbr.org/1976/11/match-supply-and-demand-in-service-industries, accessed 2026-12-17 (only the intro opened, abstract unavailable)
[2] C. Armistead, G. Clark, The „Coping“ Capacity Management Strategy in Services and the Influence on Quality Performance, International Journal of Service Industry Management 5(2), 1994, https://doi.org/10.1108/09564239410057654, accessed 2026-12-17
[3] NPTEL (Indian Institutes of Technology, IIT), Introduction to Queueing Systems, Lecture 2: Analysis of a Simple Queue, https://archive.nptel.ac.in/content/storage2/courses/117103017/module1/lec2/6.html, accessed 2026-12-17
[4] ČSÚ, Počet dnů na neschopenkách zůstává stabilní (data 2025), 2026, https://csu.gov.cz/produkty/pocet-dnu-na-neschopenkach-zustava-stabilni, accessed 2026-12-17
[5] ČSÚ, Na neschopence bylo loni denně v průměru 218 tisíc osob (data 2023), 2024, https://csu.gov.cz/csu/czso/na-neschopence-bylo-loni-denne-v-prumeru-218-tisic-osob, accessed 2026-12-17
[6] D. J. Pereira Gray et al., Continuity of care with doctors: a matter of life and death? A systematic review, BMJ Open 8(6), 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6042583, accessed 2026-12-17
[7] J. M. Reckrey et al., Home Care Worker Continuity in Home-Based Long-Term Care, Innovation in Aging 8(3), 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC10946305, accessed 2026-12-17
[8] J. L. Heskett, T. O. Jones, G. W. Loveman, W. E. Sasser, L. A. Schlesinger, Putting the Service-Profit Chain to Work, Harvard Business Review, 1994 (reprint 2008), https://hbr.org/2008/07/putting-the-service-profit-chain-to-work, accessed 2026-12-17
[9] B. Hogreve, A. Iseke, K. Derfuss, T. Eller, The Service–Profit Chain: A Meta-Analytic Test of a Comprehensive Theoretical Framework, Journal of Marketing, 2017, https://doi.org/10.1509/jm.15.0395 (abstract via api.crossref.org), accessed 2026-12-17
[10] S. P. Brown, S. K. Lam, A Meta-Analysis of Relationships Linking Employee Satisfaction to Customer Responses, Journal of Retailing 84(3), 2008, https://ideas.repec.org/a/eee/jouret/v84y2008i3p243-255.html, accessed 2026-12-17
