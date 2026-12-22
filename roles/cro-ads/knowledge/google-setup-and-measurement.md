# Google Ads: campaign setup, ads and measurement
Verified: 2026-12-16 · Valid for: 3 months · Sources: [1]–[24]
Context: small Czech businesses with a budget of 20-200k CZK per month, targeting CZ and the EU (consent under GDPR). Complements the chapter on keyword match types, Smart Bidding, budgets and PMax basics; I don't repeat that here. Does not apply to Hotel, App and Shopping campaigns (they have their own rules).

## Rules and procedures
### Campaign setup and default traps
- **Location:** the default option is "Presence or interest" (people in the area and people who show interest in it), Google lists it as the default and recommended. "Presence" = only people who are in the area or regularly are. After switching to Presence, most campaigns get fewer impressions. Location exclusion is Presence by default [1].
- **Search partners** are turned on by default in a new Search campaign; you turn them off in Settings > Networks (uncheck "Include Google search partners"). CTR on partners does not affect Quality Score and Google does not show which partner site the ad ran on (exception: PMax) [2].
- **Display Expansion in Search:** it is turned on by the "Include Google Display Network" option. From 10/2026 you can set a priority (High/Low) and a daily budget cap in %; from 02/2027 campaigns with Display Expansion will be converted automatically and spend may shift between Search, partners and Display. To keep the current behavior: Display on Low and a 50% cap [3]. 🟡 from general knowledge, unverified: the new Search campaign wizard has the Display network preselected.
- **Language:** Google may show an ad to a user with a different search language when it is sure the user understands the ad's language; it does not translate the ad text [22].
- **Ad schedule:** the default is "all day"; you can adjust bids by day and hour [22].
- **Device bid adjustments:** range −100% to +900%. With Target ROAS, Maximize conversions and Maximize conversion value only −100% works (turning the device off); with Target CPA the adjustment is treated as an adjustment of the target CPA. Manual adjustments with Smart Bidding are generally "not supported" [4].
- **Automatically applied recommendations (auto-apply):** can, among other things, change CPA and ROAS targets, switch bidding, add broad match and other keywords, extend to search partners, turn on Display expansion, delete "redundant" negative keywords, edit RSAs. A budget increase is not among them; "Add responsive search ads" has not been applied automatically since 26 Jan 2026. You turn it off in the auto-apply settings, applied changes are in the History tab and in Change history [5].
- **Optimization score** (0-100%) only estimates how well the account is set up according to Google's recommendations; Quality Score does not use it [6]. It is not a performance metric.

### Ads and assets
- **RSA:** 3-15 headlines of 30 characters, 2-4 descriptions of 90 characters, 2 paths of 15 characters. Pinned text in the positions Headline 1, Headline 2 and Description 1 is always shown, Headline 3 and Description 2 are not. Pinning reduces the number of tested combinations and Ad Strength, and Google does not recommend it to most advertisers. Recommendation: at least 2 RSAs per ad group rated Good or Excellent [7].
- **Ad Strength** (Incomplete to Excellent) **is not an auction factor:** it does not count toward Ad Rank, Quality Score or whether the ad runs. It measures the relevance of the texts to the keywords, the number of assets and sitelinks (at least 6 improves the rating); it does not rate landing page quality [8].
- **Assets (formerly extensions):** sitelinks, callouts, structured snippets, calls, locations, images, prices, promotions, apps, lead form, text disclaimers. Some can be set at the account or campaign level; account-level automatic assets are added by Google itself. Display is not guaranteed (it depends on expected impact, position and Ad Rank), text disclaimers are the exception. Google recommends 4 or more asset types [9]. 🟡 from general knowledge, unverified: the more specific level (ad group > campaign > account) overrides the more general one.

### Quality Score and Ad Rank
- **Quality Score** 1-10 at the keyword level from 3 components: expected CTR, ad relevance, landing page experience (each Above average / Average / Below average). It is compared with advertisers on exactly the same search over the last 90 days. **It is not an input to the auction**, it is a diagnostic [10].
- **Ad Rank** consists of: bid, ad and landing page quality at the given moment, Ad Rank thresholds, auction competitiveness, search context (location, device, time, query, other ads) and expected impact of assets. A relevant ad can beat a higher bid at a lower price [11].

