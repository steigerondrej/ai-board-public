# A/B tests
Verified: 2026-12-16 · Valid for: 12 months (until 2027-12-16) · Sources: [1]–[9]
Context: With 8-10k visits and ~140 bookings per week, most A/B tests are on the edge of feasibility. The role must be able to calculate whether a test can produce a result at all, and recognize when a "winner" is just noise or a measurement error.

## Rules and procedures
### When a test makes sense
- The recommended number of users for a test is at least in the thousands; even small sites can test, but they will only detect medium to large changes [1].
- Test size is planned so that it has an **80% chance** of being significant when the difference is real (power 80%) [1]. A test with power below **50%** is underpowered and overestimates effects ("winner's curse") [6]. Of 115 tests on GoodUI.org, most were underpowered [1].
- Rough rule for sample size per variant: n = 16σ²/δ², where σ² is the variance of the metric (for conversion p(1−p)) and δ is the absolute difference you want to detect (power 80%, level 5%) [3].
### Illustrative calculation (not company data)
Standard formula for two proportions, two-sided, level 5% (z = 1.96), power 80% (z = 0.84), 50/50 split, baseline conversion **3%**, traffic **10,000 visits per week** (5,000 per variant):

| Minimum detectable effect (relative) | Conversion B | Per variant | Total | Weeks |
|---|---|---|---|---|
| +5% | 3.15% | 207,938 | 415,876 | 41.6 |
| +10% | 3.3% | 53,211 | 106,421 | 10.6 → 11 |
| +20% | 3.6% | 13,914 | 27,828 | 2.8 → 3 |
| +30% | 3.9% | 6,455 | 12,909 | 1.3 → 2 |

- The 16σ²/δ² rule [3] gives a similar 12,934 per variant for +20%. With the company's actual conversion of ~1.5% (140 out of ~9,000), +20% already needs **28,304 per variant, about 6.3 weeks** [product, calculated with the same formula]. Visits are not unique users, and users are split randomly, so in reality it is likely longer [product].
### Duration and conduct
- Run at least **1 full week** (a full weekly cycle) and then several more; full weeks are better than weekdays only [1]. Kohavi et al. recommend **2 weeks** and watching whether the effect fades [2].
- Novelty and primacy effects (the first reaction differs from the long-term one) are rare in practice, typically in recommender systems [2]; when they are a risk, extend the test [1].
- Don't peek along the way and don't stop at the first significance: continuous monitoring requires corrections [1], without which the type I error easily rises **fivefold** even with ~10,000 samples [5]. Set size and duration in advance.
### Trustworthiness check
- SRM (sample ratio mismatch): the ratio of users in the variants differs significantly from the plan (e.g. 50/50) [4]. About **6%** of tests at Microsoft have it, and ~**10%** of "narrowed" tests at LinkedIn [4]. Chi-squared test, Microsoft uses p < **0.0005** [4]; with SRM, don't trust the results until the cause is found [4]. A common cause: redirect in only one variant [4].
- Twyman's law: a number that looks interesting or different is usually wrong [2]. With an idea success rate of 1/3, a significant result is true with probability **89%**, for "breakthroughs" of 1 in 500 only **3.1%** [2]. Bing has an idea success rate of **10-20%** [2].
- Example: a study claimed that rounded buttons raised click-through by **55%**; three high-powered tests with more than **2,000×** more users found an effect roughly **100× smaller**, and the confidence interval included zero [6].
- Regular A/A tests (both groups the same version) verify the system and metric variance [1].
### Alternatives for low traffic
- A usability test with **5 users** finds roughly **85%** of problems; 3 rounds of 5 are better than 1 of 15 [8]. Quantitative studies need around 20 people [8].
- Session recordings and heatmaps at the step with the biggest drop-off, then targeted interviews [product].
- Before/after comparison only with a caveat: time is a major confounding factor, so variants should be run concurrently [1]. Compare before/after on the same days of the week and watch campaigns and seasonality [product].
### Tools
- Google Optimize and Optimize 360 ended on **30 Sep 2023**, running tests were terminated [9]. Google announced integrations with AB Tasty, Optimizely and VWO and published an API for connecting other tools to Google Analytics [9].

## How Web and conversion uses this
- Before every test proposal, it calculates the sample size and duration; if it comes out over ~6 weeks, it does not recommend the test and suggests another method [1][8].
- With low traffic, it tests one big change (e.g. the whole pricing step), not a button color; it aims for an effect of +20% or more [product, from the calculation above].
- Before reading the result, it always checks SRM and the number of full weeks [1][4].
- It treats a result above +30% as suspicious (Twyman) and looks for a measurement error before reporting it [2][6].
- Changes without a test (bug fixes, shortening a form) it recommends right away and evaluates before/after with a caveat [1].

## Common mistakes
- Ending a test as soon as the tool shows "95% certainty", after a few days [1][5].
- Launching a test without a power calculation and then reading a non-significant result as "no difference" [1][6].
- Redirecting variant B to a different URL and not checking SRM [4].
- Testing from Monday to Thursday and ignoring weekend orders [1].
- Celebrating a huge increase from a small sample instead of repeating the test [2][6].
- Adopting "intuitive" testing rules of thumb from tool vendors and agencies; Kohavi et al. call them often misleading [7].

## Sources
[1] Online Controlled Experiments and A/B Tests (R. Kohavi, R. Longbotham), Encyclopedia of Machine Learning and Data Mining, Springer, verze 2023-03-11, https://exp-platform.com/Documents/2023-03-11EncyclopeiaMLDSABTestingFinal.pdf, accessed 2026-12-16
[2] Seven Rules of Thumb for Web Site Experimenters (R. Kohavi, A. Deng, R. Longbotham, Y. Xu), KDD 2014, https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf, accessed 2026-12-16
[3] Statistical Challenges in Online Controlled Experiments: A Review of A/B Testing Methodology (N. Larsen, J. Stallrich, S. Sengupta, A. Deng, R. Kohavi, N. T. Stevens), arXiv, 2022-12-21, https://arxiv.org/pdf/2212.11366v1, accessed 2026-12-16
[4] Diagnosing Sample Ratio Mismatch in A/B Testing (A. Fabijan a kol.), Microsoft Research, Experimentation Platform, 2020-09-14, https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/, accessed 2026-12-16
[5] Always Valid Inference: Continuous Monitoring of A/B Tests (R. Johari, L. Pekelis, D. Walsh), arXiv 1512.04922, 2015, https://ar5iv.arxiv.org/html/1512.04922, accessed 2026-12-16
[6] Power Analysis is Essential: High-Powered Tests Suggest Minimal to No Effect of Rounded Shapes on Click-Through Rates (R. Kohavi a kol.), arXiv 2512.24521, v3 2026-04-06 (Econ Journal Watch 23(1), 2026), https://arxiv.org/abs/2512.24521, accessed 2026-12-16
[7] A/B Testing Intuition Busters (R. Kohavi, A. Deng, L. Vermeer), KDD 2022, https://exp-platform.com/abtestingintuitionbusters/, accessed 2026-12-16 (only the abstract verified)
[8] Why You Only Need to Test with 5 Users (J. Nielsen), Nielsen Norman Group, 2000-03-18, https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/, accessed 2026-12-16
[9] [Sunset September 2023] Google Optimize, Nápověda Google Optimize, no date, https://support.google.com/optimize/answer/12979939, accessed 2026-12-16
