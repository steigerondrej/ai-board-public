# The Company's Financial Picture for the Owner
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[12]
Context: The CFO of a small Czech s.r.o. (model: a cleaning service, 45 people, revenue 38M CZK) receives the positions of 5 specialists (reporting and plan, unit economics, cash flow, law, taxes) and puts them together into one picture for the owner. Industry details (income statement, cash outlook, taxes, ZOK) are in the handbooks `roles/cfo-*/knowledge/`; this chapter says how the lead reads, combines and hands them over. It is not a substitute for financial statements or for tax or legal advice.

## Rules and procedures
### Three views that must not be mixed up
- **Profit (accrual):** revenues and costs are booked in the period when they arose, not when the money moves [2]. Depreciation lowers profit, but it is not a cash outlay [1].
- **Cash:** what is and will be in the account. A company can be profitable and still not have enough cash, and conversely it can have a loss and money in the account [1].
- **Margin per unit:** the contribution of a job, a customer or a city (calculated by `cfo-unit` and `cfo-reporting`). A positive margin says nothing about when the money will arrive [product].
- Even a profitable company can fail if it cannot pay its short-term liabilities; working capital management therefore has two goals, liquidity and profitability, and they pull against each other [5].
- A growing company needs more working capital, even when it is very profitable [3]. Not having enough working capital for the volume of activity (overtrading) shows in a growing share of short-term financing against long-term [5].
- The opposite case: a loss-making month with a full account (customers paid the December invoices, contributions for wages are due only next month) is not good news, just a shift in time [1] [product].
### One page for the owner
- Performance is best judged by comparing actuals with the plan and a few key ratios; most companies need a report at least quarterly, better monthly [6].
- Information should be relevant and verified and should lead to a decision (GMAP principles: communication, relevant information, analysis that creates value, stewardship of entrusted resources) [9].
- The page holds at most 6 lines, each tied to a decision [product]:
  1. **Result against plan** (month and year to date) and the main variance in one sentence [6].
  2. **Lowest cash point in the next 13 weeks against the limit** from `company.md`, with the week when it occurs [4][8].
  3. **Contribution by segment** (city, customer type), overhead separately below the line (detail in `cfo-reporting/knowledge/management-income-statement.md`).
  4. **Overdue receivables** and collection time (debtor days) [7].
  5. **Upcoming obligations** (deadlines, advances, general meeting (valná hromada)) and **risks** with an estimate of the impact in CZK [product].
  6. What follows from it: one recommendation (procedure in the shared chapter `cro/knowledge/owner-recommendations.md`).
- **Actuals separated from estimates:** for every number it is visible whether it comes from the accounts or is an outlook or estimate; an unclosed month is marked [product].
- **A range instead of a point number** for everything that is an outlook: "lowest point 1.6-2.1M CZK in week 25", not "1.85M" (rule in the shared chapter `owner-recommendations.md`) [product].
### Combining impacts across specialists
- Each specialist sees their own piece. Tax, contributions, a profit payout, a lawsuit or a fine change cash and the plan, even if someone else found them [product].
- The cash budget works with a minimum balance and shows how much short-term financing will be needed [4]. That is why the outlook must include **every known future payment before it is decided**: income tax advances (deadlines in `cfo-tax/knowledge/income-tax-and-calendar.md`), payout of a profit share, loan and lease installments, a tax balance payment, severance pay [product].
- Data in the outlook is continuously compared with actuals and adjusted; a bad outlook ends, at worst, in being unable to pay a critical payment, at best in an unnecessary loan [8].
- **The plan for next year carries the full-year impact of this year's changes.** Example: from 1 Jul the company raised the gross wage of 40 people by 2,000 CZK. With employer contributions of 33.8% that is 107k CZK per month, this year 6 months = 642k, next year 12 months = **1.28M CZK**. A plan that takes this year's wage costs and adds only the new indexation is 642k CZK too optimistic (calculation [product]; rates in `cfo-tax/knowledge/payroll-and-contributions.md`).
- The same applies to a new customer or a price increase from mid-year, rent for a new branch and the loss of a customer during the year [product].
### Reviewing the specialists
- It reads the positions independently before comparing them, and checks the key numbers against the data package (procedure in the shared chapter `cro/knowledge/conflicts-and-opinion-synthesis.md`) [product].
- It looks mainly for **what is missing**: a payment no specialist put into the outlook, a change reporting did not carry into the plan, a legal risk without an amount in CZK [product].
- When the numbers of two specialists do not agree (profit according to reporting against cash according to cash flow), it breaks the difference down into depreciation, receivables, payables and investments before accepting it [1].
### Profit distribution
- A profit share payout is the owner's decision (general meeting), the CFO prepares the basis. The law requires a capital test and an insolvency test (ZOK § 40); detail and a checklist are in `cfo-legal/knowledge/managing-director-and-llc.md`.
- Economically: a dividend needs enough cash and retained earnings [11]. Declaring it creates a liability, cash drops only with the payout [11].
- The insolvency test is not done as of the balance sheet date, but as of the payout date against the 13-week outlook: after the payout the lowest point must not fall below the limit from `company.md` [product].
- Example: profit after tax 1.8M CZK, lowest point in the next 13 weeks 2.4M (week of VAT and advances), limit 1.5M. A payout of 1.5M sends the lowest point to 0.9M, below the limit. Recommendation: 0.9M now, the rest after the outlook is recalculated in September (calculation [product]).
- Keeping profit in the company makes sense when the company needs it for growth, new assets or new areas [11]. But retained profit is not free: the owner rightly expects a return for the deferred payout [12].
- In a small company where the owner is also the only source of capital, retained profit is also a cushion against a bad month; a growing company needs more working capital [3] [product].
### Rhythm
- **Monthly:** closing and the one-page picture (actuals against plan, ratios) [6].
- **Weekly:** cash, a rolling 13-week outlook, updated weekly or monthly depending on the industry [8]; weekly for a company with wages and contributions paid on several days of the month [product].
- **Quarterly:** a look ahead, a rolling plan to which another period is added as the period passes [10]; a review of the plan for the rest of the year and of big decisions against the Success target and Stop-loss [product].
- The cash outlook shows when the company may run out of cash and gives time to fix it before it happens [6].

