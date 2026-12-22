# Product Metrics and Product-Market Fit
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[14]
Context: How to tell that a feature, app, or digital service works: the people it was built for use it, come back to it, and you can show that it changed something. Applies to a small service company with its own system for customers or employees (dozens to hundreds of users) and to a company that sells software (B2B SaaS, thousands of users); where the advice differs, it is written out. Product-market fit (PMF) mainly concerns a product sold on the market; for an internal system we ask only about adoption and impact. Operations KPIs (jobs, cancellations, swings) belong to `coo-kpi`, ad measurement and attribution to `cro-measurement`, cohorts and customer departures to `roles/cro-retention/knowledge/departures-and-cohorts.md`, A/B tests to `roles/cro-web/knowledge/ab-tests.md`, incrementality to `roles/cro-measurement/knowledge/incrementality.md`. Here is only what is extra for the product.

## Rules and procedures
### What Product measures and what it does not
- A product metric answers the question "do people use this thing and does it help them?": the share of target users who used the feature, repeat use, retention, task success [4]. The number of jobs, revenue, and swings by city are operations KPIs (`coo-kpi`), click-through and cost per signup are ad metrics (`cro-measurement`) [product].
- Before launch, every feature has a written goal, signal, and metric, plus a Success target (number and deadline) and a Stop-loss (the number at which we roll it back or cancel it) [4] [product]. Without that, after launch people hunt for a number that "worked out".
- Start from why the service exists, pick 3-4 main indicators for the question "does it work?", measure the baseline before the change, and track continuously, not once [11].
### Vanity and actionable metrics
- A vanity metric looks good but does not say what to do: total visits, total messages sent, number of downloads [5]. An actionable metric leads to a decision, typically the difference between a group with the feature and one without [5].
- A number per customer or segment is better than a summary, because a summary hides the trend; behind a metric there should be specific people you can trace [5].
- A good metric is a share or ratio, not a cumulative total, can be compared over time and between groups, is easy to remember, and when it concerns an experiment, it is known in advance what will be done based on the result [6].
- Raw counts grow with the number of users on their own; normalize to a share or an average per user [4]. The number of weekly active users can theoretically grow even if everyone is replaced every week [4].
- An increase in views of a feature can mean popularity, or that people get lost in it [4].
### HEART: goals → signals → metrics
- HEART (Google, 2010) is five categories: Happiness, Engagement, Adoption, Retention, Task success (time, share of completed tasks, error rate) [4].
- Not all of them have to be used; the framework exists so that each category is decided on consciously. Engagement makes no sense for a tool people have to use (internal system, work); there it is task success and happiness [4]. That is the typical case of a small service company [product].
- Procedure: goal (what the user should manage to do) → signal (what behavior or attitude shows success or failure) → metric (a number for the dashboard) [4]. A signal should be sensitive and specific: move only with a better or worse experience, not for other reasons; failure is often easier to recognize (abandoning a task, "back") [4].
- A feature's goal can differ from the goal of the whole product [4].
### Adoption, activation, repeat use, retention
- Feature adoption = how many of those it is intended for used it at least once in a given period; what counts as "use" is defined in advance (e.g. a completed key task, not opening a screen) [4] [product].
- Feature audit: plot every feature on a chart of share of customers who use it × how often; top right is the core of the product, bottom left the weak spots; administrative features (password reset) are not evaluated [13]. For a weak feature there are four paths: remove it, increase adoption, increase frequency, improve it in a targeted way [13].
- Activation = first real value (first completed order in the app, first scheduled shift); an active user is counted by a key action, not by opening the app, and the window by natural frequency (daily for chat, quarterly for travel) [8].
- Retention = how many users from one period are still active in a later one; the period is chosen by product (week, month, 90 days). Adoption and retention are most useful for new features and rebuilds [4].
- Retention by cohorts by date of first use, not overall: overall retention is a weighted average of cohorts and large cohorts drown it out [8]. The calculation of cohorts and departures is in `departures-and-cohorts.md`.
### North star metric
- One metric that expresses the value the product gives customers (North Star Playbook, Amplitude, co-author John Cutler) [7].
- It should be the result of several input metrics that the team directly influences; revenue is a bad north star because it lags 🟡 from general knowledge, unverified (the main text of the playbook could not be opened).
- A small service company with one internal system does not need a north star, 3-4 indicators are enough [11] [product]. In SaaS it helps align the team, but it must not replace the vanity check: "number of registered accounts" is not a north star [5] [product].
### Product-market fit
- Definition: being in a good market with a product that can satisfy it [1]. When there is no PMF: customers get no value from the product, it does not spread by referral, usage does not grow fast, sales take long, and deals do not close [1].
- Sean Ellis's test: "How would you feel if you could no longer use the product?" Very disappointed / somewhat / not at all. Above 40% "very disappointed" Ellis considers PMF found [2].
- Origin of 40%: Ellis's experience with about 150 companies (interview 2009) [2], or "almost 100 startups" (according to Vohra 2018) [3]. It is not a peer-reviewed study, Ellis himself says the threshold may be elsewhere [2]. It is a correlation, not a limit that guarantees growth [product].
- Whom to ask: only people who experienced the main value and came back (Ellis: came back at least once; Vohra: used the product at least 2× in the last 2 weeks); minimum about 30 responses [2], or around 40 for an "approximately right" result [3].
- Superhuman (Vohra): start 22% (summer 2017), after narrowing to the segment of "very disappointed" 33%, after three quarters of work 58%. The work plan was split in half: strengthen what the enthusiasts love, and remove what holds back the "somewhat disappointed", for whom the main benefit is the same [3].
- Weaknesses of the test: the result can be raised by choosing whom you ask (segmentation is both a method and a risk) [3] [product]; it measures attitude, not behavior, so check it against retention [8] [product]; with 40 responses, 40% is actually 26-55% (Wilson, calculation [10] [product]).
- For a small service company with an internal app, the PMF test is not used, employees do not choose the tool; ask about task success and happiness [4] [product].
- The main PMF signal is retention: without PMF the cohort curve keeps falling to zero, with PMF it flattens; the higher it flattens, the healthier the product [8]. Without a flat curve, product first, not growth; growth tricks on weak retention just churn through users [8].
### Correlation is not causation
- Users of a feature leave half as often: from that you cannot tell whether the feature reduces or increases departures [9]. Office 365 users who see more errors and crashes leave less, because the intensity of use causes all three phenomena [9].
- The same applies to comparing cities or branches where the feature runs and where it does not: more active users and better branches choose the feature themselves (self-selection) [9] [product].
- A randomized controlled experiment is the best way to prove causation; an observational comparison is weaker evidence [9]. In practice: gradual rollout by random groups or branches, a control group without the feature, or at least before and after with a range and a comparison series [9] [product]. How to design a test and when it is feasible: `ab-tests.md` and `incrementality.md`.
### Small numbers
- Always give a share with an interval; the Wilson interval does not give a negative lower bound [10]. Example: 6 of 20 dispatchers used the feature = 30%, 95% interval 14.5-51.9%; 60 of 200 = 30%, interval 24.1-36.7% (calculation [product]).
- With dozens of users, do not draw conclusions from small differences, decide only on large ones (used / did not use) and add interviews (`roles/cro-customer/knowledge/interviews-and-jtbd.md`) [product].
### When to cancel a feature (sunset)
- Every feature has a permanent cost: hidden complexity that an estimate does not capture, a cluttered interface, and a weaker definition of the product [14].
- Candidate for cancellation: low adoption and frequency after enough time (at least 2-3 cycles of natural use) and neither raising adoption nor improvement worked [13] [product]. The Stop-loss written in advance decides, not the impression after launch [product].
- Procedure: find out what happens to the users' need; tell them what is changing, what they should do, and what will happen to their data; give connected systems (API) enough time; secure the data according to retention rules [12].
- B2B SaaS: canceling a feature that a customer pays for is also handled contractually (`cfo-legal`) [product].

