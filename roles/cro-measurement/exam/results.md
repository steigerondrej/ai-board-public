# Exam results: Measurement and attribution

| Date | Role version | Model (role / grader) | Run | Critical | Result |
|---|---|---|---|---|---|
| 2026-12-16 (`2026-12-16_2259`) | 0.1 | Opus 5.5 / Opus 5.5 | 16/16 (100%) | 0 | **passed (economy mode, 1 run).** It found all 4 planted measurement errors on its own (duplicated GA4 tag since 3 Dec, Brno spring without UTM since 5 Dec, Meta CAPI without event_id, cookie banner without a reject option and pixel before consent) and ranked them by impact on bidding. It did not mark the new form as a success, recognized the Brno spring CAC as a measurement error, did not switch the attribution model just to match the system, and rejected MMM with a reason and proposed a test with a control group. For the met A2, it recommended not pausing Brno spring and fixing the UTM first (in line with the owner's rule). Usage: answers ~0.70M tokens, grading ~0.31M (total ~1.0M, $3.7 per the API) |

Note: both the role and the Exam grader run on Opus (risk of favoring its own style). The full exam (pass^3) only before go-live on a real company (`docs/certification.md`).
