# Churn and Cohorts: How to Measure How Many Regular Households We Lose
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[8]
Context: Without precisely measured churn, you can't say whether retention is improving or how much keeping a customer may cost. With 1,900 subscription households without a contract, every tenth of a percent per month shows up in revenue.

## Rules and procedures
### Monthly and annual churn
- Retention (the share of customers who stayed) is the basic measure of every subscription or contract business [1].
- Monthly churn = number of households that cancelled during the month / number of active households on the 1st day of the month. New customers from that month are counted neither in the denominator nor in the numerator [product].
- Annual churn ≠ 12 × monthly. The formula is annual = 1 − (1 − m)^12 (calculation): at m = 2% it is 21.5% (not 24%), at 3% it is 30.6% (not 36%), at 5% it is 46.0% (not 60%).
- A pause (vacation, illness) is not churn. Track it separately and count churn only after the pause expires without renewal, otherwise summer and Christmas artificially inflate the numbers [product].
### Cohorts: why the average lies
- A cohort = households that started in the same month. The retention curve shows what % of the cohort is active after 1, 2, 3... months [1].
- Cohort retention grows over time even if no customer becomes more loyal: those with a high tendency to leave drop out early and the more stable ones remain. Fader and Hardie call this the sorting effect in a heterogeneous population [1].
- The shifted-beta-geometric (sBG) model describes this: each customer has a constant churn probability, but it differs between customers (beta distribution). It can be calculated in Excel [2] and in the paper, on 7 years of data, it predicted retention accurately up to year 12 [1].
- Ordinary curve fitting by regression (linear, exponential) gives poor forecasts for the future [1], [2].
- Newer work: rising cohort retention can't automatically be read as "customers getting stronger with us"; the individual tendency to churn probably doesn't decline, as is generally assumed [3].
- Consequence: the company's overall monthly churn is a mix of old (stable) and new (risky) cohorts. When hiring of new customers grows, overall churn rises even if the service didn't get worse. So always compare cohort with cohort at the same month of life [1] (application to us: [product]).
### Voluntary and involuntary churn
- Voluntary: the customer cancels on their own. Involuntary: the service ends because a payment failed (expired card, lack of money) or the customer is moving outside Prague and Brno. Track them separately, each has a different fix (reminder process and new card vs. work on the service) [product].
- The share of failed payments in churn for subscriptions 🟡 from general knowledge, unverified: tends to be not negligible; calculate it from your own data, don't take other people's numbers.
### Small samples: when a change is just noise
- Interval for a proportion (normal approximation): p ± 1.96 × √(p(1 − p)/n) [4]. With a small number of cancellations, the Wilson interval is better, as it doesn't give a negative lower bound [4].
- Example (calculation): 9 cancellations out of 300 households in Brno = 3%, 95% interval (Wilson) roughly 1.6-5.6%. The whole company 57 out of 1,900 = 3%, interval 2.3-3.9%.
- Brno's 4% out of 300 households (interval roughly 2.3-6.9%, calculation) therefore may not be statistically distinguishable from Prague's 3%. Don't draw a conclusion from one month for a group under roughly 500 households, better to add up 3 months [product].
### CLV / LTV
- Customer value = the expected sum of future discounted profits from them [6].
- Gupta and Lehmann showed that CLV can be estimated with a simple formula from publicly available data [5]. The specific form m × r / (1 + i − r) (m margin, r retention, i discount; constant margin and retention, infinite horizon) 🟡 from general knowledge, not verified in the full text.
- For a quick estimate at our company: LTV ≈ gross margin per month / monthly churn (no discount). Example: 600 CZK margin, 3% churn → roughly 20,000 CZK [product].
- Limitation: Fader and Hardie consider the textbook formula with constant retention of little practical use [7] and warn that average lifetime ≠ 1 / churn rate [8]. With rising cohort retention [1], a single average churn rate distorts the value (calculation from [1]).
- Sensitivity: a 1% improvement in retention raised company value in their data by about 5%, a 1% improvement in margin by about 1%, a 1% cheaper acquisition by about 0.1% [6].

## How Retention and care uses this
- Each month it calculates churn separately for Prague and Brno, weekly and 14-day frequency, voluntary and involuntary, and always adds the number of customers and the interval to the figure.
- It maintains a cohort table by start month; it warns only when a new cohort is worse than the previous one at the same month of life, not when the overall average moves.
- It tracks the first 2-3 months of each cohort separately, because that's where the most people leave [1]; that's where it makes sense to look for a mistake in acquisition or first cleanings [product].
- It states LTV only when it has a margin per household confirmed by the company; otherwise it writes "LTV can't be calculated, margin missing" and doesn't continue.
- It reports pauses and seasonality (summer, Christmas) separately so they aren't mistaken for permanent churn.

## Common mistakes
- Multiplying monthly churn by twelve and scaring with the annual number (36% instead of 30.6%).
- Declaring a deterioration or the success of a campaign from a 1 percentage point difference across a few hundred households.
- Reading overall churn without cohorts: after an acquisition campaign the company looks worse even though the service didn't change.
- Calculating LTV with an invented margin or with churn from a single month and then deriving from it how much retention may cost.
- Mixing a pause, a move and a failed payment with voluntary cancellation.

## Sources
[1] Peter S. Fader, Bruce G. S. Hardie, How to Project Customer Retention, Journal of Interactive Marketing 21(1), 76–90, 2007, https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Fader_hardie_jim_07.pdf, accessed 2026-12-17 (full text)
[2] Peter S. Fader, Bruce G. S. Hardie, How to Project Customer Retention (stránka článku a pracovní verze 2006), brucehardie.com, 2006, https://www.brucehardie.com/papers/021/, accessed 2026-12-17
[3] Fader, Hardie, Liu, Davin, Steenburgh, "How to Project Customer Retention" Revisited: The Role of Duration Dependence, Journal of Interactive Marketing 43, 1–16, 2018, https://brucehardie.com/papers/037, accessed 2026-12-17 (abstract)
[4] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (proportion), NIST, https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, accessed 2026-12-17
[5] Sunil Gupta, Donald R. Lehmann, Customers as Assets, Journal of Interactive Marketing 17(1), 9–24, 2003, https://doi.org/10.1002/dir.10045, accessed 2026-12-17 (abstract only via OpenAlex, paywall)
[6] Sunil Gupta, Donald R. Lehmann, Jennifer Ames Stuart, Valuing Customers, Journal of Marketing Research 41(1), 7–18, 2004, https://doi.org/10.1509/jmkr.41.1.7.25084, accessed 2026-12-17 (abstract only via OpenAlex, paywall)
[7] Peter S. Fader, Bruce G. S. Hardie, What's Wrong With This CLV Formula?, brucehardie.com, 2014, https://www.brucehardie.com/notes/033/, accessed 2026-12-17 (1st page read)
[8] Average Lifetime ≠ 1/Churn Rate (poznámka, autoři v náhledu neuvedeni), brucehardie.com, 2026, https://www.brucehardie.com/notes/049/, accessed 2026-12-17 (annotation only)
