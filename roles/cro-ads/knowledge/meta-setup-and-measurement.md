# Meta Ads: objectives, audiences, creative and measurement
Verified: 2026-12-16 · Valid for: 3 months (until 2027-03-16) · Sources: [1]–[18]
Context: small Czech companies with a budget of 20-200k CZK per month, ads in the EU (GDPR, cookie consent). Complements the chapters on the learning phase, budget, attribution and consolidation, which are not included here. Does not apply to political ads (banned in the EU, [4]) and does not cover app campaigns in detail.

## Rules and procedures
### Campaign objective, conversion location, performance goal
- Ads Manager has 6 simplified objectives: Awareness, Traffic, Engagement, Leads, App promotion, Sales [1]. The old "Conversions" objective is gone: website conversions are now done through Leads (web, app) or Sales (web, app, Messenger, WhatsApp) [1].
- The setup has three layers: campaign objective (the overall result), conversion location (web, form, chat, call) and performance goal (what the system actually optimizes delivery for) [1]. The result is decided by the performance goal and the chosen event, not by the name of the objective.
- Form directly in FB/IG (instant form): objective Leads, conversion location Instant forms. The "Website and instant forms" combination sends people to wherever they are more likely to convert, but it only supports "Maximize number of leads" and the Lead event; optimizing for quality leads ("qualified leads") works only with a separate conversion location [18]. A quality filter can be turned on (verification via SMS) [18].
- Booking an appointment on the website: objective Leads, conversion location Website, optimization for the standard event Schedule (booking a visit) or Lead; online payment: objective Sales with the Purchase event [1][9]. Choosing Schedule for bookings is a product recommendation, Meta does not explicitly prescribe it.
- 🟡 from general knowledge, unverified: the objective of an already running campaign cannot be changed, a new campaign = new learning.

### Pixel, Conversions API, events
- Meta recommends a redundant setup: send the same events both by pixel from the browser and via the Conversions API (CAPI) from the server, CAPI captures what the pixel loses [7]. Goal: ratio of CAPI event coverage to pixel at least **75%** (Events Manager, event coverage) [7].
- Deduplication: matching event_name and pixel eventID = event_id in CAPI; Meta discards the duplicate if it arrives within **48 hours** of the first one; fallback matching via fbp or external_id works mainly when the browser event arrives first [8]. Without deduplication, conversions are counted twice [7].
- Event Match Quality (EMQ): score up to **10** for server events; it improves with more customer parameters (email, phone, IP, name), client_user_agent is mandatory for web events, send external_id and event_id with all of them [10]. Data only with a legal basis and consents [7]. Send events in real time [7].
- Standard events (17), among others Lead, Schedule, Contact, SubmitApplication, CompleteRegistration, Purchase [9]. Custom events (name up to 50 characters) and custom conversions (rules over URLs in Events Manager, max **100 per ad account**, can be optimized for) [11]. The parameters value and currency are mandatory for purchases and for value optimization [11].
- Value optimization (Maximize value of conversions) requires an event with a value and currency and, on the web, at least **100 conversions with 5 different values in 14 days**; getting access can take several weeks [12].

### Audiences
- Advantage+ audience: **controls** are a hard boundary (location, minimum age, excluded custom audiences, languages); **suggestions** are soft (age, gender, detailed targeting, included custom audiences) and the ad can go beyond them, never beyond the controls. Meta's example: a "women" suggestion can also be delivered to men [3].
- The system will not exceed the location unless you check "Reach more people likely to respond" [3]. Hard limit on age, gender or interests: choose "Further limit" and uncheck "Use as a suggestion" [3]. Audiences that should never see the ad (employees, existing clients) belong in the ad account settings [3].
- Campaigns in a special category do not have Advantage+ audience [3].

