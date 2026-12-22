# GA4 and UTM: where the customer came from
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]-[14]
Context: Measurement and attribution must be able to say whether a cleaning booking came from Google Ads, from Meta, or from somewhere else, and explain why the numbers in GA4, in Ads and in the booking system never fully match.

## Rules and procedures
### Event model and key events
- GA4 collects everything as events. There are four kinds: automatically collected (run right after installation), enhanced measurement (only when turned on), recommended (prescribed names and parameters) and custom, which should be created only when nothing else fits [5].
- One data submission has a limit of 16 KB, events are sent in batches of at most 20 [5].
- A key event is an event marked as important for the business, a standard property can hold at most **30** of them (Analytics 360 **50**). It is marked with a star in Admin > Events, the Editor role is needed; a new event with "Mark as key event" turned on right away requires the Marketer role [4].
- 🟡 From general knowledge, unverified: the renaming of "conversions" in GA4 to "key events" happened in 2024; the word "conversion" in GA4 now means an action used for Google Ads. How to get a key event into Ads as a conversion: see the Performance advertising handbook.

### UTM parameters
- GA4 reads `utm_id`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content` and `utm_source_platform`. `utm_creative_format` and `utm_marketing_tactic` are not yet shown in GA4 reports [1].
- Always fill in at least `utm_source`, `utm_medium` and `utm_campaign`; missing parameters end up in reports as "(not set)" [1].
- Values are case-sensitive: `google` and `Google` are two different sources for GA4 [1].

### Default channel groups and "Unassigned"
- Paid Social with manual tagging: the source matches the list of social networks and the medium matches the regex `^(.*cp.*|ppc|retargeting|paid.*)$` (so `cpc`, `paid_social` etc.) [2].
- Organic Social: the source is a social network, or the medium is `social`, `social-media`, `sm` etc. Email: source or medium `email`/`e-mail`. Referral: medium `referral`, `app` or `link` [2].
- Google Ads with auto-tagging falls into Paid Search (Search campaigns) or Cross-network (Performance Max, Demand Gen, Smart, Local) [2].
- Unassigned = no rule matches [2]. Typical causes of "(not set)": the `session_start` event is missing (the Google tag does not fire on the "Initialization" trigger), incomplete or wrong UTM, an unlinked Google Ads account, sending events after consent was refused, the `srsltid` parameter without a Google referrer [3].

### gclid, redirects, payment gateways, multiple domains
- Auto-tagging adds the GCLID parameter to a click from an ad and saves it in the Analytics cookie. With a redirect, the GCLID must make it all the way to the landing page [6].
- In GA4, auto-tagging takes precedence over manual UTM and there is no switch for the opposite [6].
- The difference between clicks in Ads and sessions in GA4 is caused mainly by: redirects that lose parameters, leaving before the tag loads, multiple clicks in one session, invalid clicks (Ads filters them out, GA4 does not), auto-tagging turned off, bookmarks with gclid and server rewrite rules [7].
- A payment gateway from which the customer returns to the website is entered in "List unwanted referrals" (Admin > Data streams > Configure tag settings), max. **50** domains per stream; GA4 then adds `ignore_referrer=true` to the events. GA4 excludes your own domains by itself [9].
- Cross-domain: all domains must have a tag with the same "G-" ID; GA4 adds the `_gl` parameter to the link. It is lost with a redirect, with navigation through JavaScript, or when another script stops the click propagation [10].

### Retention, thresholds, sampling, modeling
- Retention of user and event data is 2 or 14 months (360 also 26/38/50). It applies only to explorations and funnels, it does not limit standard reports. An extension also applies to data already collected [11]. 🟡 The default value is 2 months (general knowledge, not stated on the page).
- Data thresholds hide rows with demographics and with search terms when there are few users; they cannot be set, a longer period helps [12].
- Sampling occurs for a query over **10 million** events in a standard property [13].
- Modeling data without consent needs at least **1,000 events per day** with `analytics_storage='denied'` for **7 days** and **1,000 users per day** with consent on 7 of the last 28 days, and even then it is not guaranteed. It is shown with the "Blended" reporting identity [14].

### Why the numbers don't match
- Google Ads attributes a conversion to the day of the click, not the day of the conversion; for comparison with your own system use the "All conv. (by conv. time)" column. Data is filled in over 24-48 hours and a difference from GA4 of up to about **20%** is normal according to Google because of different attribution models [8].

## How Measurement and attribution uses this
- It recommends one UTM convention for everything outside Google Ads [product]: all lowercase, no diacritics, hyphens instead of spaces. `utm_source` = `facebook` / `instagram` / `newsletter` / `letak`; `utm_medium` = `paid_social` (Meta), `email`, `sms`, `qr`, `referral`; `utm_campaign` = `yyyy-mm_city_service` (e.g. `2027-03_brno_myti-oken`); `utm_content` = creative label; `utm_id` = campaign ID from Meta.
- It leaves Google Ads on auto-tagging and does not add it manually, because GA4 would override UTM with gclid anyway [6]. Meta ads must have UTM [product]; 🟡 without them they typically show up in GA4 as referral or organic social from facebook.com or instagram.com (general knowledge, unverified).
- The booking form should save `utm_*` and `gclid` into hidden fields, so that every booking in the internal system can be matched to its source; matching bookings back to Ads: see the Performance advertising handbook (offline import) [product].
- Once a month it compares three numbers: bookings in the system, the `rezervace` key event in GA4 and conversions in Ads "by conv. time". It treats a difference up to 20% as normal [8], and above 20% it looks for the cause (consent, redirects, duplicated tag) [product].
- For a small cleaning company it expects that modeling in GA4 almost certainly won't kick in (under 1,000 users per day) [14] and that thresholds will hide demographics; it therefore decides based on longer periods and on the internal system [product].
- It recommends setting retention to 14 months, so that the season (spring cleaning) can be compared year over year in explorations [11].

## Common mistakes
- UTM on internal website links (an "Order a cleaning" banner with `utm_source=web`), which breaks the original source of the visit [product].
- Mixed letter case (`Facebook`, `facebook`, `FB`), so one channel is in three rows [1].
- A medium for paid Meta like `social` or `facebook_ads`: the first falls into Organic Social, the second into Unassigned [2].
- A redirect from `http` or from an address without `www` that drops gclid and UTM [6][7].
- A payment gateway or an external booking domain without setup: the booking is then attributed as a referral from the gateway [9][10].
- Comparing the "Conversions" column in Ads with daily bookings in the system, regardless of the click date [8].

## Sources
[1] URL builders: Collect campaign data with custom URLs, Google Analytics Help, no date, https://support.google.com/analytics/answer/10917952, accessed 2026-12-16
[2] Default channel group, Google Analytics Help, no date, https://support.google.com/analytics/answer/9756891, accessed 2026-12-16
[3] What the value (not set) means in your reports, Google Analytics Help, no date, https://support.google.com/analytics/answer/13504892, accessed 2026-12-16
[4] Mark events as key events, Google Analytics Help, no date, https://support.google.com/analytics/answer/13128484, accessed 2026-12-16
[5] About events, Google Analytics Help, no date, https://support.google.com/analytics/answer/9322688, accessed 2026-12-16
[6] About auto-tagging, Google Ads Help, no date, https://support.google.com/google-ads/answer/3095550, accessed 2026-12-16
[7] Clicks and Sessions Discrepancy for Google Ads and Google Analytics: Troubleshoot, Google Analytics Help, no date, https://support.google.com/analytics/answer/14452452, accessed 2026-12-16
[8] Understand your conversion tracking data, Google Ads Help, no date, https://support.google.com/google-ads/answer/6270625, accessed 2026-12-16
[9] Identify unwanted referrals, Google Analytics Help, no date, https://support.google.com/analytics/answer/10327750, accessed 2026-12-16
[10] Set up cross-domain measurement, Google Analytics Help, no date, https://support.google.com/analytics/answer/10071811, accessed 2026-12-16
[11] Data retention, Google Analytics Help, no date, https://support.google.com/analytics/answer/7667196, accessed 2026-12-16
[12] [GA4] About Data Thresholds, Google Analytics Help, no date, https://support.google.com/analytics/answer/9383630, accessed 2026-12-16
[13] About data sampling, Google Analytics Help, no date, https://support.google.com/analytics/answer/13331292, accessed 2026-12-16
[14] [GA4] Behavioral modeling for consent mode, Google Analytics Help, no date, https://support.google.com/analytics/answer/11161109, accessed 2026-12-16
