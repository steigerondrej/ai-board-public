# Meta Ads: structure and the learning phase
Verified: 2026-12-16 · Valid for: 3 months (until 2027-03-16) · Sources: [1]-[8]
Context: applies to Facebook and Instagram campaigns of small Czech companies with a budget in the tens of thousands of CZK per month, where there are few optimization events. For large accounts with thousands of conversions per week, the learning phase is a smaller problem. The numbers are from the Meta Business Help Center as of the verification date.

## Rules and procedures
- An ad set usually leaves the learning phase after **roughly 50 results per week** since the last significant edit; during learning, performance is less stable and CPA is usually higher [1]. The "Last significant edit" column can be added in Ads Manager [1].
- Significant edit (restarts learning): any change to targeting, ad (creatives), optimization event, bid strategy, adding a new ad to the ad set, a pause of **7 days or longer** [2].
- Depending on the size of the change, these can be significant: a change to the budget, the ad set spend limit, the cost per result target, or the target ROAS [2]. Meta gives only an example: 100 → 101 USD does not restart learning, 100 → 1,000 USD may [2]. It does not state the exact percentage.
- "Learning limited": the ad set will probably not reach roughly 50 optimization events per week after the last significant edit; it is not a penalty [3]. Causes: small audience, low budget, low bid limit, auction overlap, rare event, too many ads at once [3]. Fix: merge ad sets and campaigns, broaden the audience, raise the budget or limit, optimize for a more frequent event (e.g. from purchase to add to cart) [3].
- Fewer ad sets and ads means more learning for each; merge similar ad sets, set the budget so it brings the needed number of results, and do not change it often [1].
- Advantage+ campaign budget (formerly CBO): one campaign budget is continuously shifted to the ad sets with the best opportunities; it suits **2 ad sets** and up, and results should be judged at the campaign level, not the ad set level [4]. Editing the campaign budget can send several ad sets back into learning at once; shifting the budget itself does not restart learning [2].
- The daily budget is a weekly average: on one day Meta spends **up to 75% more** (cap **175%** of the daily budget), over a Sunday-Saturday week **at most 7×** the daily budget; with a budget shared between ad sets up to **210%** per day [5].
- Advantage+ audience: AI finds the audience itself, Meta recommends A/B testing it in almost all campaign types, **not for retargeting** [6]. For the Sales, Leads and App promotion objectives Meta recommends full Advantage+ campaigns [6]. 🟡 That "Advantage+ sales campaigns" are renamed "Advantage+ shopping campaigns" comes from a Meta product page, not from the help center.
- Attribution (standard model): click within **1 or 7 days**, view within **1 day**, "engaged view" (non-link click, 5 s of video) within **1 day**; there is also a new incremental model, and results from different models cannot be compared [7]. 🟡 The default setting "7-day click + 1-day view" is not stated on the current page.
- Why Meta shows different numbers than the company: it credits conversions even after a mere view, measures across devices, defines metrics differently; conversely, ad blockers and limited data sharing reduce the counts [8].

## How Performance advertising uses this
- For each ad set it counts optimization events over the last 7 days; below ~50 it proposes merging ad sets or a more frequent event, not further splitting [1][3].
- Between significant edits it holds at least a week and bundles changes into one intervention, because every change of creative or targeting restarts learning [2].
- It proposes budget changes in smaller steps; 🟡 Meta does not state the threshold (often cited as ~20%), it is product caution.
- For small budgets it proposes this structure: 1 campaign per objective, Advantage+ campaign budget, 2-3 broad ad sets, creatives tested inside the ad set [3][4].
- It does not report a daily spend swing up to 175% as an error, it watches the weekly total against 7× [5].
- It calculates CAC from conversions in the company's system, takes Meta numbers as a direction; for each campaign it states the ratio "Meta conversions / company conversions" and its change over time [7][8].
- It leaves retargeting to the manual audience, and proposes acquisition via Advantage+ audience with an A/B test [6].

## Common mistakes
- Judging the CPA of an ad set in the learning phase as final [1].
- Fixing "Learning limited" by splitting further into smaller audiences instead of merging [3].
- Comparing the CPA of ad sets inside an Advantage+ campaign budget and switching off the "expensive" ad set [4].
- Adding up Meta and Google conversions and comparing them with company data: both platforms can claim the same conversion, Meta even after a mere view [7][8].
- Pausing an ad set for 7+ days "as a test", after which learning starts over [2].

## Sources
[1] About the learning phase for ad sets in Meta Ads Manager, Meta Business Help Center, https://www.facebook.com/business/help/112167992830700, accessed 2026-12-16
[2] About significant edits and the learning phase for Meta ads, Meta Business Help Center, https://www.facebook.com/business/help/316478108955072, accessed 2026-12-16
[3] About learning limited, Meta Business Help Center, https://www.facebook.com/business/help/269269737396981, accessed 2026-12-16
[4] About Advantage+ campaign budget, Meta Business Help Center, https://www.facebook.com/business/help/153514848493595, accessed 2026-12-16
[5] About daily budgets, Meta Business Help Center, https://www.facebook.com/business/help/190490051321426, accessed 2026-12-16
[6] About Advantage+ audience, Meta Business Help Center, https://www.facebook.com/business/help/273363992030035, accessed 2026-12-16
[7] About attribution models and attribution settings, Meta Business Help Center, https://www.facebook.com/business/help/460276478298895, accessed 2026-12-16
[8] About conversion count differences between Meta Ads Reporting and third-party reporting tools, Meta Business Help Center, https://www.facebook.com/business/help/147965221941551, accessed 2026-12-16
