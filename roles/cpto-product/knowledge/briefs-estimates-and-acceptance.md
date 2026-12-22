# Estimates, Briefs and Acceptance of Development
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[15]
Context: A company that has its own app, system or digital service built by a freelance developer or a small supplier and has no product team. It also applies to a company that sells software (B2B SaaS); differences are marked. What to build and what to buy instead, TCO and maintenance are covered in `roles/cpto-it/knowledge/system-replacement.md`, the supplier's business side in `roles/coo-suppliers/knowledge/contracts-sla-and-dependency.md`, technical access and passwords in `roles/cpto-it/knowledge/access-and-security.md`, the contract and copyright in `cfo-legal`. Here is what is extra on the product side: how to read an estimate, how to write a brief and how to take over the work.

## Rules and procedures
### Estimates: why they come out too optimistic
- Planning fallacy: people underestimate the time and cost of their own tasks, because they work from a specific plan and overlook how similar tasks turned out before [2][3]. Students estimated finishing their thesis at 33.9 days on average, it took them 55.5 days, and only 29.7% finished within their estimate [1].
- Even the "worst possible" estimate was optimistic: only 48.7% of students met the deadline set by it [1]. Asking the developer for a pessimistic variant therefore doesn't solve the problem [1].
- The fix: the outside view, that is, an estimate based on a reference class. Three steps: find a class of similar completed projects, find out how they turned out (the distribution of actual costs and deadlines), and place your own project in that distribution [3]. The benefit is greatest for projects the company is doing for the first time [3].
- For a small company the reference class is: the same developer's past jobs (estimate against actual), the company's own past projects, and if there is nothing, general numbers from IT projects. The actual/estimate ratio from the past is multiplied into the new estimate [3] [product].
- IT projects have fat tails: the average budget overrun is 27%, but one project in six overran costs by 200% on average and the schedule by almost 70% [4]. Hence the stress test: would the company survive if its biggest project overran by 400% and delivered only 25-50% of the planned benefit [4]?
- Against big collapses: split a large project into smaller parts limited by scope, complexity and length, have a plan for known risks, and estimate using a reference class [4].
### Cone of uncertainty: an estimate is a range
- At the start (first idea) the estimate can be 4× higher or 4× lower than reality, a total spread of 16×; the cone narrows only through decisions that remove uncertainty: what the product does and doesn't do, requirements, screen design [5].
- A commitment (fixed deadline and price) makes sense only after the cone has narrowed, roughly after 30% of the project length; before that the estimate error is 2× to 4× [5]. Short iterations (under a month) narrow the estimate of an individual batch from 4× to about 1.6× [5].
- So an estimate is requested and recorded as a range with a date and phase ("today 120-300 hours, we'll refine after the screen design"), not as a single number [5] [product].
- The developer's deadline is not promised onward (to customers, owners, sales). At most the upper bound of the range, after correction from the reference class, goes out; for B2B SaaS, promise a customer a feature by a date only after the cone has narrowed [5] [product].
### Brief: the problem and the goal, not a ready-made solution
- The brief describes the user, the need and the reason ("As a… I need… so that…"); another form can be used, but who, what and why must be in it [9]. Writing down a story is only a reminder of a conversation; the real requirement comes from the conversation, examples, rules and tests [8].
- A good story meets INVEST: independent, negotiable (not a fixed contract for features), valuable, estimable, small and testable [6][7]. Small = at most a few person-weeks of work; smaller stories are estimated more accurately [6]. If the requester can't say how to test the story, they probably don't understand it themselves or it has no value [6].
- Split a large story (epic, more than a few weeks) into smaller ones that can be finished in one iteration [9]; split by what the user can newly do, not by technical layers (databases separately, screens separately) [8].
- Acceptance criteria: a list of results by which you can tell the need is met, often "done when…" [9]; a clear and unambiguous "contract" between the requester and the developer [7]. The Given-When-Then template (starting state, action, observable result) [7].
- Definition of Done: a shared written list of what every delivery must meet (tested, deployed, documented), in addition to the criteria of the individual story [7]. A purely verbal agreement loses most of its value [7].
- MVP: have a working minimum product within 3 months of the start that solves the user's main need, and put it in front of users early so feedback changes the design [11]. For a public administration service, validation is preceded by prototypes (alpha) whose code is counted as disposable [10].
### Small batches instead of one big handover
- Deliver often (several times a month), not milestones months apart; a prioritized list of features and bugs (backlog) and code version control [11].
- Small batches shorten feedback; a batch that can't be finished and checked within a week is too big [14]. Speed and stability don't work against each other, they grow together for most teams [13].
- Delivery can be measured with four numbers from the DORA research (Accelerate): how often you deploy, how long it takes a change to reach live operation, how many deployments fail and how fast service is restored [13]. For a small company it is enough to track the first two and the number of fixes after deployment [product].
- First a limited launch for a few real users (private beta), collect feedback, adjust, and only then open to everyone [10].
### Acceptance
- Every delivery is accepted against the acceptance criteria of its stories and the definition of done; what doesn't meet them doesn't count as done [7].
- Trial with real users: frequent usability tests [11]; in the company at least 2-3 people who will use the feature try it on their real cases, not the developer on test data [product].
- The code and data belong to the company: store the code in the company's repository and give the company access in a shared repository [12]; third-party software and data under the requester's control [11]. For the minimum (code, hosting, domain and database on the company's accounts, documentation) see `system-replacement.md`.
- At the end of each iteration the work must be done, tested, accessible, deployed, documented and secure [12].
- Payments by milestone = after accepting a working delivery, not after handing in a document or a "finished analysis" [11][12] [product].
- A warranty period in which the supplier fixes reported bugs at no extra charge, and a plan for handover at the end of the cooperation (transition-out) [11]. At handover: a repository with history, access transferred to the company (passwords only via a password manager), a deployment procedure that a second person has tried out [product].
### Contract type from the product point of view
- A fixed price requires a fixed scope at the start, that is, in the wide part of the cone; the supplier adds a reserve or bills every change separately [5] [product]. It suits a small, precisely described piece (the cone is already narrow) [product].
- Time and materials (hourly rate) with a cap on the total amount gives flexibility and easy termination when direction changes or quality isn't enough; the company keeps what has already been delivered [12]. But it requires more work from the requester during the project [12] and ongoing quality control [12].
- A short period of cooperation with an option to continue, not a multi-year commitment [12]. A mix of pricing models is fine [11].
- B2B SaaS: development is the core of the product, so in the long term an own team or a permanent partner and contracts with delivery by iterations; a small service company rather buys bounded pieces, where a fixed price for a small step makes sense [product].
### Dependence on one developer (bus factor)
- Bus (truck) factor: how many people would have to leave for the project to be in serious trouble. For 65% of 133 popular open source projects it was 2 or fewer [15]. For one freelance developer it is 1 [product].
- It is reduced by small batches into the company's repository, deployment documentation and a second person who repeats the deployment [12][14] [product]. Contractual protection is handled by `cfo-legal`.

## Example of an acceptance criterion: customer cancels a booking
- Story: As a customer I want to cancel a booking online so I don't have to call the front desk [9].
- Criterion 1: Given that the booking is more than 24 hours away, when the customer clicks "Cancel" and confirms, then the slot is released in the calendar within 1 minute and the customer receives a confirmation email [7].
- Criterion 2: Given that the booking is less than 24 hours away, when the customer clicks "Cancel", then they see a text with the front desk phone number and the booking stays unchanged [7].
- Criterion 3: The cancellation is written to the booking history with the time and who did it [product].
- Acceptance: two receptionists try it on 5 real bookings in the test environment; done when all three criteria and the definition of done pass [7][11].

## How Product uses this
- It converts every estimate into a range, corrects it with the actual/estimate ratio from past jobs and states which phase of the cone it is in [3][5].
- It writes briefs as stories with acceptance criteria, checks INVEST and splits large pieces to under one week of work [6][9][14].
- It leads acceptance by the criteria and by trials with users; it recommends releasing payment only after acceptance [11][12].
- It does not sign or negotiate contracts; it hands product requirements over to `cfo-legal` and `coo-suppliers`.

## Common mistakes
- Taking one number from the developer as a deadline and promising it onward to customers or owners [5].
- Thinking a pessimistic estimate solves the planning fallacy [1].
- Estimating only from the details of your own plan and not looking at how past jobs turned out [3].
- Watching the average overrun and missing that one in six IT projects overruns by 200% [4].
- Giving a ready-made solution ("make a button") instead of the problem and goal, with no acceptance criteria [8][9].
- Wanting one big handover at the end instead of deliveries several times a month [11][14].
- Paying for documents and promised milestones, not for an accepted working delivery [11][12].
- Signing a fixed price for an unclear scope and then paying for every change separately [5][12].
- Accepting only on the developer's demo without a trial with real users [11].
- Leaving the code in the developer's repository, with no warranty and no handover plan [11][12].

## Sources
[1] R. Buehler, D. Griffin, M. Ross, Exploring the „Planning Fallacy“: Why People Underestimate Their Task Completion Times, Journal of Personality and Social Psychology 67(3), 1994, s. 366–381 (studie 1: 33,9 vs. 55,5 dne, 29,7 %, 48,7 %), https://bear.warrington.ufl.edu/brenner/mar7588/Papers/buehler-et-al-1994.pdf, accessed 2026-12-17
[2] D. Kahneman, A. Tversky, Intuitive Prediction: Biases and Corrective Procedures, TIMS Studies in Management Science 12, 1979, s. 313–327 (původní text nešel otevřít; čerpáno z citací a parafrází v [1] a [3]: pojem planning fallacy, singulární vs. distribuční informace), accessed 2026-12-17
[3] B. Flyvbjerg, From Nobel Prize to Project Management: Getting Risks Right, Project Management Journal 37(3), 2006, s. 5–15 (vnější a vnitřní pohled, tři kroky referenční třídy), https://arxiv.org/abs/1302.3642, accessed 2026-12-17
[4] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (1 471 projektů, 27 %, 200 %, 70 %, zátěžový test, dělení projektů), https://arxiv.org/abs/1304.0265, accessed 2026-12-17
[5] S. McConnell, Software Development's Cone of Uncertainty, Construx Software, 2010 (white paper upravený z knihy Software Estimation: Demystifying the Black Art, Microsoft Press 2006: 4×/0,25×, 16×, závazky po zúžení, 1,6× v iteraci), https://www.construx.com/wp-content/uploads/2019/02/CxWhitePaper_ConeOfUncertainty.pdf, accessed 2026-12-17
[6] B. Wake, INVEST in Good Stories, and SMART Tasks, XP123, 2003-08-17 (Small, Testable), https://xp123.com/invest-in-good-stories-and-smart-tasks/, accessed 2026-12-17
[7] Agile Alliance, Agile Glossary: INVEST, Acceptance Testing, Given-When-Then, Definition of Done, https://www.agilealliance.org/glossary/ (hesla /invest/, /acceptance/, /given-when-then/, /definition-of-done/), accessed 2026-12-17
[8] M. Cohn, User Stories Applied: For Agile Software Development, Addison-Wesley 2004 (obsah knihy podle stránky autora https://www.mountaingoatsoftware.com/books/user-stories-applied); příběh jako připomínka rozhovoru, akceptační kritéria, dělení příběhů podle průvodce Mountain Goat Software https://www.mountaingoatsoftware.com/agile/user-stories, accessed 2026-12-17
[9] GOV.UK (Government Digital Service), Service Manual: Writing user stories, https://www.gov.uk/service-manual/agile-delivery/writing-user-stories, accessed 2026-12-17
[10] GOV.UK (Government Digital Service), Service Manual: How the alpha phase works; How the beta phase works, https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works a https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works, accessed 2026-12-17
[11] U.S. Digital Service, Digital Services Playbook (play 4 agile a MVP do 3 měsíců, play 5 rozpočty a smlouvy: časté dodávky, záruka, plán předání, kontrola nad daty), https://playbook.usds.gov/, accessed 2026-12-17
[12] 18F (GSA), De-risking Guide: Buying custom software development services (čas a materiál se stropem, 1–3 roky, kód v repozitáři zadavatele, kritéria hotové iterace), https://guides.18f.org/derisking-government-tech/buying-development-services/ (archiv k 2025-01-20), accessed 2026-12-17
[13] N. Forsgren, J. Humble, G. Kim, Accelerate: The Science of Lean Software and DevOps, IT Revolution 2018 (údaje o knize https://itrevolution.com/product/accelerate/); metriky podle DORA, DORA's software delivery performance metrics, https://dora.dev/guides/dora-metrics-four-keys, accessed 2026-12-17
[14] DORA (Google Cloud), Capabilities: Working in small batches, https://dora.dev/capabilities/working-in-small-batches/, accessed 2026-12-17
[15] G. Avelino, L. Passos, A. Hora, M. T. Valente, A Novel Approach for Estimating Truck Factors, ICPC 2016 (133 projektů na GitHubu, 65 % s truck factor ≤ 2), https://arxiv.org/abs/1604.06766, accessed 2026-12-17