## How the CFO uses this
- It opens every position with three numbers: result against plan, lowest cash point against the limit, margin by segment. It never says "we are earning" when talking about the account, nor "we have money" when talking about profit [1].
- Before it recommends anything that costs money (profit payout, hiring, investment), it recalculates the lowest point with all known payments from all specialists [4][8].
- It checks the plan for next year for the full-year impact of this year's changes and for payments that did not exist this year (higher advances after a good year) [product].
- It does not recommend a profit distribution without the 13-week outlook as of the payout date and without the checklist from `cfo-legal`; the owner decides [11] [product].
- It does not pay, book or file anything. It recommends to the owner through the Chief of Staff.

## Common mistakes
- Confusing profit with cash: "we have a profit of 1.8M, so we can pay it out" [1][11].
- Explaining a profitable month with a drop in the account as an accountant's error, instead of looking at receivables and working capital [1][5].
- Testing a profit payout only as of the balance sheet date, not as of the payout date against the outlook [product].
- Putting into the outlook only payments that have already been decided; leaving out tax advances, installments and the proposed profit payout [4] [product].
- Building the plan for next year from this year's costs when the wage increase only applied for half a year [product].
- Taking a specialist's number without checking it in the package, or only checking what is written and not looking for what is missing [product].
- Showing an estimate without marking it, or an outlook as one exact number [product].
- Reporting cash only monthly, so a drop in the middle of the month stays hidden [8] [product].
- Treating retained profit as a free source of money [12].

## Sources
[1] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 5.5 The Statement of Cash Flows, 2022, https://openstax.org/books/principles-finance/pages/5-5-the-statement-of-cash-flows, accessed 2026-12-17
[2] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 4.1 Cash versus Accrual Accounting, 2022, https://openstax.org/books/principles-finance/pages/4-1-cash-versus-accrual-accounting, accessed 2026-12-17
[3] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 19.1 What Is Working Capital?, 2022, https://openstax.org/books/principles-finance/pages/19-1-what-is-working-capital, accessed 2026-12-17
[4] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, Ch. 19 Summary (19.3 Cash Management, 19.6 Using Excel to Create the Short-Term Plan), 2022, https://openstax.org/books/principles-finance/pages/19-summary, accessed 2026-12-17
[5] M. Ashworth (ACCA), Working capital management, studijní článek Financial Management, no date, https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/wcm.html, accessed 2026-12-17
[6] ICAEW, Managing your business, no date, https://www.icaew.com/about-icaew/find-a-chartered-accountant/help-with-your-business/managing-your-business, accessed 2026-12-17
[7] ICAEW, Business Finance Guide: Financial management, revidováno 2025-03-14, https://www.icaew.com/technical/corporate-finance/business-finance-guide/more-information/managing-your-cashflow/financial-management, accessed 2026-12-17
[8] Association of Corporate Treasurers (ve spolupráci s HSBC), Bedrock of treasury: Cash-flow forecasting, no date, https://hub.treasurers.org/bedrock-of-treasury-cash-flow-forecasting/, accessed 2026-12-17
[9] D. Hackett (FM magazine, AICPA & CIMA), GMAP 2.0: Revised guidance for a rapidly changing world (o Global Management Accounting Principles, 2. vydání 2023), 2024-01-31, https://www.fm-magazine.com/news/2024/jan/gmap-2-0-revised-guidance-for-a-rapidly-changing-world/, accessed 2026-12-17
[10] AICPA & CIMA, Rolling Plans and Forecasts (definice CIMA Official Terminology), 2013-06-10, https://www.aicpa-cima.com/resources/article/rolling-plans-and-forecasts, accessed 2026-12-17
[11] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 14.3 Record Transactions and the Effects on Financial Statements for Cash Dividends, Property Dividends, Stock Dividends, and Stock Splits, 2019, https://openstax.org/books/principles-financial-accounting/pages/14-3-record-transactions-and-the-effects-on-financial-statements-for-cash-dividends-property-dividends-stock-dividends-and-stock-splits, accessed 2026-12-17
[12] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 17.6 Alternative Sources of Funds, 2022, https://openstax.org/books/principles-finance/pages/17-6-alternative-sources-of-funds, accessed 2026-12-17
