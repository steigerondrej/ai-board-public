# Customer Value and CAC Payback
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[7]
Context: How much a customer is really worth to the company and how long it takes to earn back the money spent on acquiring them. For a small service company with regular customers (households without a fixed-term contract, business clients with annual contracts) and paid advertising. Models from peer-reviewed literature are taken as a procedure, not as ready-made numbers: we have no verified industry retention values or "right" LTV:CAC ratio for cleaning services.

## Rules and procedures
### Customer value is calculated from margin
- Customer value (CLV, LTV) is the present value of future profits from a customer over the length of their relationship with the company [5]; in the model by Gupta et al., the calculation uses margin per customer per period, not revenue [1].
- Margin = contribution margin: revenue excluding VAT − variable job costs (field labor, transport, supplies) [product]. LTV from revenue overstates the value by roughly the inverse of the contribution ratio, by more than three times at a 30% contribution (calculation [product]).
- Simple formula with constant retention r and discount i: LTV = m · r / (1 + i − r) [1]. The authors explicitly treat it as a simplification, since retention need not actually be constant [1].
- Converting retention to an "expected lifetime" and summing the margin over that period is a mistake: with a margin of 100 USD, retention of 80% and a discount of 12%, LTV comes to 250 USD, but over a "5-year lifetime" it is 360 USD, an overstatement of 44% [1].
- Example: a household, margin 720 CZK per month, monthly churn 8%, discount 1% per month. Margin / churn = 720 / 0.08 = 9,000 CZK; formula [1] gives 720 · 0.92 / 0.09 = 7,360 CZK (calculation [product]).
### Retention by cohort, not one average churn
- Retention in period t = the share of customers active at the end of t − 1 who are also active at the end of t; the share of survivors S(t) is the product of retentions, and the expected lifetime of the relationship is the area under S(t) [2].
- In a cohort (customers acquired in the same month), retention usually rises with age [3]. The explanation is mainly sorting within a heterogeneous group: those with a high probability of leaving leave early, and the more loyal ones stay [2][3].
- That is why one average churn misleads in both directions: (a) the remaining value of the existing base computed from one aggregate retention is systematically **undervalued**, by 38% in the authors' example, and by 12-41% in other cases [3]; (b) the aggregate churn of a base full of old loyal customers is lower than the churn of a new cohort, so the LTV of a new customer is **overstated** (calculation [product]).
- Extending the survivor curve beyond the end of the data by regression (linear, quadratic, exponential) fails: in the authors' example the survival error in year 12 was −81%, −30% and +92%, even though they fit well up to year 7 [2].
- The shifted-beta-geometric (sBG) probability model can be built in Excel and overstated survival in year 12 in the same example by only 4% and 2% [2].
### Contractual and non-contractual relationship
- Contractual (subscription, annual contract): the company sees the customer leaving, because they must cancel or not renew; it makes sense to talk about retention and churn [2][3]. Model: sBG [2][3].
- Non-contractual: the company does not see the departure, the customer simply stops ordering [3]. For future purchases, Pareto/NBD or the simpler BG/NBD is used, which can be estimated in Excel and gives very similar results [4].
- Business clients with annual contracts are a contractual relationship. Households without a fixed-term contract are in between: if they cancel, it is contractual; if they just stop ordering, it is non-contractual and "churn" must be defined by a rule (e.g. 60 days without a cleaning) [product].
### Discount, horizon and small cohorts
- The discount reflects the cost of capital; Gupta et al. used 12% per year [1]. For a small company, one chosen discount stated next to the result is enough [product].
- Horizon: calculate LTV over a fixed window of 12 or 24 months and give the infinite horizon only as a supplement, because data beyond the edge of the window has to be projected [2] [product]. In the example above, 24 months gives 7,783 CZK without a discount and 7,148 CZK with a discount (calculation [product]).
- Uncertainty of a proportion: error ± z · √(p(1 − p) / n), usable only when both n·p and n·(1 − p) are above 5 [7]. A cohort of 40 households with 70% retention after 3 months has a 95% interval of about ±14 percentage points (calculation [product]).
- Product rule: do not show a cohort under 30 customers separately, merge adjacent months and always state the interval [product].
### CAC, payback and the LTV:CAC ratio
- CAC per first purchase = advertising costs (and other direct acquisition costs) / number of first customers. CAC per regular customer = CAC per first purchase / share of first-time customers who move to regular cleaning [product]. Example: 1,500 CZK and conversion of 40% → 3,750 CZK (calculation [product]).
- CAC payback period = the number of months in which the cumulative margin of the survivors covers the CAC. At 720 CZK and churn of 8% it is 7 months; without any churn it would come to 5.2 months (calculation [product]).
- LTV:CAC ratio: venture capital rule of thumb takes 3 or more as a sign of a healthy business, has many variants, and LTV should be calculated from margin, by cohort and by segment [6]. For a small service company this is not a verified norm [product].
- Trap: LTV from revenue and an infinite horizon against CAC per first purchase gives 30,000 / 1,500 = 20 : 1 in the example; done honestly (margin, 24 months, CAC per regular customer) 7,783 / 3,750 = 2.1 : 1 (calculation [product]).
### Average across segments
- Determine LTV and CAC by customer segment, not from an average [6].
- Example: city A churn 5%, city B 12%, same number of customers. The average churn of 8.5% gives an LTV of 8,471 CZK, the average of the cities' LTVs is 10,200 CZK, and the spread of 14,400 versus 6,000 CZK disappears (calculation [product]).

