# Development Priorities and Roadmap
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[12]
Context: A company with 10-200 people that has its own application or system built and has one freelance developer or a small supplier for it, with no product team. It also applies to a company that sells software (B2B SaaS); where the advice differs, it is written out. Who decides and how delegation works is covered in `roles/chief-of-staff/knowledge/decision-rights.md`; what and why to automate in processes in `roles/coo-processes/knowledge/what-to-automate.md`; whether to replace a system and what in-house development maintenance costs in `roles/cpto-it/knowledge/system-replacement.md`; customer interviews in `roles/cro-customer/knowledge/interviews-and-jtbd.md`. Here only what is extra on the product side: the order of requests and how to show it.

## Rules and procedures
### How to choose between requests
- Every request is turned into the same questions: who it helps, how much, how sure we are, how much work it costs, and what each week of waiting costs us. Without that, the loudest person wins [1] [product].
- RICE: score = reach × impact × confidence ÷ effort. Reach = number of people or events per period (e.g. customers per quarter); impact on a scale of 3 / 2 / 1 / 0.5 / 0.25; confidence 100 / 80 / 50%, below 50% it is a "shot in the dark"; effort in person-months (product, design, development) [1].
- Cost of delay: how much the company loses for every week the thing is not done, in CZK per week. Order by CD3 / WSJF = cost of delay ÷ job duration; short items with a high cost of delay first [2][3].
- A rough estimate of the cost of delay differs between people by a ratio of up to 50 : 1, after careful analysis only 1.2 : 1 (data from clients of Reinertsen's firm, not a study) [2]. That is why you calculate rather than guess by feel [product].
- RICE fits products with many users. For internal tools (a few people in the office) reach comes out small and the score underrates things that save money; there, calculate the cost of delay in CZK [product].
- Kano: features split into must-be (without them the customer complains, with them they don't praise), linear (more = more satisfied), attractive (without them no one minds, with them they are pleased) and indifferent [4][5]. It is found out with a pair of questions: how do you feel when the feature is there, and when it is not [5].
- Improving a must-be feature that is already at a sufficient level does not pay off compared with improving a linear or attractive one [5]. When the answers for one feature split apart, it is probably two customer segments [5].
- Kano makes sense for a product you sell or that customers use; for an internal tool for 5 people, just ask them [product].
### The score is an aid, not a decision
- The author of RICE himself writes: dependencies can force earlier work on an item with a lower score, some features are a must for part of the customers, and work out of order is fine as long as it is visible what was sacrificed [1].
- CD3 is for ordering, not for deciding whether the item is worth doing at all; that is decided by benefit against cost [3] [product].
- People's estimates are weak: at Google and Bing only about 10-20% of experiments have a positive result, at Microsoft a third help, a third do nothing and a third do harm; even experts are often wrong about what will work [11]. At least half of ideas will not work and even good ones need several iterations [8].
- So for an item with 50% confidence, first a cheap test (a sketch, a manual version, one customer), and only then the whole build [1][8] [product].
### Roadmap as outcomes, not a list of features with dates
- A roadmap should capture intent, not the solution: the problem we are solving and how we will know about progress [9]. A list of features with deadlines leads to promises the team will not keep; a roadmap is not a project plan or a release plan [6].
- Every item must be tied to a customer need or a company goal; exact or "best possible" dates and a design finished in advance are, according to the authors, a sign of a bad roadmap [6].
- Give the team the outcome to achieve, not a feature; a fixed deadline only where we truly need it (contract, law), and then only after verifying that it is doable [7].
- The further into the future, the more uncertainty and the less detail [9]. Now / Next / Later format: now (in progress, broken down into tasks), next (rough, depends on the results of now), later (problems we do not want to lose sight of) [10]. Note that the author of the format sells a roadmap tool [10].
- The roadmap also shows what we are not doing; review at least once a quarter; one main version that everyone sees [9].
### Several stakeholders at once and one developer
- One person decides the order, the others advise (decision rights: see Chief of Staff); there is one list of requests, not one for each manager [product].
- One main goal per quarter; requests that do not contribute to it go to Later, unless it is about law, security or an outage [product].
- The work queue grows sharply when capacity approaches 100% utilization [2]. Do not plan a single developer's whole time: a reserve for bugs and operations 🟡 from general knowledge roughly 20-30%, and at most 1-2 things in progress at once [product].
- How to say no: "not now" instead of "never", write the request down with the reason for declining and what would bring it back (data, more customers) [12] [product]. Every feature has to earn its place; whoever says yes "adopts a child" they will care for over the years [12].
### A request from a big customer (mainly B2B)
- "Add everything client X wants": reach is one customer, so low in RICE; only revenue gives it a high score, and that belongs in the cost of delay in CZK, not in a feeling [1][product].
- Before building, check whether other customers in the same segment want it too; when customers' answers do not match, it is probably a different segment [5] [product].
- B2B SaaS: three paths: build for everyone, make it configurable, or a custom modification on the client's account. Invoice the custom modification including maintenance for the term of the contract and separate it contractually (contracts are handled by `cfo-legal`) [product].
- Every feature for one customer adds complexity for the others: help, tests, price list, promises, follow-up features ("feature loops") [12]. Maintenance of in-house development makes up most of the lifetime cost of software, numbers in `system-replacement.md` [product].
- A small service company: the "big customer" is more often a big buyer who wants a connection to their system. The same applies: who pays, for how long, and what if they leave [product].
### The cost of complexity and feature creep
- A feature that stays in the product keeps being paid for: testing at every change, help, support, limits on further development [12]. So for every item also estimate the yearly maintenance, not just the build [product].
- The often-cited claim "45% of features are never used" (Standish) has no traceable methodology 🟡; do not use it. Rely on your own data about feature usage [product].
- A feature nobody uses is a candidate for removal; decide once a year [product].
### Dependence on the system decision
- Do not build on top of a system the company may leave: until `cpto-it` has decided whether the system stays, requests to extend it go to Next with the note "waiting for the system decision" [product].
- Dependencies change the order more than the score: a thing that three others depend on goes first, even if it has a lower score [1].

## Worked example: three requests, one developer
- A made-up service company, 3 requests [product]. A) online booking (sales), B) SMS appointment reminder (operations), C) export for the accountant (finance).
- RICE (per quarter): A = 400 customers × 1 × 50% ÷ 1.5 = 133. B = 1,200 visits × 0.5 × 80% ÷ 0.5 = 960. C = 1 accountant × 3 × 100% ÷ 0.25 = 12 [1].
- Cost of delay: A 6,000 CZK/week (estimate of margin from new bookings), 6 weeks of work, CD3 = 1,000. B 8 missed appointments per week × 1,500 CZK × half of which the reminder saves = 6,000 CZK/week, 2 weeks, CD3 = 3,000. C 6 hours of the accountant per month × 500 CZK ≈ 700 CZK/week, 1 week, CD3 = 700 [2][3].
- Order B, A, C: B done in week 2 (12,000 CZK), A in week 8 (48,000), C in week 9 (6,300) = 66,300 CZK lost to delay. Order by arrival A, B, C: 36,000 + 48,000 + 6,300 = 90,300 CZK. Shortest first C, B, A: 700 + 18,000 + 54,000 = 72,700 CZK.
- Both RICE and CD3 put B first. They differ on C: RICE buries it because of reach 1, CD3 shows it is 700 CZK a week; both are right, it is a small thing.
- What the score does not know: A has only 50% confidence and depends on whether the company stays with the current booking system. Decision: B right away, A only after the `cpto-it` decision and after a cheap test (a form and manual confirmation, 2 weeks), C on Friday afternoon when there is time left [1][8] [product].

