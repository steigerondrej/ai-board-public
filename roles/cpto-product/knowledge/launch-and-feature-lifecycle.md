# Launch, rollout to users and the life of a feature
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17; app store requirements [14][16] to be re-verified every year in September) · Sources: [1]–[16]
Context: A company with its own app, system or digital service that has finished building a feature and is dealing with how to release it, how to get people to use it, what to do when they don't, and when to switch it off. Main case: a small service company (10-200 people) where the users are mostly its own employees, often in the field. Where a company that sells software (B2B SaaS) differs, it is written out. A/B tests of the website are in `roles/cro-web/knowledge/ab-tests.md`, customer interviews in `roles/cro-customer/knowledge/interviews-and-jtbd.md`, switching over a whole system and the rollback plan in `roles/cpto-it/knowledge/system-replacement.md`, training by procedure (TWI) in `roles/coo-processes/knowledge/procedures-and-checklists.md`.

## Rules and procedures
### Gradual launch and the ability to roll back
- Release a new feature first to a small share of users and watch the key numbers against the rest; only when they look safe, turn it on for everyone (canary release, e.g. 1% of users) [1].
- A feature flag (feature toggle) lets you deploy code that the user doesn't see and turn it on later without a new deployment [1][2]. Small changes are easier to review and to roll back [2].
- For a small service company the pilot is one crew, shift or branch with a manager who wants the feature, not a random percentage [product]. For B2B SaaS the feature is turned on for selected customers (beta), and a flag based on permissions can live for years [1].
- Flags are inventory that costs money: they add code branching and testing. When introducing a flag, create a task to remove it, give it an expiry date and keep an eye on how many there are [1].
- Before launch, write two sentences: **Success target** (a number and a deadline, e.g. 70% of technicians record jobs in the app within 6 weeks) and **Stop-loss** (the number at which we switch the feature off or roll it back, e.g. more than 3 lost jobs per week). Without them, after launch there is no way to decide whether to continue [product].
- Plan the metrics before building, and don't rely on analytics alone: add user feedback, phone support data and costs [3].
- Rollback plan: who decides on switching off, based on what, and how fast; a flag cuts it to minutes, without one a rollback is a new deployment [1][product].
### Rollout: a finished feature that nobody uses
- A finished feature is only the beginning. Usage is decided mainly by whether people find it useful: in 2 studies (152 users, 4 apps) perceived usefulness correlated with usage more strongly (r = 0.63) than perceived ease of use (r = 0.45), and ease works mostly through usefulness [7].
- Prosci ADKAR (Hiatt, 2006): for a person to change, they must go through five steps: know why the change (Awareness), want to take part (Desire), know how (Knowledge), be able to do it in practice (Ability) and have something to sustain it (Reinforcement) [5]. Support aims at the first step where it gets stuck [5]; knowledge alone is not enough and desire can't be ordered, only influenced [6].
- Employees don't choose a feature, they are given it. They need to hear from their manager why (what it saves them, not what it gives the company), training on their own jobs and a clear day from which the old ways (paper, SMS, spreadsheet) are no longer used [5][product].
- The old channel running in parallel is necessary for the transition, but without an end date people stay with it; GOV.UK plans the move between channels in advance, counts on assisted support for those who can't manage on their own, and reviews the plan after launch every 6-12 months [4].
- For SaaS the manager's place is taken by customer support, in-app announcements and a guide to first use (onboarding); but the decision about the change is made by the customer, not us 🟡 from general knowledge, unverified.
### Features for people in the field
- A small screen raises effort: what fits on one screen on a large monitor is 5 screens on a phone; so the most important action first and the rest out [10].
- Work in the field is interrupted (average mobile session 72 seconds versus roughly 150 on a computer) and there is no signal everywhere; the app must save work in progress continuously so people can pick it up again [10].
- Test on a phone, in gloves and on a weak signal during real work, not in the office on Wi-Fi [10][product].
### Diagnosing low usage
- Four causes, each with a different cure: they **don't know** about it (announcement, manager), they **can't** use it (training, interface changes), they **don't need** it (the feature solves the wrong problem, stop it) and it **doesn't work** (bug, slowness, offline; fix it) [5][7][product].
- How to tell them apart from usage data step by step: how many people opened the feature at least once (under half: they don't know), how many of them completed the task (completion rate [3]; low: they can't or it doesn't work), how many came back the following week (complete it and don't return: they don't need it) [3][product]. Errors and crashes from the logs separate "doesn't work" from "can't" [product].
- Data tells you where, not why. So an interview or observation with 5 users: 5 people find roughly 85% of usability problems, and three rounds of 5 with fixes in between pay off more than one round with 15 [8].
- Limits of five users: it applies to finding problems, not to numbers. With several user groups (technicians, dispatch) 3-4 from each [8]; for measuring (time, success rate) you need roughly 20 people, and with 10 the margin of error is around ±27% [9]. One user is not enough, they may be unrepresentative [8].
- Until the cause is clear, don't add a reward, contest, discount or campaign: if they don't need the feature or it doesn't work, a campaign only makes the failure more expensive [product].
### End of a feature
- Every feature keeps costing: maintenance, testing, complexity for users and developers; flags and dead code branches are debt [1]. Maintenance makes up most of the cost of software over its lifetime (numbers in `system-replacement.md`).
- Before switching off, decide what happens to the need the feature served: whether it disappeared or something else will cover it, and move users there [12].
- Announcement to users: what is changing, why, what they have to do and what will happen to their data; tell those connected to the feature through an API as early as possible, because changing their software takes time; people who need help through support and in the place where they use the feature [12].
- After switching off, keep a redirect or an explanation that the service has ended at the old address for at least a year; secure the data according to retention rules [12].
- For SaaS, deprecation is a promise to customers: the deadline and the replacement are announced in advance and kept [12][product]. For an internal feature, an announcement to managers and the switch-off day is enough [product].
- Sunk cost: whoever has already invested in a project is more inclined to continue it and overestimates its chance of success; the motive is not wanting to look wasteful [13]. Only future costs and benefits belong in the decision (the accounting side is in `roles/cfo-unit/knowledge/decision-economics.md`).
### Internal system or own app
- For a small company the best "product" is often a setup of a tool it already has (a form, a view, an automation), not a new app [product]; the ladder starting from the cheapest solution is in `roles/cpto-ai/knowledge/what-and-for-how-much.md`.
- A responsive website is usually the cheapest to develop and maintain and works on all devices; a native app makes sense for a permanent presence on the phone, device features or work without signal, and before it consider a progressive web app (PWA) [11].
- A native app is an endless cost even for a small closed group: it must be maintained with every operating system update [11].
- Google Play (as of 2026-12-17): from 31 Aug 2026 new apps and updates must target Android 16 (API 36); existing apps below Android 15 (API 35) will stop being available to new users on newer phones; the exception is permanently private apps only for your own organization [14]. A developer account is a one-time 25 USD [15].
- Apple (as of 2026-12-17): from 28 Apr 2026 apps are uploaded only built in Xcode 26 with SDK 26 and from 9 Sep 2026 they must target iOS 13 and higher; the Apple Developer Program costs 99 USD per year [16]. Requirements change every year, so an app without a developer on maintenance eventually drops out of the store [14][16][product].

## How Product uses this
- For every feature being launched it writes the pilot (who, how long), Success target, Stop-loss, rollback plan and the date to remove the flag [1][product].
- For a launch to employees it adds a rollout plan by ADKAR steps: who says why, who trains, when the old channel ends [5].
- With low usage, diagnosis first (data step by step, then 5 users), only after that a proposed cure [3][8].
- Once every half year it goes through features with low usage and proposes switching off with an announcement plan [12].
- It doesn't switch anything on or off; deployment is done by the developer, the decision by the CPTO with the owner, training by `coo-processes`.

## Common mistakes
- Releasing a feature to everyone at once without a way to switch it off quickly [1][2].
- Leaving flags in the code permanently, without an expiry date [1].
- Launching without a Success target and Stop-loss written in advance and then deciding by feel [product].
- Treating deployment as finished work and leaving employees to find the feature on their own [5][7].
- Letting the old paper or SMS channel run without an end date [4].
- Answering low usage with a campaign or a reward before it is clear whether they don't know, can't, don't need it, or it doesn't work [product].
- Using 5 users to measure numbers, or testing just one [8][9].
- Testing a field app in the office on Wi-Fi [10].
- Keeping alive a feature that nobody uses because "it already cost a lot of money" [13].
- Building a native app where a website or a setup of an existing tool is enough, and not counting on the yearly app store requirements [11][14][16].

## Sources
[1] P. Hodgson, Feature Toggles (aka Feature Flags), martinfowler.com, revize 2017-10-09 (typy přepínačů, canary release, přepínače jako zásoba), https://martinfowler.com/articles/feature-toggles.html, accessed 2026-12-17
[2] DORA (Google Cloud), Capabilities: Working in small batches, aktualizováno 2025-12-08 (dark launching, feature toggles, snazší vracení malých změn), https://dora.dev/capabilities/working-in-small-batches/, accessed 2026-12-17
[3] GOV.UK Service Manual (Government Digital Service), Measuring the success of your service, 2018-08-06 (metriky od začátku, víc zdrojů dat, úspěšnost a čas úkolů), https://www.gov.uk/service-manual/measuring-success/measuring-the-success-of-your-service, accessed 2026-12-17
[4] GOV.UK Service Manual (Government Digital Service), Measuring digital take-up, aktualizováno 2021-02-19 (přesun mezi kanály, asistovaná podpora, revize po 6–12 měsících), https://www.gov.uk/service-manual/measuring-success/measuring-digital-take-up, accessed 2026-12-17
[5] J. M. Hiatt, ADKAR: A Model for Change in Business, Government and our Community, Prosci 2006; kniha neotevřena, čerpáno ze stránky Prosci The Prosci ADKAR Model (pět kroků, první místo, kde to vázne), https://www.prosci.com/methodology/adkar, a z tiskové zprávy o vydání knihy (2006-08-10), accessed 2026-12-17
[6] The Open University (OpenLearn), Hybrid working and change management, odd. 9.4 Prosci's ADKAR change model (změna z pohledu jednotlivce, chuť nejde nařídit), https://www.open.edu/openlearn/money-business/hybrid-working-change-management/content-section-9.4, accessed 2026-12-17
[7] F. D. Davis, Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology, MIS Quarterly 13(3), 1989, s. 319–340; abstrakt přes Semantic Scholar, https://doi.org/10.2307/249008, accessed 2026-12-17
[8] J. Nielsen, Why You Only Need to Test with 5 Users, Nielsen Norman Group, 2000-03-19, https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/, accessed 2026-12-17
[9] J. Nielsen, Quantitative Studies: How Many Users to Test?, Nielsen Norman Group, 2006-06-25, https://www.nngroup.com/articles/quantitative-studies-how-many-users/, accessed 2026-12-17
[10] R. Budiu, Mobile User Experience: Limitations and Strengths, Nielsen Norman Group, 2015-04-19 (námaha na malé obrazovce, relace 72 s, ukládání stavu, proměnlivé připojení), https://www.nngroup.com/articles/mobile-ux/, accessed 2026-12-17
[11] GOV.UK Service Manual (Government Digital Service), Making sure your service works well on mobile, aktualizováno 2019-05-10 (responzivní web, PWA, kdy nativní aplikace, údržba při aktualizacích OS), https://www.gov.uk/service-manual/technology/working-with-mobile-technology, accessed 2026-12-17
[12] GOV.UK Service Manual (Government Digital Service), Retiring your service, aktualizováno 2025-08-26 (potřeba po vypnutí, oznámení uživatelům a uživatelům API, přesměrování, data), https://www.gov.uk/service-manual/phases/retirement, accessed 2026-12-17
[13] H. R. Arkes, C. Blumer, The Psychology of Sunk Cost, Organizational Behavior and Human Decision Processes 35, 1985, s. 124–140; čerpáno z abstraktu a citací v něm (plný text jen sken), https://doi.org/10.1016/0749-5978(85)90049-4, accessed 2026-12-17
[14] Android Developers (Google), Meet Google Play's target API level requirement, https://developer.android.com/google/play/requirements/target-sdk, accessed 2026-12-17
[15] Google, Play Console Help: Get started with Play Console (registrační poplatek 25 USD), https://support.google.com/googleplay/android-developer/answer/6112435, accessed 2026-12-17 (údaj z výpisu vyhledávání, stránka neotevřena celá)
[16] Apple, Upcoming Requirements, https://developer.apple.com/news/upcoming-requirements/, a What's included in the Apple Developer Program (99 USD ročně), https://developer.apple.com/programs/whats-included/, accessed 2026-12-17