## How Unit economics and pricing uses this
- LTV always from margin, over a 12 and 24 month window, with a discount and an uncertainty interval; households and business clients separately, cities separately [1][6][7] [product].
- It shows retention as a cohort table (month of acquisition × age), not one number; the projection beyond the end of the data is done with sBG, not a regression curve [2][3].
- It states CAC in two versions (per first purchase and per regular customer) and, with the payback, writes what conversion and churn it is based on [product].
- It gives the LTV:CAC ratio only with a breakdown of the inputs and a note that the threshold of 3 is an investors' rule of thumb, not a law [6].
- It takes the numbers from the data package, writes nothing; the owner decides on the advertising budget and prices.

## Common mistakes
- Calculating LTV from revenue (or from revenue with VAT) instead of from margin [1].
- Taking one average churn of the whole base for a new customer and thereby overstating their LTV [3] (calculation [product]).
- Valuing the existing base with one aggregate retention and undervaluing it [3].
- Converting retention to a "lifetime" and summing the margin without the probability of churn [1].
- Extending a regression survivor curve far beyond the data [2].
- Mixing up contractual and non-contractual relationships: for households without a contract, having no definition of churn [3][4] [product].
- Comparing LTV from an infinite horizon with CAC per first purchase [product].
- Taking a 3 : 1 ratio as a verified norm for a small company [6].
- Drawing conclusions from a cohort of 20 customers without an interval [7].
- Showing the average for both cities and overlooking that one of them does not pay off [6].

## Sources
[1] S. Gupta, D. R. Lehmann, J. A. Stuart, Valuing Customers, Journal of Marketing Research 41(1), 7–18, 2004 (předtisková verze, rovnice 2 a pozn. 3), https://business.columbia.edu/sites/default/files-efs/pubfiles/534/Valuing_Customers--JMR_2003.pdf, accessed 2026-12-17
[2] P. S. Fader, B. G. S. Hardie, How to Project Customer Retention, Journal of Interactive Marketing 21(1), 76–90, 2007 (čteno z pracovní verze 2006), https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Fader_hardie_jim_07.pdf, accessed 2026-12-17
[3] P. S. Fader, B. G. S. Hardie, Customer-Base Valuation in a Contractual Setting: The Perils of Ignoring Heterogeneity, Marketing Science 29(1), 85–93, 2010, https://www.brucehardie.com/papers/022/fader_hardie_mksc_10.pdf, accessed 2026-12-17
[4] P. S. Fader, B. G. S. Hardie, K. L. Lee, „Counting Your Customers“ the Easy Way: An Alternative to the Pareto/NBD Model, Marketing Science 24(2), 2005 (abstrakt), https://www.brucehardie.com/papers/018/, accessed 2026-12-17
[5] S. Gupta, D. Hanssens, B. Hardie a kol., Modeling Customer Lifetime Value, Journal of Service Research 9(2), 139–155, 2006, https://doi.org/10.1177/1094670506293810, accessed 2026-12-17 (full text unavailable, only the citation and the CLV definition from the abstract were verified)
[6] V. Taneja, M. Roberge (BCG), The One Ratio Every Subscription Business Needs to Know, 2017, https://www.bcg.com/publications/2017/corporate-development-one-ratio-subscription-business-needs-to-know, accessed 2026-12-17
[7] B. Illowsky, S. Dean (OpenStax, Rice University), Introductory Statistics 2e, 8.3 A Population Proportion, 2023, https://openstax.org/books/introductory-statistics-2e/pages/8-3-a-population-proportion, accessed 2026-12-17
