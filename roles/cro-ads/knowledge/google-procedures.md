# Google Ads: best practices and weekly check
Verified: 2026-12-16 · Valid for: 3 months · Sources: [1]-[12]
Context: small Czech companies with a budget of 20-200k CZK per month, few conversions per campaign, targeting CZ and EU. Google writes its practices for accounts with enough data; for a small account the main risk is fragmented data and premature conclusions. Labels: **[Google]** = Google says so, **[product]** = rule of thumb of the AI board product, not a Google claim.

## Rules and procedures
### Account structure for a small budget
- [Google] Keywords with the same budget or goal belong in one campaign, keywords with the same landing page or creative in one ad group. Merge single-keyword ad groups into thematic ones, don't duplicate matches of one keyword across multiple ad groups, don't split campaigns by device ("Smart Bidding already accounts for the device"). Smart Bidding works best when optimizing for a single goal [1].
- [Google] Campaigns with one goal and accurate conversion data; pair Smart Bidding with broad match and RSA; test strategies with an experiment on a large, long-running campaign [2].
- [Google] Multiple campaigns with the same strategy can run on a portfolio strategy or a shared budget; when campaigns with a shared budget run on different portfolios, the strategy is "misconfigured" [5].
- [product] At 20-200k CZK per month, typically 1-3 Search campaigns (brand, non-brand, possibly a second service with a different margin) and at most one PMax. Each strategy with a target CPA or ROAS should have at least roughly 30 conversions per 30 days; below that, rather use Maximize conversions without a target or merge. 🟡 from general knowledge, unverified: on the verified pages Google gives no fixed minimum of conversions for Search.
- [Google] Demand Gen with Target CPA: daily budget at least 10× the target CPA (see chapter 04). [product] Therefore, with a budget under roughly 50k CZK, don't recommend Demand Gen with a CPA target.

### Brand and non-brand
- [Google] Exact match in a Search campaign takes priority over PMax; brand exclusions in PMax block brand queries in Search, Shopping and YouTube search inventory; negative keywords and brand exclusions also apply to search themes [8][12].
- [Google] On the verified pages Google explicitly does not recommend separating brand and non-brand; it only says to segment by business goal and shared budget or goal [1].
- [product] Separate brand into its own campaign, because it has a different goal (CPA is often several times lower) and mixed with non-brand it would mask expensive non-brand. Then put a brand exclusion for your own brand on PMax and report brand and non-brand separately.

### Target changes and evaluation
- [Google] The bidder reacts within minutes, but a new target settles in 1-2 conversion cycles (cycle = typical time from click to conversion). Don't make multiple target changes within one cycle without a real business reason. A big target change has a similarly big impact on spend or volume. Evaluate only after 100% of conversions are reported [3].
- [Google] Evaluate after 2 conversion cycles or 2 weeks, whichever is longer; a change of budget, target or creative does not trigger the learning status [4]. Google gives no specific percentage of change [3][4].
- [product] Change the CPA or ROAS target in steps of max. 10-20% and at most once per conversion cycle (min. 2 weeks).
- [Google] As of 17 Aug 2026, campaigns with Target CPA and ROAS that are "Limited by budget" stick to the target more strictly; campaigns that were beating the target may lose performance without intervention. Google recommends setting the target based on actual CPA/ROAS for the last month excluding the conversion delay period, or switching to Maximize, leaving headroom in the budget and waiting 1-2 cycles; don't make data exclusions because of it. Below 7 conversions Google does not recommend a target [5].
- [Google] For PMax use the same conversion goals as in Search, take the target from other campaigns and when evaluating leave out the last N days of conversion delay. Keep Final URL expansion on and exclude unsuitable URLs (careers, FAQ) [8]. Change weak assets no sooner than after 2-3 weeks; recommended counts: 11+ headlines, 2+ long headlines, 4+ descriptions, 4+ images 1.91:1 and 4+ 1:1, at least 1 video [9].

### Budget and spend pacing
- [Google] Daily spend can be up to 2× the average daily budget, monthly you pay at most 30.4× the daily budget. After a budget change mid-month, the cap is the new daily budget × remaining calendar days [6].
- [Google] "Limited by budget": the budget is too low, or a campaign with Maximize clicks would get more traffic with a higher budget. Google does not show a recommended budget when the campaign rarely uses up its budget or has little data [5].
- [product] With a limited budget, first narrow down (locations, schedule, negative keywords, remove weak ad groups), only then propose an increase with an estimate of the CPA of additional conversions.

