# Tracked metrics

| Metric | Definition | Source | How often | Normal band | Alert at | Act at | Watched by role |
|---|---|---|---|---|---|---|---|
| Household orders | new household orders by order date, including later cancellations | booking system | daily | 70-110 (January 50-80) | outside the band for 3 days | | CRO |
| CAC Meta | Meta spend / first cleanings from Meta (booking system, by order date) | Meta + booking system | daily | 600-900 CZK | above 900 CZK for 2 days | above 1,350 CZK (150%) for 3 days → action A2 | CRO ads |
| CAC Google | Google spend / first cleanings from Google (booking system, by order date) | Ads + booking system | daily | 650-900 CZK | above 900 CZK for 2 days | | CRO ads |
| Cancellations on our side | jobs with status cancelled_company / all jobs (households and businesses) by cleaning date | booking system | daily | 0-2% | above 2% | above 4% → action A3 | COO |
| Customer rating | average of all ratings (stars) over 7 days by cleaning date | booking system | daily | 4.6-5.0 | below 4.5 | | COO |
| Regular household churn | cancelled regular / all regular per month | booking system | weekly | 3-6% | above 6% | | CRO retention |
| Cash | account balance | Fio | weekly | above 2M CZK | below 2M CZK | below 1.5M CZK | CFO cash |
| Overdue receivables | unpaid invoices more than 15 days past due, in CZK | Fakturoid | weekly | up to 150k CZK | above 150k CZK | | CFO |
