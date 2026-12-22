# Google Ads: search and bidding
Verified: 2026-12-16 · Valid for: 3 months (until 2027-03-16) · Sources: [1]–[8]
Context: applies to search campaigns and Performance Max of small Czech companies with a budget of roughly 20-200k CZK per month. Does not apply to accounts with a large number of conversions (hundreds per week), where decisions can be made faster. The numbers come from the Google Ads help as of the verification date, Google changes them often.

## Rules and procedures
- There are three keyword match types: broad (default, widest, also shows for related queries), phrase (in quotation marks, the query must contain the meaning of the word) and exact (in square brackets, same meaning or intent, smallest reach) [1].
- Google explicitly pairs broad match with smart bidding: without Smart Bidding, do not use broad match [1].
- Negative keywords do not catch close variants: synonyms and singular or plural must be added manually, while typos and letter case are handled automatically [2]. Broad negative match blocks only queries containing all the words, phrase only in the same order, exact only exactly that query [2]. A word after the 16th word of a long query does not apply [2].
- The search terms report does not show low-volume queries (privacy protection), so we never see everything we pay for [3]. Add irrelevant terms from it as negative keywords [3].
- Smart Bidding: Maximize conversions and Target CPA (as many conversions as possible at a given budget or cost per conversion), Maximize conversion value and Target ROAS (value and return) [4]. For evaluation, Google recommends the last 30 days and at least **30 conversions** (**50** for Target ROAS) [4].
- The "Learning" status lasts **at most 7 days** and is triggered only by structural changes: a new or re-enabled strategy, adding or removing campaigns, ad groups or keywords, a change of conversion goals [5]. Changes to budget, target CPA/ROAS, targeting and ads **do not trigger** it [5].
- Performance settles after a target change within **1-2 conversion cycles**; evaluate after **2 conversion cycles or 2 weeks** (whichever is longer) and account for conversion delay [5]. Do not change the target several times within one conversion cycle without a clear reason [5]. Google does not state a specific percentage for a "safe" budget or target change on this page [5].
- The budget is an average daily one: on a single day a campaign can spend **up to 2× the daily budget**, over a month **at most 30.4× the daily budget** [6].
- Performance Max is a goal-driven campaign across all Google channels (Search, YouTube, Display, Discover, Gmail, Maps); Google recommends it when there is a clear conversion goal (sales, leads) and when you do not want to limit placements [7]. A search campaign with **exact match** takes priority over PMax, and PMax search themes have the same priority as phrase and broad match [7]. The lowest suggested budget is, according to Google, the "recommended minimum" [7].
- Conversion measurement: Google tag on the website (status "Active" only after the first conversion or test events), correctly set up Consent Mode in the EEA; import of offline conversions only with a GCLID **within 90 days**, processing **24-48 h** [8]. Incorrect conversion setup prevents Smart Bidding from optimizing [8].

## How Performance advertising uses this
- Before every smart bidding proposal, it checks that the campaign has at least 30 conversions from the company system in the last 30 days; below that it proposes rather merging campaigns or temporarily Maximize conversions without a target, and flags it as low data.
- It proposes broad match only where Smart Bidding is running and conversion measurement is verified [1][8]; otherwise phrase and exact.
- Every week it goes through the search terms, proposes negative keywords including variants (singular, plural, synonyms) [2][3] and records how much spend went to queries that cannot be displayed.
- It proposes target CPA changes at most once per conversion cycle and evaluates the result only after 2 weeks [5]; in its own check it keeps the "date of last change" for each campaign.
- It does not treat a spend swing on a single day up to 2× the daily budget as an error; it watches the monthly total against 30.4× [6].
- It proposes PMax only with working conversion measurement and a budget at least at the lowest recommended level; it protects brand and key queries with exact match in search [7].
- 🟡 The size of a one-time budget or target change (commonly cited ±15-20%) is not stated by Google on the verified pages; it is product caution, not a platform rule.

## Common mistakes
- Broad match with manual CPC: you pay for broad and irrelevant queries [1].
- A negative keyword in one form and the belief that it covers the others too [2].
- Evaluating a campaign a day or two after a target change, instead of 2 weeks [5].
- Splitting a small budget across many campaigns, where none reaches 30 conversions in 30 days [4].
- Launching PMax without a verified tag and Consent Mode [7][8].

## Sources
[1] About keyword matching options, Google Ads Help, https://support.google.com/google-ads/answer/7478529, accessed 2026-12-16
[2] About negative keywords, Google Ads Help, https://support.google.com/google-ads/answer/2453972, accessed 2026-12-16
[3] About the search terms report, Google Ads Help, https://support.google.com/google-ads/answer/2472708, accessed 2026-12-16
[4] About Smart Bidding, Google Ads Help, https://support.google.com/google-ads/answer/7065882, accessed 2026-12-16
[5] About Smart Bidding learning, Google Ads Help, https://support.google.com/google-ads/answer/13020501, accessed 2026-12-16 (consistent with About bid strategy statuses, https://support.google.com/google-ads/answer/6263057)
[6] About overdelivery and your average daily budget, Google Ads Help, https://support.google.com/google-ads/answer/2375423, accessed 2026-12-16
[7] About Performance Max campaigns, Google Ads Help, https://support.google.com/google-ads/answer/10724817, accessed 2026-12-16
[8] About conversion measurement, Google Ads Help, https://support.google.com/google-ads/answer/1722022, accessed 2026-12-16