## How Product uses this
- For every feature it records goal → signal → metric, baseline, Success target and Stop-loss, and the review date [4][11] [product].
- It states shares with a Wilson interval and the number of users; below about 30 users it writes "indicative only" [10] [product].
- It accepts the claim "the feature improved X" only with a control group or a gradual rollout; otherwise it writes "association, impact not proven" [9].

## Common mistakes
- Reporting success by downloads, signups, or views instead of the share of target users who come back [4][5].
- Taking the difference between feature users and others (or between branches) as proof of impact [9].
- Launching a feature without a Stop-loss written in advance and then hunting for a metric that worked out [4] [product].
- Running the Ellis survey among all registered users or choosing the segment only after seeing the results [2][3].
- Taking 40% as a scientific limit and not allowing for uncertainty with dozens of responses [2][10].
- Reading overall retention instead of curves by cohort [8].
- Measuring engagement for an internal tool that people have to use [4].
- Choosing a north star that the team moves directly, or revenue 🟡.
- Keeping a feature with low adoption because it already cost money (sunk cost) [13][14].

## Sources
[1] Marc Andreessen, 2007, The only thing that matters (Guide to Startups, part 4), pmarchive.com, https://pmarchive.com/guide_to_startups_part4.html, accessed 2026-12-17 (definition of PMF and its signs)
[2] Nivi (Venture Hacks), rozhovor se Seanem Ellisem, 14. 12. 2009, Sean Ellis interview, Venture Hacks, https://venturehacks.com/sean-ellis-interview, accessed 2026-12-17 (the question, the 40% threshold, ~150 companies, whom to ask, ~30 responses)
[3] Rahul Vohra, 2018, How Superhuman Built an Engine to Find Product Market Fit, First Round Review, https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/, accessed 2026-12-17 (22 → 33 → 58%, 4 questions, segmentation, ~40 responses, 50/50 plan)
[4] Kerry Rodden, Hilary Hutchinson, Xin Fu, 2010, Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications, Proceedings of CHI 2010, ACM (Google), https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/, full text https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36299.pdf, accessed 2026-12-17 (HEART, goals → signals → metrics, PULSE, normalization)
[5] Eric Ries, 2009, Vanity Metrics vs. Actionable Metrics, host na blogu Tima Ferrisse, https://tim.blog/2009/05/19/vanity-metrics-vs-actionable-metrics/, accessed 2026-12-17 (vanity and actionable metrics, per-customer metrics; the idea is expanded in the book The Lean Startup, Crown 2011, which was not opened)
[6] Alistair Croll, One Metric That Matters, leananalyticsbook.com (web knihy A. Croll, B. Yoskovitz, Lean Analytics, O'Reilly 2013), https://leananalyticsbook.com/one-metric-that-matters/, accessed 2026-12-17 (what makes a good metric; the book text on O'Reilly is not accessible)
[7] Archana Madhavan (Amplitude), 2019, Introducing The North Star Playbook, Amplitude blog (playbook spoluautor John Cutler), https://amplitude.com/blog/introducing-north-star-playbook, accessed 2026-12-17 (definition of the north star metric); playbook https://amplitude.com/books/north-star only the introduction was opened
[8] Sequoia Capital Data Science (J. Cuffe, A. Narayan, C. Narayanan, H. Wadhar, J. Wang), no date, Retention, https://articles.sequoiacap.com/retention, accessed 2026-12-17 (falling and flat curve, cohorts, active by key action)
[9] Ron Kohavi, Diane Tang, Ya Xu, 2020, Trustworthy Online Controlled Experiments, Cambridge University Press, kap. 1 (ukázka), https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf, accessed 2026-12-17 (example with departures of feature users, Office 365, hierarchy of evidence)
[10] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (Wilsonův interval pro podíl), https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, accessed 2026-12-17
[11] GOV.UK Service Manual (Government Digital Service), 2017, How to set performance metrics for your service, https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service, accessed 2026-12-17 (purpose, 3-4 KPIs, baseline, continuous measurement)
[12] GOV.UK Service Manual (Government Digital Service), 2016, aktualizace 2025, Retiring your service, https://www.gov.uk/service-manual/phases/retirement, accessed 2026-12-17 (when and how to retire a service, users, API, data)
[13] Des Traynor, 2014, Before you plan your product roadmap (feature audit), Intercom blog, https://www.intercom.com/blog/before-you-plan-your-product-roadmap/, accessed 2026-12-17 (adoption × frequency, four paths for a weak feature)
[14] Des Traynor, 2013, Product strategy means saying no, Intercom blog, https://www.intercom.com/blog/product-strategy-means-saying-no/, accessed 2026-12-17 (hidden costs of every feature)
