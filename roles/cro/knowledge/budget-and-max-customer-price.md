# Budget and marginal customer cost
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[7]
Context: The CRO proposes to the owner where to put the next crown (Google, Meta, salesperson, retention). The average customer cost is misleading: the cost of the next customer decides on shifting the budget, not the average.

## Rules and procedures
### Diminishing returns from advertising
- Meridian (Google) models saturation with the Hill function: Hill(x) = 1 / (1 + (x/ec)^(-slope)). The parameter ec is the half-saturation point (at spend ec the effect is 50% of the maximum) [1].
- slope ≤ 1 gives a concave curve (each additional crown brings less), slope > 1 gives an S-shaped curve. Meridian's default assumption is a concave shape [1].
- The curve is estimated from spend the company actually had. Results outside this range (extrapolation) should be treated with caution [1].
- Meridian also accounts for the delayed effect (adstock): today's result is a weighted average of advertising over the last L periods [1].
- Robyn (Meta): saturation means that each additional unit of investment increases the response at a diminishing rate. It also uses the Hill function, alpha controls the shape of the curve, gamma the inflection point [3].
- Robyn calls marginal ROAS (the return on the next crown) the most important metric for budget allocation [3].
- Meta-analysis by Sethuraman, Tellis, Briesch (JMR 2011): 751 short-term and 402 long-term elasticities of brand advertising from 56 studies (1960-2008). Average short-term elasticity 0.12, long-term 0.24, and elasticity declines over time [4]. 🟡 Verified only from the abstract in a search engine listing, I did not open the publisher's page (403).
- Interpretation: an elasticity of 0.12 means that +10% advertising spend brings on average roughly +1.2% sales. It is B2C brand advertising, not performance search, and B2B studies are not included [4][product].
### Average vs. marginal customer cost
- ROI is the historical average of the channel, mROI is the return on the next crown. When mROI is significantly lower than ROI, the channel is saturating. Further money belongs in the channel with the highest mROI [2].
- The same for CAC: average CAC = spend / customers; marginal CAC = increase in spend / increase in customers [product].
- Example: 20,000 CZK → 40 new customers (average 500 CZK). 30,000 CZK → 50 customers: average 600 CZK, but the last 10 customers cost 1,000 CZK each. 1,000 CZK decides, not 600 CZK [product].
- Performance Planner (Google Ads) forecasts campaign results when budgets and settings change, can suggest "better performance for the same spend", and for campaigns outside the most efficient allocation it also suggests a budget of 0 [5].
- Planner refreshes daily from the last 7-10 days adjusted for seasonality. A campaign needs, among other things, at least 1 conversion and no bid strategy change in the last 7 days [5].
- Bid simulators show what clicks, costs and conversions a campaign would have had over the last 7 days with different bids, targets or budgets [6]. The CRO calculates marginal CAC from them itself: difference in costs / difference in conversions between two points [product]. The Google Ads help does not use the term "marginal cost" [5][6].
### CAC payback, margin and LTV
- Payback in months = CAC / monthly gross margin from one customer. LTV = margin per cleaning × number of cleanings during the time the customer stays [product].
- Cap: marginal CAC should not exceed ~1/3 of LTV and payback for households ~3 months, for business clients ~6 months [product].
- Retaining a customer tends to be 5-25× cheaper than acquiring a new one, the range depends on the industry and study [7]. That is why the budget is compared with retention too, not just among advertising channels [product].
### References to other handbooks
- Split between brand and performance (IPA, Binet and Field): Creative handbook.
- Verification of actual incremental effect (incrementality test, geo test, switching off a channel): Measurement handbook. Marginal numbers from platforms are an estimate, not proof [1][product].
- A budget over 50,000 CZK per month or its change by more than 30% is a big owner decision: the CRO presents the Success target (number, deadline) and the Stop-loss [product].

## How the CRO uses this
- Once a month it calculates average and marginal CAC for each channel (from the planner, simulators or from the last two budget changes) and compares them with the cap from LTV.
- It proposes moving money from the channel with the highest marginal CAC to the channel with the lowest, in steps of 10-20% and with a 2-week gap [product].
- Before increasing acquisition it checks operations capacity (handbook 01). Full calendar = no increase.
- For small budgets (under ~1 conversion per day) it does not take the planner as truth, but as a direction; its own data over 4+ weeks decide [product].
- Recommendation to the owner: amount, channel, expected marginal CAC, when and by what the change pays back.

## Common mistakes
- Increasing a channel because it has the lowest average CAC, even though it is saturated and the next customer costs double [2].
- Trusting the curve far beyond the spend the company ever had (extrapolation) [1].
- Evaluating a channel after a few days and overlooking the delayed effect of advertising [1].
- Changing the bid strategy and immediately reading the planner, which then does not support the campaign for 7 days [5].
- Comparing only advertising channels and forgetting that a crown into retention may have a higher return [7].
- Taking an elasticity of 0.12 as an estimate for your own search campaigns [4].

## Sources
[1] Google, Meridian: Media saturation and lagging, 2025, https://developers.google.com/meridian/docs/advanced-modeling/media-saturation-lagging, accessed 2026-12-17
[2] Google, Meridian: Incremental Outcome, ROI, mROI & Response Curves, 2025, https://developers.google.com/meridian/docs/post-modeling/roi-mroi-response-curves, accessed 2026-12-17
[3] Meta Open Source, Robyn: Features (saturation, budget allocator), 2024, https://facebookexperimental.github.io/Robyn/docs/features/, accessed 2026-12-17
[4] Sethuraman, R., Tellis, G. J., Briesch, R. A., How Well Does Advertising Work? Generalizations from Meta-Analysis of Brand Advertising Elasticities, Journal of Marketing Research 48(3), 2011, https://doi.org/10.1509/jmkr.48.3.457, accessed 2026-12-17 (abstract only from the listing, publisher page 403)
[5] Google Ads Help, About Performance Planner, 2026, https://support.google.com/google-ads/answer/9230124, accessed 2026-12-17
[6] Google Ads Help, About bid simulators, 2026, https://support.google.com/google-ads/answer/2470105, accessed 2026-12-17
[7] Gallo, A., The Value of Keeping the Right Customers, Harvard Business Review, 2014, https://hbr.org/2014/10/the-value-of-keeping-the-right-customers, accessed 2026-12-17
