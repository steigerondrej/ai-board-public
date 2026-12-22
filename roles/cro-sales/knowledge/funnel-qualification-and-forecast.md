# Sales funnel, qualification and forecast
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[9]
Context: The role has to say how many clients we can realistically sign by the end of 2027 and which companies the single salesperson should spend time on. Without a clean funnel and a forecast built from our own data, the target of 40 clients is just a wish.

## Rules and procedures
### Funnel
- Stages for office cleaning: contact → qualified (need + decision maker) → site visit → offer sent → negotiation → signature. Each stage needs a clear entry criterion, otherwise the salesperson interprets the stages their own way and the probabilities lose meaning [3] 🟡 (detail from the article text via search engine, WebFetch returned only the intro) [product].
- According to a survey by Jordan and Kelly (62 B2B firms), firms with a formally defined sales process had 18% higher revenue growth, and 11% higher with at least 3 hours a month spent on pipeline review per salesperson [1] 🟡 (numbers from the summary, full text behind a paywall).
- Measure three things: conversion between each pair of stages, cycle time (days from qualification to signature) and the number of deals in each stage. Calculate conversion from closed deals (won and lost), not from open ones [product].
### Qualification
- BANT (Budget, Authority, Need, Timeframe) is an IBM framework: in IBM partner templates, a sales opportunity without a description of budget, decision maker, need and timeframe is rejected as incomplete [8] 🟡 (templates on public.dhe.ibm.com found but could not be opened; the claim that it dates to the 50s appears only in blogs, unverified).
- MEDDIC (Metrics, Economic buyer, Decision criteria, Decision process, Identify pain, Champion) originated around 1996 at PTC 🟡 (from general knowledge, unverified, the sources are only training vendors).
- For a small company four questions are enough: Does they have a real problem with their current cleaning, or a new office? Who signs (office manager or managing director (jednatel))? Do they have a budget at the level of our price list? When does their current contract end? Do not let a deal into the "qualified" stage without an answer on the decision maker and the timing [product].
### Weighted forecast
- Formula: forecast = Σ (annual contract value × stage probability). Stage probability = the share of deals that historically ended in a signature from that stage (not the salesperson's gut feeling) [3] 🟡.
- HBR points out that sales forecasts tend to be consistently too optimistic and that the cause is human behavior, not the algorithm [3]; under pressure to hit the target, "wishful thinking" grows [4].
- At Ed Wallace's seminars, all the CFOs raised their hands when asked whether they cut the sales forecast by 25% or more every month; reasons: unreliable history, incomplete data in the CRM [2].
- A forecast from the pipeline is reliable only when sales and marketing are aligned on definitions (what is a lead, what is a qualified deal) [5].
- A small number of deals = large variance. Example: 10 offers, each with a 30% chance → expected 3 signatures, standard deviation √(10 × 0.3 × 0.7) ≈ 1.4; with a probability of about 15% you sign 0 or 1 [9]. That is why you give the forecast as a range (pessimistic / medium / optimistic), not a single number [product].
### Zombie deals and deal size
- The longer a deal stays open, the lower the chance of signature; won deals close faster than lost ones [3] 🟡 (from the article text via search engine). Rule: a deal older than 2× the median cycle time with no next step in the calendar moves to "sleeping" and is removed from the forecast [product].
- Measure deal size by annual contract value (monthly fee × 12), not by a one-off job. With 34 clients it is good to know the median and the bottom and top quartile [product].
### Client churn
- Acquiring a new customer costs 5-25× more than keeping an existing one, depending on the study and industry; Reichheld (Bain) states that +5% retention raises profit by 25-95% [6] (consumer and B2B industries, number not verified for cleaning). It comes from the "Zero Defections" line of research [7].
- The target of 40 clients is a net figure: signatures needed = (40 − 34) + expected departures by the end of 2027. With 10% churn a year (3-4 clients), about 10 new signatures are needed, not 6 [product].

## How Sales and CRM uses this
- Every week it calculates the weighted forecast to the end of 2027 in three variants and compares it with the need of ~10 signatures (6 + replacement of departures).
- It recalculates stage probabilities quarterly from our own closed deals; while there are fewer than 20 of them, it writes "indicative" next to the number.
- For every new contact it suggests which of the four qualification questions is missing, and it does not promote a deal without a conversation with the decision maker.
- It watches for zombie deals: it gives the salesperson and the owner a list of "no next step over 2× the cycle median", and it deletes or moves nothing itself.
- It recommends targeting companies whose contract with a competitor is ending, and deal size based on the median annual value of existing clients.
- It tracks departures of existing clients separately: for the target of 40, every retained client is worth the same as a new signature.

## Common mistakes
- Stage probability based on the salesperson's feeling ("let's put this at 80%") instead of history.
- A single forecast number with ten deals; the variance is so large that it misleads.
- Leaving deals with no next step in the pipeline, inflating the forecast.
- Counting the target of 40 without departures, that is, planning 6 signatures instead of ~10.
- Qualifying based on the office manager's interest when the managing director (jednatel) signs.
- Measuring deal size by one-off jobs instead of annual contract value.

## Sources
[1] Jason Jordan, Robert Kelly, Companies with a Formal Sales Process Generate More Revenue, Harvard Business Review, 2015, https://hbr.org/2015/01/companies-with-a-formal-sales-process-generate-more-revenue, accessed 2026-12-17 (only the header opened, numbers from the summary)
[2] Ed Wallace, To Maximize Growth, Get Sales and Finance in Sync, Harvard Business Review, 2021, https://hbr.org/2021/03/to-maximize-growth-get-sales-and-finance-in-sync, accessed 2026-12-17
[3] Bob Suh, Sales Teams Aren't Great at Forecasting. Here's How to Fix That., Harvard Business Review, 2019, https://hbr.org/2019/03/sales-teams-arent-great-at-forecasting-heres-how-to-fix-that, accessed 2026-12-17 (paywall, intro opened)
[4] Lisa Earle McLeod, Elizabeth Lotardo, 3 Ways to Improve Sales Forecasts When the Future Is Unclear, Harvard Business Review, 2020, https://hbr.org/2020/09/3-ways-to-improve-sales-forecasts-when-the-future-is-unclear, accessed 2026-12-17 (paywall, intro opened)
[5] Lou Shipley, How to Make Your Sales Forecasts More Accurate, Harvard Business Review, 2019, https://hbr.org/2019/08/how-to-make-your-sales-forecasts-more-accurate, accessed 2026-12-17 (paywall, intro opened)
[6] Amy Gallo, The Value of Keeping the Right Customers, Harvard Business Review, 2014, https://hbr.org/2014/10/the-value-of-keeping-the-right-customers, accessed 2026-12-17
[7] Frederick F. Reichheld, W. Earl Sasser Jr., Zero Defections: Quality Comes to Services, Harvard Business Review, 1990, https://hbr.org/1990/09/zero-defections-quality-comes-to-services, accessed 2026-12-17 (only the intro opened)
[8] IBM, Budget Authority Need Timeframe (BANT) Criteria Template, IBM PartnerWorld, approx. 2009-2010, https://public.dhe.ibm.com/software/pwuploads/BANTTemplate.doc, found 2026-12-17, the page could not be opened 🟡
[9] Variance calculation: binomial distribution, own calculation (no external source)
