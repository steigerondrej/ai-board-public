# Incrementality
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]–[14]
Context: Attribution says who the ad credited, not how many customers wouldn't have come without it. The role needs to know which test can measure the real contribution of ads (mainly brand campaigns) and which test is feasible at all for a company with Prague, Brno and 60k CZK per week.

## Rules and procedures
### What incrementality is
- Incremental conversions = those that would not have happened without the ad. It is measured by comparing a group that could see the ad with a control group that was deliberately denied it; the difference is the lift [12].
- Observational methods (models on ordinary ad data) often fail to give the same result as a randomized experiment, even with rich demographic and behavioral data. Gordon et al. showed this on **15 experiments** at Facebook in the USA (**500M** user-experiment observations, **1.6B** ad impressions) [13]. For the basics see the Performance advertising handbook.
### Google Conversion Lift
- Access through a Google sales representative (see the Performance advertising handbook); once enabled, the study sets itself up in the Lift studies tab [1].
- **According to users:** minimum budget **5,000 USD** per study, at least **1,000 observed conversions per month**, at least one compatible conversion action. Campaign types: Search, Display, Video, Demand Gen, App, Performance Max. Duration at least **7 days**, recommended over **14 days** [1].
- Confidence is shown in a range of 50-95%; the target is **90%+**, 50-90% is only an indicative result [1].
- In 2025 Google began gradually moving to a **Bayesian methodology**: it uses historical campaign data, so fewer conversions are enough. The result requires at least **150 conversions in the test group and 65 in the control group**; it is reported from confidence above 50%, with an 80% credible interval [2].
- **By geography (beta):** only holdback and go-dark studies, campaigns must target one country, the unit is Google Marketing Areas (GMA). Feasibility is rated High / Medium / Low, and with Low Google does not recommend continuing [3].
### Geo tests
- Principle: in the test areas the spend is changed (switching off = go-dark, a new campaign only in some areas = holdback, increase = heavy-up), the control areas run unchanged [4].
- For geo experiments Google states: pre-test data at least **3× longer** than the test; a budget increase of more than **20%** triggers new learning, which typically lasts **4-5 days** [4].
- Meridian GeoX (open-source from Google): minimum **10 areas** for a simple design, 50 to 100+ recommended; requires **daily** data (weekly data fail validation); typical length 4 weeks, extending to 6-8 weeks lowers the minimum detectable effect; after the test 1-2 weeks of run-off. Few areas means weak test power or a large budget [5].
- Google's older **Matched Markets** library is archived on GitHub (last change 21 Aug 2025) [9].
- **GeoLift** (Meta, synthetic control): the facebookincubator/GeoLift repository returns 404 as of 16 Dec 2026 and the documentation redirects away from the public address [14]. Data requirements 🟡 from general knowledge, unverified.
- Prague and Brno as test and control are a weak comparison: two areas are far below the minimum of 10 [5], they differ in size, prices and seasonality, and any local event (a competitor, weather, a team outage) cannot be separated from the effect of the ads [product].
### Holdout
- Holdout = switching off a channel or campaign for a time and watching the drop. Meta lift tests create the test and holdout groups themselves, and Meta recommends starting with a test of the whole account; for some tests it shows the minimum or recommended spend [12]. For 90% confidence see the Performance advertising handbook.
- Risks for a small company: lost orders during the test, a competitor moves in on the brand in the meantime, the result is overridden by the season (spring, pre-Christmas cleanings), and a short test does not capture delayed orders [product].
### MMM: Meridian and Robyn
- **Meridian** (Google, free, open-source): minimum **2 years of weekly data** for a model by area and **3 years** for a national model [6]. For a national model, 2 years (104 points) is too little for a reliable estimate; when data is lacking, merge channels, drop variables, add areas or use stronger priors [7].
- **Robyn** (Meta, MIT license): at least **2 years of weekly data**, ratio **1 variable : 10 observations**; Meta strongly recommends calibrating the model with experiment results [10][11]. It describes itself as suitable for advertisers with rich data [11].
- For a company with 1-2 years of weekly data and 2 cities: 52-104 weeks can carry only a few variables (Google Ads brand, Google Ads other, Meta, season, price), so MMM gives wide intervals and little added value compared with a test [6][7][10].
### Brand campaigns in research
- Blake, Nosko and Tadelis (eBay): ads on brand keywords **had no measurable short-term benefit**; for non-brand keywords the ads influenced new and occasional customers, but most of the spend was consumed by frequent customers, so the average return came out **negative** [8].
- Transfer to a small company is limited: eBay has huge brand awareness and organic results in first place. A small cleaning company with a competitor bidding on its name may really benefit from brand, so it is a question for a test, not a conclusion to adopt [product].