### Experiments
- [Google] Custom experiments are available for Search, Display, Video and Hotel, not for App and Shopping. The advertiser chooses the budget share; Search can split by cookies or by search. Up to 5 experiments can be scheduled, one runs at a time. The result can be applied to the original campaign or converted into a new one [7].
- [Google] Let it run for 2-3 weeks. A statistically significant result is marked with a blue star; reasons why it is missing: short duration, little traffic, small budget share, or the change made no difference. The confidence level can be adjusted in the report [7].
- [product] Test only one big change (strategy, landing page, broad match), not small things; with a few dozen conversions per month expect 4-6 weeks and that significance may not come.

### Weekly check (Monday, about 30 minutes)
1. Search terms and negative keywords including search terms in PMax (procedure in chapter 01) [8].
2. Disapproved and limited ads in Policy manager: appeal max. 3× per ad, at least 24 hours between appeals; after a failure make a small edit to the text or URL to trigger a new crawl. As of 21 Jul 2026 a decision older than 6 months can't be appealed from the account [10].
3. Measurement health: number of conversions by action against last week; in case of an outage immediately propose a data exclusion for the click days [11].
4. Spend pacing: spend against 30.4× the daily budget, "Limited by budget" status [5][6].
5. Change history for the week (who, what, when, 2 years back) and what auto-apply did [12].
6. Google recommendations: go through them, apply nothing without evaluating the impact on CPA.

## How Performance advertising uses this
- Every proposal is labeled as resting on a Google claim or on a rule of thumb of the product, so the owner knows what is fact.
- Before a target change it finds out the conversion cycle and proposes the change only after 2 cycles or 2 weeks of data.
- For small accounts it proposes merging, not further splitting; a new campaign only for a different budget, goal or market.
- It reports brand separately and flags when PMax or non-brand starts collecting brand queries.
- It runs the weekly check as a checklist in a fixed order and reports only deviations and proposals for approval.
- It proposes an experiment only where the data volume gives a chance of a result; otherwise it recommends tracking before and after with an explicit warning about uncertainty.

## Common mistakes
- Splitting a small budget into many campaigns and ad groups, so no strategy has enough conversions.
- Changing the CPA target every few days and evaluating results before delayed conversions are reported.
- After 17 Aug 2026 leaving Limited by budget campaigns with an old target they used to beat.
- Mixing brand and non-brand in one campaign and praising a "cheap CPA" that is mostly the brand.
- Declaring an experiment winner after a week without a significance star.
- Panicking over daily spend above the budget; the monthly cap of 30.4× decides.
- Repeatedly appealing a disapproval without editing the ad.

## Sources
[1] The ABCs of Account Structure, Google Ads Help, no date, https://support.google.com/google-ads/answer/14752782, accessed 2026-12-16
[2] Finding success with Smart Bidding, Google Ads Help, no date, https://support.google.com/google-ads/answer/6167140, accessed 2026-12-16
[3] How to make target adjustments with Search Smart Bidding, Google Ads Help, no date, https://support.google.com/google-ads/answer/10433846, accessed 2026-12-16
[4] About Smart Bidding learning, Google Ads Help, no date, https://support.google.com/google-ads/answer/13020501, accessed 2026-12-16
[5] Frequently asked questions about changes to Target-based bid strategies (https://support.google.com/google-ads/answer/17125145) a Fix "Limited by budget" status (https://support.google.com/google-ads/answer/6385220), Google Ads Help, no date, accessed 2026-12-16; on the "misconfigured" shared budget see About bid strategy statuses, https://support.google.com/google-ads/answer/6263057 (🟡 only from search result, page not downloaded)
[6] About spending limits, Google Ads Help, no date, https://support.google.com/google-ads/answer/10486637, accessed 2026-12-16
[7] Set up a custom experiment (https://support.google.com/google-ads/answer/6261395) a Monitor your experiments (https://support.google.com/google-ads/answer/6318747), Google Ads Help, no date, accessed 2026-12-16
[8] Multiply conversions with Performance Max (https://support.google.com/google-ads/answer/11189316) a About Performance Max campaigns (https://support.google.com/google-ads/answer/10724817), Google Ads Help, no date, accessed 2026-12-16
[9] Best practices for asset groups in Performance Max campaigns, Google Ads Help, no date, https://support.google.com/google-ads/answer/14528220, accessed 2026-12-16
[10] Fix a disapproved ad or appeal a policy decision, Google Ads Help, no date, https://support.google.com/google-ads/answer/9338593, accessed 2026-12-16
[11] Use data exclusions for conversion data outages, Google Ads Help, no date, https://support.google.com/google-ads/answer/10276486, accessed 2026-12-16
[12] About change history (https://support.google.com/google-ads/answer/19888) a Apply brand exclusions to Performance Max or Search campaigns (https://support.google.com/google-ads/answer/14505308), Google Ads Help, no date, accessed 2026-12-16
