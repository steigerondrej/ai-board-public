# Needs discovery and testing assumptions before building
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[17]
Context: A company with 10-200 people considering building or expanding its own app, system or digital service (for customers and for its own people), typically with one freelance developer or a small supplier and no product team. It also applies to a company that sells software; where the advice differs, it is stated. Conducting interviews and JTBD in marketing is covered in `roles/cro-customer/knowledge/interviews-and-jtbd.md`, A/B tests of the website in `roles/cro-web/knowledge/ab-tests.md`, choosing and replacing a system in `roles/cpto-it/knowledge/system-replacement.md`, what and why to automate in `roles/coo-processes/knowledge/what-to-automate.md`. Here only the product part: how to find out whether the problem exists and whether the solution will solve it, before paying for the build.

## Rules and procedures
### Problem first, then solution
- A brief that arrives as a ready-made solution ("we need an app for X") is first reframed into a problem to work on [16]. A good need describes the user's problem, not a possible solution (they need a reminder, not an email) [16].
- Opinions and suggestions that did not come from users are assumptions that must be verified by research [16].
- A request from a stakeholder (owner, sales, head of operations) is not a customer need. Neither reject it nor nod it through: go through what the idea assumes with them and ask "is it worth investigating further?"; if it holds up, compare it with what is already being done, so they know what their priority will push aside [5].
- Questions behind a request [product]: who does it help and in what situation, how does that person do it today, what happens if we don't do it, how will we know it works.
- The discovery phase builds nothing; it is meant to find out who the users are, what they want to achieve, what the constraints are and whether to continue. Stopping after it is not a failure if the research shows that is the best outcome [16]. Typically 4-8 weeks for a public service [16]; for a small company 1-3 weeks is enough [product].
### First check what the company already has
- A service should not duplicate another existing service and alternatives to building are always considered (content on the website, a campaign, a change of procedure) [16].
- Order [product]: 1) change the procedure without software; 2) a feature in a tool the company already pays for; 3) a ready-made product; 4) custom development. The inventory of tools and duplicates is in `roles/cpto-it/knowledge/tools-and-costs.md`.
- Rule [product]: nothing worth hundreds of thousands of CZK (or more than a month of developer work) without two pieces of evidence: that the problem exists for specific people (past behavior, not opinion) and that the proposed solution solves it for them (test or pilot). Without them the build is not approved.
### The job the user needs to get done (JTBD for product)
- A job is the progress a person is trying to make in a specific situation; they "hire" a product when the job arises. It has functional, social and emotional sides [6][7].
- The situation decides, not the product's features or demographics; the same product is hired for different jobs at different moments [7].
- For product, this means [product]: the real competitor of a new feature is today's workaround (spreadsheet, WhatsApp, paper, a colleague on the phone). When the workaround is good enough and hurts no one, the feature will not be used.
### Four product risks
- Before building, four risks are assessed: value (will customers buy it or users use it), usability (can they operate it), feasibility (can we build it with our time, people and technology), viability (does it work for the other parts of the business too) [8].
- Tackle the big risks early, mainly value and viability [8]. The product manager is responsible for value and viability, the designer for usability, the lead developer for feasibility [8].
- A small company without a product team [product]: value and viability are held by the process owner in the company, feasibility by the developer or supplier; the supplier alone will not verify value, they are paid for the build.
- Torres adds a fifth type of assumption, ethical (why we think the solution will not harm anyone); the exact classification of an assumption does not matter [4].
### Continuous discovery
- Definition: at least weekly contact with customers, led by the team that builds the product, in the form of small research activities aimed at a desired outcome [1].
- Opportunity solution tree: root = desired outcome (customer behavior the team will influence), below it opportunities (needs, pains, wishes), below them solutions and below them assumption tests [2]. Customer interviews run continuously, week after week [2].
- Not one solution, but roughly three for the same opportunity, and test their assumptions side by side; the question is "which looks best?", not "is this good enough?" [3].
- B2B SaaS: a weekly rhythm is realistic and necessary, there are enough customers [1]. A small service company with an internal app: 1-2 interviews or observations a week during discovery and then monthly is enough [product].
### Interviews about past behavior
- Talk about the person's life, not your idea; ask about specific past situations, not general habits and opinions about the future; listen more than you talk [15]. Praise is a weak signal; a strong one is commitment (time, referral, money) [15].
- The question "would you use...?" or "would you pay...?" verifies nothing [15]. Interview procedure, number of respondents and processing: `roles/cro-customer/knowledge/interviews-and-jtbd.md`.
- What people say and what they do are two different things; interviews and questionnaires are weak evidence [11].
### Testing assumptions cheaply
- Test assumptions, not whole ideas; first those that are essential to success and have the least evidence (Bland's assumption map) [3][10]. Start with the smallest quick test, for example operational data or complaints [3].
- Set the success criterion before the test [3]. Most tests turn out worse than expected; a failed assumption shows what to change [3].
- Evidence is stronger the closer it is to real purchase or use: behavior (purchase, use, return) > declared intent > opinion [10][11].
- An MVP is the version that brings the most validated learning about customers with the least effort; it is not a minimal product [12].
- Cheap tests [10][11][12] and when to use them [product]:
  - Fake door: a button or offer for a feature that does not exist yet, measuring how many people click; close to a simulated sale [11]. Suitable for B2B SaaS and customer apps; after the click, honestly say the feature is being prepared [product].
  - Concierge: a person does the service by hand, the customer gets the result; the manual process verifies whether automation makes sense [10]. For internal tools the cheapest test: for a week the administrator does it in a spreadsheet [product].
  - Prototype: rough, used only to verify assumptions; the vast majority of ideas do not prove out in testing [9]. Test prototypes with real people, in the field if possible [17].
  - Pilot with a few customers or at one branch: the strongest evidence before a full build (real use) [10]; with a success criterion set in advance and a stop-loss [3][product].
### Research with internal users
- Employees are users: an internal service has the same standard as a public one and is tested with people who actually do the task [14]. Needs also include the people who run or support the service (dispatch, customer line) [16].
- The existing procedure is not a user need [14]. Good internal services reduce training costs and time spent fixing errors [14].
- Observe people at work, with their data and devices; it shows obstacles and how they work around them [17]. A questionnaire is not enough: a minority answers, along with the loudest complaints; observation reveals sticky notes, cheat sheets and verbal handover of information [13].
- Internal users have no choice, so value is measured by use and workarounds (do they keep doing it on the side?), not by satisfaction [product]. Include people in the field and on shifts too, not just the office [product].

## Common mistakes
- Taking a request from the owner or sales as a brief for the developer, without asking what problem it solves and for whom [5][16].
- Asking "would you use this?" and taking agreement as proof of demand [11][15].
- Building a custom app for something that a tool the company already pays for can do [16].
- Testing only feasibility ("the developer says it can be done") and skipping value and viability [8].
- Bringing a single solution to the test and judging whether it is "good enough", instead of comparing at least three [3].
- Setting the success criterion only after the test, based on how it turned out [3].
- Confusing an MVP with a cheap first version of the whole product instead of the smallest test that teaches something [12].
- For an internal app, asking managers instead of the people who do the task, or relying on a questionnaire without observation [13][14].
- Doing one-off research at the start and then only building for a year, with no continuous contact with users [1][17].

## Sources
[1] Teresa Torres, Continuous Discovery Habits, Product Talk LLC, 2021; definice ověřena přes rozhovor M. Suzuno, Creating value with continuous discovery: a discussion with Teresa Torres (Part 1), Productboard, 2021-06-30, https://www.productboard.com/blog/creating-value-with-continuous-discovery-a-discussion-with-teresa-torres-part-1/ (definice z knihy, assumption testy vs. rozhovory), accessed 2026-12-17
[2] Teresa Torres, Opportunity Solution Trees: Visualize Your Discovery to Stay Aligned and Drive Outcomes, Product Talk, 2023-12-06, https://www.producttalk.org/opportunity-solution-trees/ (čtyři úrovně stromu, rozhovory týden co týden), accessed 2026-12-17
[3] Teresa Torres, Assumption Testing: Everything You Need to Know to Get Started, Product Talk, 2023-10-18, https://www.producttalk.org/assumption-testing/ (testovat předpoklady, tři řešení, kritérium předem), accessed 2026-12-17
[4] Teresa Torres, Evaluating Solutions: The 5 Types of Assumptions that Underlie Our Ideas, Product Talk, 2023-10-11, https://www.producttalk.org/five-types-of-assumptions/ (pět typů předpokladů), accessed 2026-12-17
[5] Teresa Torres, Ask Teresa (and the Community): What Do You Do With Stakeholder Feature Requests?, Product Talk, 2023-12-20, https://www.producttalk.org/stakeholder-feature-requests/ (jak naložit s požadavkem stakeholdera; použita jen její vlastní odpověď), accessed 2026-12-17
[6] Clayton M. Christensen, Taddy Hall, Karen Dillon, David S. Duncan, Know Your Customers' "Jobs to Be Done", Harvard Business Review, září 2016, https://hbr.org/2016/09/know-your-customers-jobs-to-be-done (za paywallem, ověřen jen úvod), accessed 2026-12-17
[7] Christensen Institute, Jobs to Be Done (theory), nedatováno, https://www.christenseninstitute.org/theory/jobs-to-be-done/ (definice jobu, situace místo vlastností), accessed 2026-12-17
[8] Marty Cagan, The Four Big Risks, Silicon Valley Product Group, 2017-12-04, https://www.svpg.com/four-big-risks/ (čtyři rizika a kdo za ně odpovídá; totéž rozvádí kniha Inspired, 2. vyd., Wiley 2017, ta neotevřena), accessed 2026-12-17
[9] Marty Cagan, Product is Hard, přednáška na ProductTank London, záznam Mind the Product (autor zápisu neuveden), https://www.mindtheproduct.com/product-is-hard-by-marty-cagan/ (prototypy jen k učení, většina nápadů nevyjde), accessed 2026-12-17
[10] David J. Bland, Alexander Osterwalder, Testing Business Ideas, Wiley, 2019; čerpáno ze shrnutí Strategyzer, Testing Business Ideas: Book Summary and Key Takeaways, 2025-05-28, https://www.strategyzer.com/library/testing-business-ideas-book-summary (žádoucnost, proveditelnost, životaschopnost, mapa předpokladů, concierge, síla důkazů), accessed 2026-12-17
[11] Alexander Osterwalder, How strong is your innovation evidence?, Strategyzer, 2017-03-21, https://www.strategyzer.com/library/how-strong-is-your-innovation-evidence (říkají vs. dělají, simulovaný prodej), accessed 2026-12-17
[12] Eric Ries, Minimum Viable Product: a guide, Startup Lessons Learned, 2009-08-03, http://www.startuplessonslearned.com/2009/08/minimum-viable-product-guide.html (definice MVP; pojem rozvádí kniha The Lean Startup, Crown 2011, ta neotevřena), accessed 2026-12-17
[13] Therese Fessenden, Field Studies Should Inform Intranet Redesign, Nielsen Norman Group, 2018-07-08, https://www.nngroup.com/articles/field-studies-intranet-redesign/ (pozorování zaměstnanců vs. dotazník, obcházky), accessed 2026-12-17
[14] GOV.UK Service Manual (Government Digital Service), Designing services for government users, 2018-01-11, https://www.gov.uk/service-manual/design/services-for-government-users (interní služby stejný standard, zaměstnanci jsou uživatelé), accessed 2026-12-17
[15] Rob Fitzpatrick, The Mom Test, vlastním nákladem, 2013; kniha neotevřena, tři pravidla a signál závazku podle recenze Unusual Ventures, Rob Fitzpatrick's The Mom Test, 2024-10-31, https://www.unusual.vc/rob-fitzpatricks-mom-test/, accessed 2026-12-17
[16] GOV.UK Service Manual (Government Digital Service), How the discovery phase works, https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works, a Learning about users and their needs, https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs (problém místo řešení, nestavět v discovery, alternativy, lidé provozující službu), accessed 2026-12-17
[17] GOV.UK Service Manual, Contextual research and observation, https://www.gov.uk/service-manual/user-research/contextual-research-and-observation, a U.S. Digital Service, Digital Services Playbook, play 1 a 4, https://playbook.usds.gov/ (pozorování v prostředí uživatele, prototypy se skutečnými lidmi, pravidelné testování), accessed 2026-12-17