## How Measurement and attribution uses this
- As the first step it recommends Meta Conversion Lift at the account level (it randomizes people, not areas, so it works even in a single city) [12][product]; Google Conversion Lift will, according to users, probably run into the 1,000 conversions per month [1], verify through a sales representative [1][2].
- For brand in Google Ads it proposes a time test: 2 weeks brand on, 2 weeks off, 2 weeks on, and tracks total new customers from the booking system + how many competitors show up on the brand [product]. The plan goes to the owner for approval, it changes nothing in the account itself.
- It does not recommend a Prague vs. Brno geo test as proof; at most as an indicative signal with an explicit caveat [5].
- It does not recommend MMM until the company has at least 2 years of clean weekly data by city and channel [6][10]; until then it advises storing weekly data now in the Meridian format [6].
- It records every test result as the **cost per incremental new customer** and compares it with the CAC from the platforms; the difference shows how much the platforms overestimate [product].

## Common mistakes
- Taking the eBay conclusion about brand as settled truth for a small company [8].
- Declaring a winner of a lift test under 90% confidence [1].
- Running a geo test with two cities and presenting the result as measured incrementality [5].
- A holdout during the seasonal peak or shorter than the time it takes customers to order [4].
- Building an MMM on a year of weekly data with ten channels and trusting its budget recommendations [7][10].
- Changing budgets by more than 20% during a test, which kicks off new learning [4].

## Sources
[1] Set up Conversion Lift based on users, Google Ads Help, no date, https://support.google.com/google-ads/answer/12005564?hl=en, accessed 2026-12-16
[2] About Bayesian methodology in Conversion Lift, Google Ads Help, no date, https://support.google.com/google-ads/answer/16627074?hl=en, accessed 2026-12-16
[3] Set up Conversion Lift based on geography, Google Ads Help, no date, https://support.google.com/google-ads/answer/14097193?hl=en, accessed 2026-12-16
[4] Implement campaigns for geo experiments, Google Ads Help, no date, https://support.google.com/google-ads/answer/18073432?hl=en, accessed 2026-12-16
[5] Meridian GeoX: FAQs, Google for Developers, no date, https://developers.google.com/meridian/geox/faqs, accessed 2026-12-16
[6] Meridian: Collect and organize your data, Google for Developers, no date, https://developers.google.com/meridian/docs/pre-modeling/collect-data, accessed 2026-12-16
[7] Meridian: Amount of data needed, Google for Developers, no date, https://developers.google.com/meridian/docs/pre-modeling/amount-data-needed, accessed 2026-12-16
[8] Blake, Nosko, Tadelis: Consumer Heterogeneity and Paid Search Effectiveness: A Large-Scale Field Experiment, NBER Working Paper 20171 (2014), publikováno v Econometrica 83(1), 155–174, 2015, https://www.nber.org/papers/w20171, accessed 2026-12-16
[9] google/matched_markets (archivovaný repozitář), GitHub / Google, 2025-08-21, https://github.com/google/matched_markets, accessed 2026-12-16
[10] Analyst's guide to MMM, Robyn / Meta Marketing Science, no date, https://facebookexperimental.github.io/Robyn/docs/analysts-guide-to-MMM/, accessed 2026-12-16
[11] facebookexperimental/Robyn, GitHub / Meta, no date, https://github.com/facebookexperimental/Robyn, accessed 2026-12-16
[12] Best practices to get started with Experiments, Meta Business Help Center, no date, https://www.facebook.com/business/help/2420136524735942?locale=en_US, accessed 2026-12-16
[13] Gordon, Zettelmeyer, Bhargava, Chapsky: A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook, Marketing Science 38(2), 193–225, 2019-03, https://pubsonline.informs.org/doi/10.1287/mksc.2018.1135, accessed 2026-12-16
[14] facebookincubator/GeoLift (repozitář nedostupný, HTTP 404), GitHub / Meta, no date, https://github.com/facebookincubator/GeoLift, accessed 2026-12-16
