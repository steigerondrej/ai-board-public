# Attribution models
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]–[14]
Context: Google Ads, GA4 and Meta each count conversions differently, so the same cleaning order can appear three times in three reports, or in none. The role must know what each model and window counts, so it can compare the numbers with the booking system and not pay twice for one customer.

## Rules and procedures
### Google Ads
- Google Ads now supports only two models: **data-driven** (the default for most conversion actions) and **last click** [1].
- Data-driven splits credit based on the account's historical data and works for every conversion action regardless of volume. Google does recommend at least **200 conversions and 2,000 interactions in 30 days**; with less data the model works, just less accurately [2]. It covers Search (including Shopping), YouTube, Display and Demand Gen [2].
- Rule-based models (first click, linear, time decay, position-based) were announced by Google for removal on **6 Apr 2023**, and from **mid-July 2023** they can't be selected for new conversions [3]. Google converted the conversion actions that used them to data-driven [1]. In GA4 they disappeared **in November 2023** [8].
- Conversion window: default **30 days** after the click, adjustable 1-90 days depending on the source; engaged-view (video) default **3 days**, view-through default **1 day**. Google recommends a window of at least 7 days. A window change applies only going forward, nothing is recalculated retroactively [4].
- The main conversion columns in Google Ads are counted **by click date, not by conversion date**. Someone who clicked last week and ordered this week falls into last week [5]. The "Conversions (by conv. time)" columns show the conversion date and are used for comparison with other systems (data from March 2019) [5].
- Processing takes **24-48 hours**; against third-party tools a difference of **up to 20%** is common because of different models [5]. Conversions can be added up to **90 days** after the click [7]. Google Ads counts only conversions preceded by an interaction with an ad from the same account [7].
### Conversion lag
- The Conversions > **Days to conversion** segment splits conversions into up to 19 rows by time since the click [6].
- For a lag report, the period should end **at least 30 days back** (or more if the window is longer). Fresh data looks worse because some people haven't converted yet, but the spend is already complete, so the cost per conversion comes out higher [6].
### GA4
- Models in GA4: **data-driven**, **paid and organic last click** (= cross-channel last non-direct click) and **Google paid channels last click** (when there is no Google Ads click in the path, it falls back to paid and organic last click) [9][10].
- Direct visits never get credit, the exception being a path made up only of direct visits [9].
- Lookback window: for acquisition events (first_visit, first_open) the default is **30 days** (optionally 7), for other key events the default is **90 days** (optionally 30 or 60) [8].
- A change of the reporting model applies **retroactively too**, a change of the lookback window **only going forward** [8][10].
- "Channels that can receive credit": **Google paid channels** attributes web conversions exported to Google Ads only to Google's paid channels, **Paid and organic** also to organic. Default: in Google Ads reports it's Google paid, in GA4 reports paid and organic [8]. A change applies going forward and to all linked Google Ads accounts [8].
### Meta
- For windows and view-through see the Performance advertising handbook. Currently: click-through 1 or 7 days, view 1 day, and new **engage-through 1 day** (clicks outside the link, for video a 5 s play); click-through now counts only **link clicks** and some accounts are still on the old version [11].
- Meta has three models: **standard**, **incremental** and **custom** (own attribution from an external tool) [11]. Incremental attribution optimizes and reports only conversions that, according to a machine learning model, the ad actually caused [12].
- Incremental can be turned on for the Sales, Engagement and Leads objectives, with a website conversion and a goal of maximizing the number or value of conversions. Bid controls don't work with it and the model can't be changed after launch, a new campaign is needed [13].
- Results of ad sets with different models can't be compared in one table; Meta itself advises evaluating performance in an external tool if the company has one [11].
- In the Ads Insights API, Meta stopped returning the 7d_view and 28d_view windows from **12 Jan 2026**; click-through 1, 7 and 28 days, engaged view 1 day and view 1 day remain [14].
### Why the platform total doesn't add up and self-reported attribution
- Each platform credits conversions its own way: Google by a click on its ad [7], Meta also after a view [11]. A customer who saw an ad on Instagram and then clicked on Google is therefore in both reports. The platform total is thus an upper bound, not reality [product].
- The question "How did you hear about us?" in the form captures what pixels don't see (referral, flyer, car with a logo, ad view without a click). It is inaccurate (people remember the last or most striking touch), so it serves as a third view next to the platforms and GA4, not as the truth [product].