### Conversion measurement
- **Primary vs. secondary actions:** primary ones are in the Conversions column and drive bidding (if the goal is used for bidding), secondary ones only in "All conversions". Exception: in a custom goal, both are used for bidding [12].
- **Counting:** "Every" for purchases, "One" for leads (one lead per click). Web conversions and imports default to "Every", calls from ads to "One". A change applies only going forward [13].
- **Conversion window:** click default 30 days (adjustable 1-30, 60, 90), Google recommends at least 7 days; engaged-view 3 days; view-through 1 day. A change is not retroactive [14].
- **Enhanced conversions:** add hashed (SHA256) first-party data, e.g. email, to existing conversions. A version for web (online purchases) and for leads (offline sales that started with a lead on the web) [15].
- **Offline import:** a conversion uploaded more than 90 days after the last click is not imported; for enhanced conversions for leads the limit is 63 days and only files via Google Ads Data Manager are supported. Statistics appear after about 3 hours [16].
- **Consent Mode (EEA):** basic = tags blocked until the choice in the banner, without consent nothing goes to Google; advanced = tags load, without consent they send cookieless pings and allow more accurate conversion modeling. Modeling needs a data threshold; the impact is visible after 7 full days [17]. For the EEA the parameters `ad_user_data` and `ad_personalization` were added; when a tag is blocked until interaction with the banner, Google cannot verify consent and data loss is a risk [18]. Without action, from the beginning of March 2024 only users outside the EEA go into audiences of linked advertising products; remarketing and personalization require consent via `ad_personalization` [19]. 🟡 from general knowledge, unverified: the exact impact of missing CMv2 on conversion measurement in Google Ads.
- **Data exclusions** during a measurement outage (broken tag, duplicated conversions, failed upload): exclude the click days including conversion lag, at least 90% of the affected clicks; do not use often or long-term, do not remove after deployment; does not work in Demand Gen. Fluctuations of 1-2 conversion cycles [20].
- **Seasonality adjustments:** only for a large expected change in conversion rate for short events of 1-7 days, over 14 days results are worse. Search: only Target CPA and Target ROAS; PMax: all strategies [21].

### Performance Max and Demand Gen
- **PMax:** asset groups = sets of assets around a theme or audience; audience signals only guide learning, they are not a targeting restriction; a Search campaign with an exact match keyword identical to the query takes priority over PMax [23].
- **Search themes:** up to 50 per asset group, same priority as phrase and broad in Search; negative keywords apply to them [23][24].
- **Control:** negative keywords at the PMax campaign level and shared lists (since 2025), search terms report for all PMax, device and age targeting, full asset statistics, reportable and removable assets from Final URL expansion, channel performance report [24]. Final URL expansion also shows other pages of the site and generates dynamic assets, the advertiser is responsible for the content [23].
- **Brand exclusions** in PMax apply only to Search, Shopping and YouTube search inventory [24]. **Account-level negative keywords:** max. 1,000 per account, apply to Search, PMax, App, Shopping, Smart and Local; they do not take close variants [24].
- **Demand Gen:** YouTube incl. Shorts, Discover, Gmail, Display network; lookalike segments; minimum 5 USD per day; with Target CPA Google recommends a daily budget of at least 10× the target CPA. Display campaigns are moving to Demand Gen (voluntarily from 06/2026) [24].

