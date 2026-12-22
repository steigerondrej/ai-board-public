# Sklik and Reading Campaign Results
Verified: 2026-12-16 · Valid for: 3 months (until 2027-03-16) · Sources: [1]-[8]
Context: Sklik makes sense mainly for companies targeting the Czech market (Seznam search and its content network). The rules for reading results apply to all platforms and to small budgets, where there are few conversions and chance plays a big role.

## Rules and procedures
- Sklik: Conversion maximization (automatic bidding with a maximum CPA) is available for all campaign types **except video and audio**; condition to turn it on: **at least 30 conversions in the last 30 days** and the campaign active **for at least 7 days** [1].
- Sklik recommends a daily budget **at least 5× higher than the max. CPA**, not changing the max. CPA sooner than **14 days** after the last change, and evaluating results **no sooner than 2 weeks** after launch or change [1]. Do not run a duplicate of a campaign with manual CPC next to it, the campaigns compete against each other in the auction [1].
- Sklik Smart campaign: the advertiser supplies texts and images, Sklik handles targeting and placement in the search and content network on its own (incl. Seznam AI); it switches to Conversion maximization only after **30 conversions in search and 30 in the content network** within 30 days; you can't schedule time or control the split between networks [2].
- The Sklik budget is optimized over 7 days: the daily budget may be overspent, but weekly spend **does not exceed 7× the daily budget**; Sklik returns the excess to credit (on request, within 2 business days) if you haven't significantly changed the budget or CPC in the meantime [3]. The recommended ratio of daily budget : CPC is **100 : 1** [3].
- Differences from Google (verified only): different thresholds for automatic bidding (30/30 and 7 days of campaign activity) [1], a weekly instead of monthly spend cap [3], Smart campaign requires 30 conversions in each network separately [2].
- Incrementality: the only direct proof that an ad caused a conversion is a test with a control group. Google Conversion Lift compares a group that sees the ads with a group that doesn't; it is available only through a Google sales representative [4]. For lift tests, Meta treats **90% confidence or higher** as a reliable result and recommends a test power of **at least 80%** before the test [6].
- Research: Gordon, Zettelmeyer, Bhargava and Chapsky (Marketing Science 2019) compared large randomized experiments on Facebook with common observational measurement methods; the observational methods **often failed to correctly capture the true effect** of advertising [8]. 🟡 The details (15 experiments, observational methods mostly overstate the effect) come from general knowledge of the abstract, the full text was not available.
- Google Ads experiments: recommended length **2-3 weeks**, a statistically significant result is marked by a blue star; a non-significant result is usually due to a short duration, low traffic or a small share of traffic in the experiment [5].
- Meta A/B test: change only one variable, do not share the audience with other campaigns, run **at least 7 days** (max. 30) and longer when the customer converts later [7]; a winner at **65% confidence or higher** [6].

## How Performance advertising uses this
- It always calculates CAC from conversions in the company booking system; it lists the platform numbers alongside and tracks the platform / company ratio by campaign (why they differ, see the Meta Ads chapter).
- 🔧 AI board product choice (not a platform rule): it does not judge a campaign as "works / doesn't work" until it has at least **30 conversions in the company system** and at the same time **2 weeks** since the last significant change; until then it writes "not enough data" and gives only a CAC range. It relies on the thresholds of 30 conversions / 30 days (Google Smart Bidding, Sklik [1]) and 2 weeks (Sklik [1], Google see the Google Ads chapter).
- 🔧 Product choice: it evaluates an A/B test only when the platform rules are met (Meta: 7+ days and 65%+ confidence [6][7]; Google: significance star after 2-3 weeks [5]); otherwise "undecided", not a winner.
- If the owner wants to know whether advertising brings extra customers, it proposes a lift test or a simple geo or time holdout and warns that platform attribution won't prove it [4][8].
- For Sklik, before proposing Conversion maximization it verifies 30 conversions in 30 days and 7 days of running, a budget of at least 5× the max. CPA, and plans the next CPA change no sooner than 14 days out [1].
- It does not report overspending of the Sklik daily budget as an error, it watches the weekly total against 7× and, if exceeded, proposes a request for a credit refund [3].

## Common mistakes
- Taking platform conversions as proof that the ad brought in the customer; observational measurement is often wrong [8].
- Declaring an A/B test winner after 2-3 days or at confidence below 65% [6][7].
- Adding up conversions from Google, Meta and Sklik and dividing total spend by them instead of using company data.
- Tuning the max. CPA in Sklik every week, the model learns for up to 14 days [1].
- Testing a duplicate campaign in Sklik next to the original [1].

## Sources
[1] Conversion maximization, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/en/conversion-maximization, accessed 2026-12-16
[2] Smart campaign, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/en/display-network/smart-campaign/, accessed 2026-12-16
[3] Přečerpání rozpočtu, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/precerpani/, accessed 2026-12-16
[4] About Conversion Lift, Google Ads Help, https://support.google.com/google-ads/answer/12003020, accessed 2026-12-16
[5] Monitor your experiments, Google Ads Help, https://support.google.com/google-ads/answer/6318747, accessed 2026-12-16
[6] About confidence in your tests and experiments, Meta Business Help Center, https://www.facebook.com/business/help/239549606692303, accessed 2026-12-16
[7] Best practices for A/B tests in Meta Ads Manager, Meta Business Help Center, https://www.facebook.com/business/help/290009911394576, accessed 2026-12-16
[8] Gordon, B. R., Zettelmeyer, F., Bhargava, N., Chapsky, D.: A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook, Marketing Science 38(2), 193–225, 2019, https://doi.org/10.1287/mksc.2018.1135, metadata verified via Crossref 2026-12-16 (full text behind a paywall)