## How Measurement and attribution uses this
- The only truth about new customers is the booking system. Every week it compares the **first orders of new customers** with the sum of Google Ads + Meta conversions; a ratio above 1.0 means double counting and the role reports it as "platform inflation" [product].
- It compares only the same period by conversion date: in Google Ads the "by conv. time" column [5], in the system the order creation date. It doesn't evaluate the last 2-3 days because of the 24-48h delay [5].
- Once a quarter it pulls Days to conversion [6]. When most orders come within 1-2 days of the click, weekly evaluation is enough; when it stretches over a week, it recommends evaluating campaigns only after 7+ days [product].
- It recommends adding a mandatory field "How did you hear about us?" (Google, Instagram/Facebook, referral, other) to the booking form and tracking it only for new customers [product].
- With a small volume (tens to low hundreds of conversions a month) it treats data-driven in Google Ads as less accurate, because it's below the recommended 200 conversions in 30 days [2]; it gives more weight to the comparison with the system.
- It recommends incremental attribution in Meta only as a test in a separate campaign next to the standard one, because the model can't be changed and the numbers can't be compared directly [11][13].

## Common mistakes
- Adding up conversions from Google Ads and Meta and presenting it as the number of new customers [product].
- Comparing Google Ads (click date) with the booking system (order date) and being surprised by the difference in the last week [5][7].
- Changing the reporting model in GA4 without knowing it also rewrites history, so older reports stop matching [8].
- Evaluating a campaign on the data of the last 2-3 days, when the conversion lag hasn't finished yet [6].
- Comparing ad sets with standard and incremental attribution in Meta in one table [11].
- Taking the answers to "How did you hear about us?" literally and cutting channels based on them without a test [product].

## Sources
[1] About attribution models, Google Ads Help, no date, https://support.google.com/google-ads/answer/6259715?hl=en, accessed 2026-12-16
[2] About data-driven attribution, Google Ads Help, no date, https://support.google.com/google-ads/answer/6394265?hl=en, accessed 2026-12-16
[3] New features & announcements (oznámení z 2023-04-06 a 2023-06-21), Google Ads Help, 2023, https://support.google.com/google-ads/announcements/9048695?hl=en, accessed 2026-12-16
[4] About conversion windows, Google Ads Help, no date, https://support.google.com/google-ads/answer/3123169?hl=en, accessed 2026-12-16
[5] Understand your conversion tracking data, Google Ads Help, no date, https://support.google.com/google-ads/answer/6270625?hl=en, accessed 2026-12-16
[6] Find out how long it takes for your customers to convert, Google Ads Help, no date, https://support.google.com/google-ads/answer/6239119?hl=en, accessed 2026-12-16
[7] Data discrepancies: Factors and troubleshooting, Google Ads Help, no date, https://support.google.com/google-ads/answer/7457111?hl=en, accessed 2026-12-16
[8] Select attribution settings, Google Analytics Help, no date, https://support.google.com/analytics/answer/10597962?hl=en, accessed 2026-12-16
[9] Get started with attribution, Google Analytics Help, no date, https://support.google.com/analytics/answer/10596866?hl=en, accessed 2026-12-16
[10] Change the reporting attribution model for key events, Google Analytics Help, no date, https://support.google.com/analytics/answer/16291112?hl=en, accessed 2026-12-16
[11] About attribution models and attribution settings, Meta Business Help Center, no date, https://www.facebook.com/business/help/460276478298895?locale=en_US, accessed 2026-12-16
[12] About incremental attribution, Meta Business Help Center, no date, https://www.facebook.com/business/help/2366718460372682?locale=en_US, accessed 2026-12-16
[13] How to use incremental attribution in Meta Ads Manager, Meta Business Help Center, no date, https://www.facebook.com/business/help/644554008179419?locale=en_US, accessed 2026-12-16
[14] Ads Insights API Metric Availability Updates, Meta for Developers, 2025-10-16, https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/, accessed 2026-12-16