## How Performance advertising uses this
- When auditing a new campaign, it goes through the default traps in a fixed order: location, networks (partners, Display), language, auto-apply, primary conversions, counting, Consent Mode.
- For a local business, it proposes switching the location to "Presence" (the product's rule, Google recommends the opposite); it explains the trade-off: fewer impressions, but fewer clicks from elsewhere.
- It never uses Optimization score and Ad Strength as proof of performance; CPA, ROAS and the number of quality leads decide.
- For lead businesses it wants "One", only a real lead or sale as primary, and enhanced conversions for leads with import within 63 days.
- During a measurement outage, it proposes a data exclusion with the exact range of days and warns about 1-2 cycles of fluctuations.
- For EU clients, it verifies Consent Mode v2 (both new parameters, basic vs. advanced) before it starts dealing with bidding.
- It writes nothing into the account itself: it presents every change as a proposal with an impact estimate.

## Common mistakes
- Leaving the default "Presence or interest" for a business that serves only one city, and paying for clicks from abroad.
- Leaving search partners and Display Expansion on without checking the segment by network.
- Auto-apply turned on, quietly changing CPA and ROAS targets, adding broad match and deleting negative keywords.
- Primary conversions on micro-actions (page visit, phone click) and "Every" for leads, so bidding optimizes on noise.
- Chasing Ad Strength "Excellent" and pinning headlines for control, which narrows testing.
- Consent Mode only in basic mode or without `ad_user_data` and `ad_personalization`; remarketing audiences from the EEA then do not grow.
- Deleting and re-adding data exclusions or using them on ordinary fluctuations.
- Relying on audience signals in PMax as targeting and not watching brand exclusions, so PMax collects its own brand.

## Sources
[1] About advanced location options, Google Ads Help, no date, https://support.google.com/google-ads/answer/1722038, accessed 2026-12-16
[2] About the Google Search Network, Google Ads Help, no date, https://support.google.com/google-ads/answer/1722047, accessed 2026-12-16
[3] About Display Expansion on Search campaigns, Google Ads Help, bez data (zmiňuje 10/2026 a 02/2027), https://support.google.com/google-ads/answer/7193800, accessed 2026-12-16
[4] About bid adjustments, Google Ads Help, no date, https://support.google.com/google-ads/answer/2732132, accessed 2026-12-16
[5] About applying recommendations automatically, Google Ads Help, no date, https://support.google.com/google-ads/answer/10279006, accessed 2026-12-16
[6] About optimization score, Google Ads Help, no date, https://support.google.com/google-ads/answer/9061546, accessed 2026-12-16
[7] About responsive search ads, Google Ads Help, no date, https://support.google.com/google-ads/answer/7684791, accessed 2026-12-16
[8] About Ad Strength for responsive search ads, Google Ads Help, no date, https://support.google.com/google-ads/answer/9921843, accessed 2026-12-16
[9] About assets, Google Ads Help, no date, https://support.google.com/google-ads/answer/7331111, accessed 2026-12-16
[10] About Quality Score for Search campaigns, Google Ads Help, no date, https://support.google.com/google-ads/answer/6167118, accessed 2026-12-16
[11] Ad Rank: Definition, Google Ads Help, no date, https://support.google.com/google-ads/answer/1752122, accessed 2026-12-16
[12] About primary and secondary conversion actions, Google Ads Help, no date, https://support.google.com/google-ads/answer/11461796, accessed 2026-12-16
[13] About conversion counting options, Google Ads Help, no date, https://support.google.com/google-ads/answer/3438531, accessed 2026-12-16
[14] About conversion windows, Google Ads Help, no date, https://support.google.com/google-ads/answer/3123169, accessed 2026-12-16
[15] About enhanced conversions, Google Ads Help, no date, https://support.google.com/google-ads/answer/9888656, accessed 2026-12-16
[16] Guidelines for importing offline conversions, Google Ads Help, aktualizace 04/2026, https://support.google.com/google-ads/answer/15081888, accessed 2026-12-16
[17] About consent mode, Google Ads Help, no date, https://support.google.com/google-ads/answer/10000067, accessed 2026-12-16
[18] Updates to consent mode for traffic in European Economic Area (EEA), Google Ads Help, no date, https://support.google.com/google-ads/answer/13695607, accessed 2026-12-16
[19] [GA4] Verify and update consent settings in Google Analytics, Analytics Help, no date, https://support.google.com/analytics/answer/14275483, accessed 2026-12-16
[20] Use data exclusions for conversion data outages, Google Ads Help, no date, https://support.google.com/google-ads/answer/10276486, accessed 2026-12-16
[21] About seasonality adjustments, Google Ads Help, no date, https://support.google.com/google-ads/answer/10369906, accessed 2026-12-16
[22] Choose your location and language settings (https://support.google.com/google-ads/answer/1722072) a About Ad Scheduling (https://support.google.com/google-ads/answer/2404244), Google Ads Help, no date, accessed 2026-12-16
[23] About Performance Max campaigns (https://support.google.com/google-ads/answer/10724817) a Use search themes with your Performance Max campaign (https://support.google.com/google-ads/answer/14767319), Google Ads Help, no date, accessed 2026-12-16
[24] Unlock more visibility and control in Performance Max, Google Ads Help, 2025-08-07, https://support.google.com/google-ads/answer/16451273; Apply brand exclusions to Performance Max or Search campaigns, https://support.google.com/google-ads/answer/14505308; About account-level negative keywords, https://support.google.com/google-ads/answer/11396330; About Demand Gen campaigns, https://support.google.com/google-ads/answer/13695777; all accessed 2026-12-16