### Placements and creative
- Advantage+ placements: the system buys the cheapest opportunities across placements, not the lowest price in each one. Turning off an "expensive" placement can make the whole worse (Meta's example: 9 results for 27 USD vs. 8 for 26 USD) [13].
- Aspect ratios: feed 1:1 and 4:5 (image for FB feed 4:5, for IG feed 1:1), Stories, Status and Reels **9:16**, carousel 1:1, Audience Network 9:16 [14]. Up to 10 images or videos in one ad; the system fills in missing ratios by cropping or AI, check the crops and safe zone; a crop alone does not stop delivery, placement opt-out is for that [14].
- Advantage+ creative: around 30 enhancements (some generative AI: text, backgrounds, animation, music, translations, captions); it changes media and text "while preserving the main message", some are on by default, they can be turned off at any time, also in bulk [15]. Special categories and regulated industries may not have AI features [15].
- Flexible format: multiple images, videos and texts in one ad, the system chooses the format; max 5 texts per type; only Sales and App promotion objectives [16]. 🟡 dynamic creative not verified here.
- Creative fatigue: frequency = impressions / reach; when performance drops as frequency rises, the audience is tired and it is time to change the creative or targeting [17]. Meta does not state a fixed threshold.

### Special categories (SAC)
- Categories: housing, employment, financial products and services (replaced "Credit" as of January 2025), social issues, elections and politics [4][6].
- **Employment** = an ad that promotes or links to a job opportunity (full-time and part-time, internship, certification), also job boards, job fairs and ads for company benefits without a specific offer [4]. Hiring is always SAC.
- For ads targeted to the USA, Canada and Europe: age fixed at **18-65+**, gender cannot be chosen, radius around a city or point min. **15 km** in Europe, no postal codes, locations and interests cannot be excluded, behaviors and demographics are banned, interests only from an approved list, lookalikes unavailable, saved audiences removed; custom audiences are allowed [6][4].
- Politics: in the EU as of 6 Oct 2025 it is not possible to create or edit ads about social issues, elections and politics (TTPA regulation) [4][6]. Not choosing the category = rejection [4].

### Approval
- Most ads pass review within **24 h**, a review can also come after launch. A change of targeting, creative, optimization or billing event triggers a new review; a change of budget, bid or schedule does not [5].
- Reasons for rejection: violation of the law in the advertiser's country, discrimination, deceptive practices, violation of the Advertising Standards or Commerce Policies [2]. Editing or deleting does not remove the violation from the account, deleting makes you lose the option of a review; review in Business Support Home, target within 48 h; repeated violations = account restriction [2].

## How Performance advertising uses this
- For every campaign proposal it states the triple objective / conversion location / performance goal and the event being optimized for.
- Before recommending optimization for conversions it checks measurement: pixel + CAPI, 75% coverage, deduplication via event_id, EMQ, consents.
- It chooses lead form vs. web based on lead quality and CRM, not on cost per lead; for instant forms it proposes a quality filter.
- It does not propose value optimization until the account has 100 conversions with a value in 14 days.
- It puts hard limits (location, age, exclusions) into controls or into account settings, and leaves the rest as suggestions.
- It marks any hiring ad as SAC employment and warns the owner what will not work in targeting.
- It points out which changes trigger a new review and proposes them outside peak sales time.

## Common mistakes
- Traffic objective instead of Leads or Sales at a company that wants inquiries: the system looks for clickers, not customers.
- Pixel and CAPI without event_id: double counting of conversions and falsely low CPA.
- The suggestion "women 30-45" taken as hard targeting, the ad then goes beyond it.
- Hiring ad without SAC: rejection, repeatedly account restriction.
- Manually turning off placements based on cost per result in a single placement.
- Relying on automatic crops: text cut off in Reels and Stories.
- Generative enhancements left on without review in regulated industries or with promises in the text.
- Deleting a rejected ad instead of requesting a review.

## Sources
[1] How to choose an ad objective in Meta Ads Manager, Meta Business Help Center, no date, https://www.facebook.com/business/help/1438417719786914, accessed 2026-12-16
[2] How to troubleshoot a rejected ad, Meta Business Help Center, no date, https://www.facebook.com/business/help/1210227555661027, accessed 2026-12-16
[3] About Audience controls and Audience suggestions in Advantage+ audience, Meta Business Help Center, no date, https://www.facebook.com/business/help/938372127764391, accessed 2026-12-16
[4] How to choose a Special Ad Category, Meta Business Help Center, no date, https://www.facebook.com/business/help/298000447747885, accessed 2026-12-16
[5] About ads in review, Meta Business Help Center, no date, https://www.facebook.com/business/help/204798856225114, accessed 2026-12-16
[6] Special Ad Categories, Meta for Developers (Marketing API), no date (API v27.0), https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category, accessed 2026-12-16
[7] Best practices for Conversions API to help improve ad performance, Meta Business Help Center, no date, https://www.facebook.com/business/help/308855623839366, accessed 2026-12-16
[8] Handling Duplicate Pixel and Conversions API Events, Meta for Developers, no date, https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events, accessed 2026-12-16
[9] Meta Pixel Reference (standard events), Meta for Developers, no date, https://developers.facebook.com/docs/meta-pixel/reference, accessed 2026-12-16
[10] Best Practices: Conversions API, Meta for Developers, no date, https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices, accessed 2026-12-16
[11] Conversion Tracking (Meta Pixel), Meta for Developers, no date, https://developers.facebook.com/docs/meta-pixel/implementation/conversion-tracking, accessed 2026-12-16
[12] Requirements to use Maximize value of conversions, Meta Business Help Center, no date, https://www.facebook.com/business/help/571188993373447, accessed 2026-12-16
[13] How the Meta delivery system works using Advantage+ placements, Meta Business Help Center, no date, https://www.facebook.com/business/help/965529646866485, accessed 2026-12-16
[14] Best practices for aspect ratios in Meta ads, Meta Business Help Center, no date, https://www.facebook.com/business/help/103816146375741, accessed 2026-12-16
[15] About Advantage+ creative, Meta Business Help Center, no date, https://www.facebook.com/business/help/297506218282224, accessed 2026-12-16
[16] Get started with the flexible ad format, Meta for Developers, no date, https://developers.facebook.com/documentation/ads-commerce/marketing-api/flexible-ad-format, accessed 2026-12-16
[17] Frequency, Meta Business Help Center, no date, https://www.facebook.com/business/help/1546570362238584, accessed 2026-12-16
[18] Create a lead ad that optimizes for website and instant forms, Meta Business Help Center, no date, https://www.facebook.com/business/help/1438863853809586, accessed 2026-12-16
