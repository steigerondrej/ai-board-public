# Supplier selection and evaluation
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[8]
Context: A company with a turnover of 38M CZK has no purchasing department, so suppliers are chosen at random. The role needs a simple procedure to sort suppliers, compare them, and know when to negotiate with them.

## Rules and procedures
### Sorting suppliers (Kraljic)
- Peter Kraljic (McKinsey) argues in HBR 1983 that purchasing must turn into supply management, because stable conditions are threatened by raw material shortages, politics, competition, and fast technological change [1].
- 🟡 from general knowledge, unverified (hbr.org only has the intro of the article): the matrix has two axes, profit impact and supply risk, and four quadrants: strategic (high impact, high risk), leverage (high impact, low risk), bottleneck (low impact, high risk), routine (low impact, low risk) [1].
- ENISA lists "poor provider selection" (V46) and "lack of a backup supplier" (V47) among the vulnerabilities that lead to supplier dependence [5].
### Total cost of ownership (TCO)
- According to Ellram (1995), TCO is a method that looks beyond the purchase price and also counts other costs tied to the purchase; the study is based on case studies of 11 firms and divides TCO models into monetary and value-based, for both selecting and ongoing evaluation of a supplier [2].
- For SaaS, TCO also includes switching costs: under the Data Act, a cloud provider may charge only the costs directly tied to the switch until 11 Jan 2027, and nothing from 12 Jan 2027 [6][7].
### Evaluating a supplier
- Weighted evaluation: price 35%, quality 25%, reliability 25%, service 15%, each criterion scored 1-5 points, evaluate once a year and after every major incident [product].
- For SaaS, "reliability" is measurable: large providers guarantee monthly availability (e.g. Google Compute Engine ≥ 99.9% for a single instance) and if they miss it they return a credit of 10-100% of the monthly payment [8].
- Comparing offers: for purchases over 100k CZK a year, at least 3 offers with the same brief (quantity, service, contract length) [product].
### Negotiation (BATNA)
- BATNA (Best Alternative to a Negotiated Agreement) was introduced by Fisher, Ury, and Patton in the book Getting to Yes; it is what you do if no deal is reached, and it determines your negotiating power and the moment to walk away [3].
- PON recommends looking for real, not hypothetical, alternatives, comparing them on the same basis (a price can hide differences in scope and exceptions), not trusting the other side's advice, and reviewing the BATNA continuously [3].
### When a supplier raises prices
- A contract for an indefinite period with repeated performance can be terminated at the end of a calendar quarter with at least 3 months' notice, unless the parties agreed otherwise (§ 1999 of the Civil Code, OZ) [4].
- A unilateral change of business terms is valid only if the contract set in advance how the change is announced and gave the other party the right to reject the change and terminate with a period long enough to find another supplier (§ 1752 OZ) [4].
- Between businesses, the parties may agree on rights differently from the law, unless the law expressly forbids it (§ 1 para. 2 OZ) [4]; protection of the weaker party in standard-form contracts (§ 1800) applies only to a limited extent between businesses (§ 1801) [4].
- Procedure: 1) find the price clause and the notice period in the contract, 2) calculate the impact of the increase over 12 months, 3) have 2 alternatives with a price, 4) estimate switching costs (people's time, data migration, training) [product].

## How Suppliers and partners uses this
- Once a year it places 6 suppliers in the matrix: the booking system and the insurer typically strategic, cleaning supplies leverage, the SMS gateway a bottleneck (cheap, but without it reminders to clients don't go out), the payroll accountant depending on how easily they can be replaced [product].
- For cleaning supplies (leverage items), it requests 3 offers once a year for the same basket of goods and compares TCO including transport, minimum order, and consumption per job, not just the unit price [2][product].
- Before every negotiation it writes one sentence "our BATNA is..." with a concrete alternative and price; without it, it does not recommend pushing for a discount [3].
- When a price increase is announced, within 5 working days it sends the COO: the impact in CZK per year, the notice period under the contract, 2 alternatives, and switching costs. The decision and signature are left to the COO, the legal interpretation of the contract to the lawyer [4][product].
- For SaaS (booking, SMS) it tracks monthly availability and incidents and records them in the reliability evaluation [8].
- For car leasing it compares the total monthly price including service, tires, and insurance, and the cost of early termination, not just the installment [2][product].

## Common mistakes
- Comparing only the price per piece and ignoring transport, waste, training, and switching costs [2].
- Negotiating without a prepared alternative, so the supplier can tell that walking away is not a threat [3].
- Confusing spend volume with profit impact; a cheap SMS gateway can stop operations more than expensive supplies [product].
- Finding out the notice period only after the price increase, when it is already too late for the quarterly deadline (§ 1999) [4].
- Having a single supplier for a critical service with no backup (ENISA V47) [5].
- Accepting a change of business terms silently, even though the contract gives the right to reject it and terminate (§ 1752) [4].

## Sources
[1] Kraljic, P., Purchasing Must Become Supply Management, Harvard Business Review, 1983, https://hbr.org/1983/09/purchasing-must-become-supply-management, accessed 2026-12-17
[2] Ellram, L. M., Total cost of ownership: an analysis approach for purchasing, International Journal of Physical Distribution & Logistics Management 25(8), 4–23, 1995, https://www.emerald.com/insight/content/doi/10.1108/09600039510099928/full/html, accessed 2026-12-17
[3] Program on Negotiation, Harvard Law School, BATNA: Translate Your BATNA to the Current Deal, https://www.pon.harvard.edu/daily/batna/translate-your-batna-to-the-current-deal/, accessed 2026-12-17
[4] Zákon č. 89/2012 Sb., občanský zákoník, § 1, 1752, 1800, 1801, 1999, https://www.zakonyprolidi.cz/cs/2012-89, accessed 2026-12-17
[5] ENISA, Cloud Computing: Benefits, risks and recommendations for information security, 2009, https://www.enisa.europa.eu/publications/cloud-computing-risk-assessment, accessed 2026-12-17
[6] Evropská komise, Data Act explained, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, accessed 2026-12-17
[7] Bundesnetzagentur, Data processing services and provider switching (Data Act), https://www.bundesnetzagentur.de/EN/Areas/Digitalisation/DataAct/background/3-provider/artikel.html, accessed 2026-12-17
[8] Google Cloud, Compute Engine Service Level Agreement, https://cloud.google.com/compute/sla, accessed 2026-12-17