## Common mistakes
- Taking the score as the decision and not looking at dependencies and must-haves [1].
- Estimating the cost of delay by feel instead of calculating it in CZK per week [2].
- Using RICE on an internal tool and underrating things that save money but have small reach [product].
- Writing the roadmap as a list of features with exact dates and then explaining why they were missed [6][9].
- Planning 100% of a single developer's time and being surprised the queue grows [2].
- Building everything a big client wants, without checking with other customers and without a price for maintenance [5][12].
- Counting only the cost of building a feature, not the years of maintenance and the complexity for others [12].
- Citing "45% of features are not used" as fact 🟡.
- Building on top of a system whose replacement has not been decided yet [product].
- Believing that an idea from management or an expert will work; most ideas fail in tests [8][11].

## Sources
[1] S. McBride, RICE: Simple prioritization for product managers, Intercom blog, stránka datovaná 2018-01-05 (metoda z roku 2016 🟡 podle zadání, na stránce neověřeno): vzorec, škály dopadu a jistoty, pracnost, varování o závislostech, https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/, accessed 2026-12-17
[2] D. G. Reinertsen, Understanding the Magic of Lean Product Development, přednáška QCon San Francisco 2011-11-16 (autor knihy The Principles of Product Development Flow, Celeritas 2009, kterou se nepodařilo otevřít): fronta proti využití kapacity, řadicí pravidla včetně WSJF, rozptyl odhadů nákladu zpoždění 50 : 1 proti 1,2 : 1, https://qconsf.com/sf2011/dl/qcon-sanfran-2011/slides/DonReinertsen_UnderstandingTheMagicOfLeanProductDevelopment.pdf, accessed 2026-12-17
[3] Scaled Agile, Inc., Weighted Shortest Job First (SAFe), dokumentace: WSJF = náklad zpoždění ÷ délka práce, citace Reinertsena o kvantifikaci nákladu zpoždění, https://framework.scaledagile.com/wsjf/, accessed 2026-12-17
[4] N. Kano, N. Seraku, F. Takahashi, S. Tsuji, Attractive Quality and Must-Be Quality, Journal of the Japanese Society for Quality Control 14(2), 1984, s. 147–156, DOI 10.20684/quality.14.2_147 (čteno jen abstrakt, plný text je placený), https://www.jstage.jst.go.jp/article/quality/14/2/14_KJ00002952366/_article/-char/en, accessed 2026-12-17
[5] C. Berger, R. Blauth, D. Boger a kol., Kano's Methods for Understanding Customer-defined Quality, Center for Quality of Management Journal 2(4), podzim 1993: kategorie, dvojice otázek, segmenty, „vital few“, https://www.walden-family.com/public/cqm-journal/2-4-Whole-Issue.pdf, accessed 2026-12-17
[6] C. T. Lombardo, B. McCarthy, E. Ryan, M. Connors, Roadmap Relaunch Kit: Essential Tools from the Book Product Roadmaps Relaunched (O'Reilly 2017), 2018: manifest a kontrolní seznam (výsledky místo funkcí a dat, nespojovat s projektovým plánem, přesná data jako minus); kniha sama otevřená nebyla, https://static1.squarespace.com/static/59fde962914e6b058fd9a7f9/t/5afd7d05aa4a998566a90acb/1526562055769/Roadmap-Relaunch-Kit-rev5.pdf, accessed 2026-12-17
[7] M. Cagan, The Alternative to Roadmaps, SVPG, 2015-09-07: cíle a výsledky místo funkcí, závazky s vysokou integritou jen pro skutečné termíny, https://www.svpg.com/the-alternative-to-roadmaps/, accessed 2026-12-17
[8] M. Cagan, The Inconvenient Truth About Product, SVPG, 2013-03-17: aspoň polovina nápadů nefunguje, i dobré potřebují několik iterací, https://www.svpg.com/the-inconvenient-truth-about-product/, accessed 2026-12-17
[9] GOV.UK Government Digital Service, Service Manual: Developing a roadmap, 2017-11-16: záměr místo řešení, nejistota roste s časem, co neděláme, revize aspoň čtvrtletně, https://www.gov.uk/service-manual/agile-delivery/developing-a-roadmap, accessed 2026-12-17
[10] J. Bastow, Why I Invented the Now-Next-Later Roadmap, ProdPad blog, 2022-10-18 (autorka prodává nástroj na roadmapy): obsah sloupců, bez dat, https://www.prodpad.com/blog/invented-now-next-later-roadmap/, accessed 2026-12-17
[11] R. Kohavi, S. Thomke, The Surprising Power of Online Experiments, Harvard Business Review, září–říjen 2017 (reprint R1705E): podíl úspěšných experimentů v Googlu, Bingu a Microsoftu, https://hbr.org/2017/09/the-surprising-power-of-online-experiments, accessed 2026-12-17
[12] 37signals, Getting Real, kap. 23 Start With No a kap. 24 Hidden Costs (stránka uvádí jen 37signals; autoři J. Fried, D. Heinemeier Hansson, M. Linderman a rok 2006 🟡 z obecné znalosti), https://basecamp.com/gettingreal/05.3-start-with-no a https://basecamp.com/gettingreal/05.4-hidden-costs, accessed 2026-12-17
