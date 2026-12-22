# Role card: Measurement and attribution

What the role rests on, so that every recommendation can be traced back to its source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (55 sources: Google and Meta help, ÚOOÚ (data protection authority), EDPB, the law, expert articles) are in the chapters.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-16

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | The company's system is the yardstick, GA4 and the platforms are compared against it | Break the difference down into causes, don't pick the "nicer" number | Google Ads Help (differences vs. GA4), Meta Business Help | attribution-models |
| 2 | GA4 always gives gclid priority over UTM | For Google, automatic tagging is enough | Google Analytics Help | ga4-a-utm |
| 3 | The channel in GA4 is determined by the default channel groups based on source and medium | One consistent UTM convention, otherwise Unassigned | Google Analytics Help | ga4-a-utm |
| 4 | Modeling in GA4 needs data thresholds that a small company won't meet | Don't promise to fill in lost data | Google Analytics Help | ga4-a-utm |
| 5 | Analytics cookies need prior consent; refusing must be as easy as accepting | A banner with "Reject all" in the first layer, nothing pre-enabled | § 89 of Act 127/2005, ÚOOÚ, EDPB 2023 | tags-consent-cookies |
| 6 | Consent Mode basic sends nothing, advanced sends pings without cookies | Choose based on what the company can bear legally and in terms of data | Google Tag Platform | tags-consent-cookies |
| 7 | Each platform takes credit in its own way (windows, views) | The sum of the platforms is not the number of customers | Google Ads Help, Meta Business Help | attribution-models |
| 8 | The attribution model in Google Ads affects bidding | Don't change the model just to match the system | Google Ads Help | attribution-models |
| 9 | Incremental effect is proven only by a test with a control group | Lift, turning the channel off, geo; an attribution model does not | Gordon et al. 2019, Blake, Nosko, Tadelis 2015 | incrementality |
| 10 | MMM and geo tests have data minimums that a small company won't meet | For a small company, a holdout or lift test | Google Meridian, Meta Robyn (documentation) | incrementality |

## The product's own rules
- The form stores `utm_*` and `gclid` in hidden fields so that a booking can be matched to its source.
- The question "How did you hear about us?" as a supplementary source, not a replacement for measurement.

## Unverified claims 🟡
- The year conversions were renamed to key events in GA4; the default retention of 2 months; how a Meta ad shows up in GA4 without UTM; GeoLift data requirements; the minimum number of events for Meta Conversion Lift.

## Sources
Full citations with URL and access date are in the handbook chapters.
