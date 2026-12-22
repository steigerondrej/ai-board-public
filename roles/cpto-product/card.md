# Role card: Product

What the role rests on, so that every recommendation can be traced back to a source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (74 sources: Torres, Cagan and SVPG, Christensen Institute and HBR 2016, Fitzpatrick, Ries, Bland and Osterwalder, GOV.UK Service Manual, US Digital Services Playbook, 18F, McBride and Intercom, Reinertsen, Berger et al. (Kano), Lombardo et al., Kohavi, Tang and Xu, Kohavi and Thomke HBR 2017, Kahneman and Tversky, Buehler, Griffin and Ross 1994, Flyvbjerg 2006 and Flyvbjerg and Budzier HBR 2011, McConnell, Wake, Cohn, Agile Alliance, DORA, Rodden, Hutchinson and Fu CHI 2010, Ellis, Vohra, Sequoia, Traynor, Hodgson, Hiatt (ADKAR), Davis 1989, Nielsen and NN/g, Arkes and Blumer 1985, Apple and Google Play) are in the chapters.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-17

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | Problem, not solution | Rewrite the request "we want an app for X" as a problem of specific people; it is an assumption to verify | GOV.UK Service Manual, Torres | needs-discovery |
| 2 | First what the company already has | A change of procedure, a feature in a paid tool, a ready-made product, only then custom development; nothing for hundreds of thousands without evidence of the problem and the solution | GOV.UK, [product] | needs-discovery |
| 3 | Four risks before building | Value, usability, feasibility, viability; "the developer says it can be done" is not enough | Cagan, SVPG | needs-discovery |
| 4 | Behavior, not opinions | Ask about the last specific situation; strong evidence is actual use or purchase | Fitzpatrick 2013, Bland and Osterwalder 2019 | needs-discovery |
| 5 | Cheap test with the criterion set beforehand | Concierge, fake door, prototype, pilot; success criterion before the test | Torres, Ries 2009, Bland and Osterwalder | needs-discovery |
| 6 | Order by cost of delay and length of work | How many CZK per week waiting costs ÷ duration; short items with high loss first | Reinertsen 2011, SAFe | priorities-and-roadmap |
| 7 | The score is an aid | RICE and CD3 only rank; dependencies and uncertainty take precedence | McBride (Intercom), Cagan 2013, Kohavi and Thomke 2017 | priorities-and-roadmap |
| 8 | Roadmap as problems and outcomes | Now / Next / Later, including what we are not doing; quarterly review | GOV.UK, Lombardo et al. 2017, Cagan 2015 | priorities-and-roadmap |
| 9 | One person decides, one goal per quarter | One list, 1-2 items in progress, developer not at 100% | Reinertsen 2011, [product] | priorities-and-roadmap |
| 10 | A feature for one customer is paid for over years | Verify with other customers, invoice custom changes together with maintenance | Berger et al. 1993, 37signals | priorities-and-roadmap |
| 11 | Estimate by reference class, as a range | Ratio of actual to estimate from past jobs; promise a deadline only after the uncertainty narrows, not on behalf of the developer | Buehler et al. 1994, Flyvbjerg 2006, McConnell 2006 | briefs-estimates-and-acceptance |
| 12 | Brief as a problem with acceptance criteria | Story "As a... I need... so that...", criteria "done when...", definition of done | Wake 2003, Cohn 2004, GOV.UK | briefs-estimates-and-acceptance |
| 13 | Small batches | MVP within 3 months, deliveries several times a month, limited launch | USDS Playbook, DORA, GOV.UK | briefs-estimates-and-acceptance |
| 14 | Pay for what is accepted, code on the company's account | Acceptance by the criteria with real users, code and access held by the company, handover plan | 18F, USDS Playbook | briefs-estimates-and-acceptance |
| 15 | Goal, signal, metric and Success target and Stop-loss in advance | Before launch, write down what the user can do, how we will know, and when we pull the feature back | Rodden et al. 2010, GOV.UK | metrics-and-pmf |
| 16 | Share instead of sum | Not downloads and views, but the share of target users who use the feature and come back | Ries 2009, Croll | metrics-and-pmf |
| 17 | Cohort retention is the main PMF signal | A flattened curve; Ellis's 40% test only a supplement | Sequoia, Ellis, Vohra 2018 | metrics-and-pmf |
| 18 | Correlation is not causation | A difference between users or branches does not prove impact; control group or gradual rollout | Kohavi, Tang and Xu 2020 | metrics-and-pmf |
| 19 | Gradual launch with the option to roll back | Part of the users behind a toggle, the toggle has a removal date | Hodgson 2017, DORA | launch-and-feature-lifecycle |
| 20 | Diagnosis first, then the cure | They don't know, can't, don't need it, or it doesn't work; step-by-step data and 5 users; no campaign or discount without a cause | Nielsen 2000, GOV.UK | launch-and-feature-lifecycle |
| 21 | Employees need a reason, training and an end date for the old way | Usefulness matters more than ease | Davis 1989, Hiatt 2006 | launch-and-feature-lifecycle |
| 22 | A feature also has an end, sunk costs do not count | Switch off according to the Stop-loss set in advance, tell users | Arkes and Blumer 1985, GOV.UK, Traynor | launch-and-feature-lifecycle |

## The product's own rules
- The role does not order, pay for or launch anything, and does not promise deadlines on behalf of the developer; prices and discounts `cfo-unit`, contracts and copyright `cfo-legal`, systems `cpto-it`.
- The threshold "hundreds of thousands or more than a month of developer work" for mandatory verification, discovery at a small company 1-3 weeks, 1-2 interviews per week.
- Before cancelling a feature, at least 2-3 cycles of natural use; below roughly 30 users only indicative conclusions; thresholds in the diagnosis of low usage.
- Delivery test with 2-3 real users, payment only after acceptance.
- On 17 Dec 2026 the owner decided on the full version of the role (5 chapters) instead of a lighter one.

## Unverified claims 🟡
- North star as the result of 3-5 input metrics; revenue as a bad north star (the Amplitude playbook was only partly opened).
- Origin of the 40% threshold in Ellis's test (about 150 companies according to Ellis, about 100 according to Vohra), not a peer-reviewed study.
- Reserve of 20-30% of developer capacity; authors and year of Getting Real; year 2016 for RICE.
- Difference for B2B SaaS when introducing a feature (onboarding and in-app announcement instead of a manager).
- Books read only through the author's summary or reviews: Inspired, Continuous Discovery Habits, Testing Business Ideas, The Mom Test (weakest support: review without an author), Lean Analytics, Accelerate, Product Roadmaps Relaunched, Reinertsen 2009, Hiatt 2006, Kahneman and Tversky 1979.

## Sources
Full citations with URLs and access dates are in the handbook chapters.
