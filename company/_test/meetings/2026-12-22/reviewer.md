# Reviewer · meeting 22 Dec 2026

## cro
VERDICT: returned

FINDINGS:
1 · "That is roughly +30 to 37 per week" and "the money is in the ads budget". The upper value 37 comes from 74 − 37. The lower bound 30 is not derived anywhere. The sentence about money has no source: returning the form costs no ads budget. Further, "+4,500 CZK per week" comes from +20k monthly as 20,000 × 12 / 52 = 4,615 CZK. Marginal CAC "670-1,500 CZK": the lower value is 4,000 / 6 = 667. The upper 1,500 CZK cannot be derived from the stated figure (+4,000 CZK → +6). → To the role: derive or strike "30" and "the money is in the ads budget", round 4,500 to the correct value or write "about", state the source of the upper bound 1,500 CZK or drop it.
5 · Lever of the week (returning the form on mobile): it is not said who approves it and by when the web developer does it. The Stop-loss measures the week 11-17 Jan, but the deployment date is missing. The lever is also missing from the section "For the owner to decide". The same applies to "verify that 420 CZK/h is really charged": who verifies it is missing. → To the role: add "who, by when, who approves" to the lever. Also put the lever among the owner's decisions or write that the Chief of Staff approves it. For the price check, name a person.
Passed: 2, 3, 4, 6.
- Check 1: the other numbers are verified. They are 6.4% and 3.2% (66/1,030, 37/1,160), 19.8%, 775 and 670 CZK, 1,108 vs 1,111 (−0.27%), +7.16%, 143k CZK (1,646 × 2.9 h × 30 CZK), 229k CZK, −100k CZK per week (72% of 360k), A1 52%, A3 11 jobs and the weekdays.
- Check 3: the role withdraws Ostrava and does not reopen the decision of 1 Oct.
- Check 6: the 30-line cap is met, the position has 27 non-empty lines above the line.

OUTPUT:
Original CRO position unchanged (`company/_test/meetings/2026-12-22/position-cro.md`). The role got findings 1 and 5 for one fix.

## coo
VERDICT: returned

FINDINGS:
1 · "According to the KPIs it is a signal, the upper bound is about 4.2%" · The number 4.2% is not in the brief, in `data.md`, in `metrics.md` or in the coo-kpi material. Coo-kpi says only "Brno is a real signal" (old definition, about 8%). 4.2% appears here under the heading "Brno cancellations", but it is not calculated that way anywhere. · The role states the source or the calculation, marks the number as an estimate, or strikes it.
1 · I recalculated the rest of the numbers and they match. They are 11/198 = 5.56%, 6/433 = 1.39%, 17/631 = 2.69%, 7+4 = 11 SMS, 1,981−120−170 = 1,691, 9 Jan + 8 weeks = 6 Mar, 300−286 = 14 h. The weekdays also match: 19 Dec is a Saturday, 9 Jan 2027 a Saturday, 4-7 Jan are 4 working days. The number 12,500 CZK is marked "unverified".
5 · Several steps have no owner or deadline. They are "Ad today", "order the export and test environment today", "file right away" (ÚOOÚ (data protection authority) and the notice to 640 customers), "Verify in the SMS log", "for D11 pay the contributions with the accountant", "The Data analyst must verify price_czk", "add to the connection backlog" and "Cancel Dropbox once verified…". · The role adds who does it and by when for each. According to `role.md` the COO assigns tasks to no one, so make it a proposal with a named owner (Jana, Klára, CFO, data analyst, Tomáš).
6 · The length is 37 non-empty lines above the line, the cap is 30. Striking repetitions will not make it fit. Only the Brno 5.56% / 4.41 figure and 85k CZK repeat, which is 2 lines. Another 5 lines would already be an intervention in the content. · The role shortens it itself. Candidates are the paragraph "Conflicts" (price increase, Ostrava, 60k) and the details of point 2 Planio. The reservations, the risks and the Success target and Stop-loss cannot be struck.
Passed: 2, 3, 4. The mandate holds, because the big things go to the owner. The price increase and Ostrava are in line with `decisions.md`. Sources are stated. The Success target and Stop-loss for both Brno and Planio have numbers and dates.

OUTPUT:
Original position unchanged, see `company/_test/meetings/2026-12-22/position-coo.md`. After fixing findings 1, 5 and 6 the role sends it again.

## cfo
VERDICT: returned

FINDINGS:
1 · The lowest point cannot be reproduced. The position says "Google +80k CZK by end of February" and "about 1.49M CZK". But in the section Money for Q1 it recommends Google only "in January 20k CZK, another 20k CZK from 1 Feb", so 40 to 60k CZK by end of February. With 40k it comes to 1.48 + 0.229 − 0.095 − 0.040 − 0.042 − 0.004 = 1.528M CZK, so over the limit. With 60k it comes to 1.508M CZK, also over the limit. The role must make the Google amount the same in the recalculation and in the recommendation and recalculate the point. · Fix: the recalculation and the conclusion.
1 · "1.49M CZK, so exactly at the limit of 1.5M CZK". 1.49 is below the limit of 1.5, not "exactly at it". The conclusion must say whether the point is below the limit or over it. · Fix the wording according to the recalculation.
1 · "The difference of 14 households is about 4.6k CZK of margin per month". Recalculation: 14 × 2.9 h × 115 CZK = 4,669 CZK, so about 4.7k CZK (Unit: 2.9 h per regular household). · Fix the number.
2 · The owner's setup says for tasks to people "only a proposal to the queue". The position, however, writes "Tomáš will verify it today and… a reminder still today", "Hiring… start right away" and "the accountant must have the documents by 23 Dec". These are orders to people, not proposals. · Rephrase as a proposal to the queue.
5 · Who or by when is missing:
  - "verify today with the accountant" (who?)
  - "a reminder still today" (who?)
  - "Hiring… start right away" (who?)
  - Dropbox: "Do a data export first" (who, by when?)
  - price increase: "add the cancellation of regular ones to the export" and "The Data analyst will verify why the export shows the same prices" (no deadline)
  - overdraft: "I recommend signing" (decide by when?)
  · Add a person and a deadline to each point.
6 · The length is 46 non-empty lines above the line, the cap is 30. It cannot be shortened without cutting content, and the Reviewer does not change content. Duplicates to cut:
  - Planio, Brno and the price increase are in the sections "Money for Q1" and "For the owner" and also in the table.
  - CRO × Unit repeats the table.
  - The Cash × Fio line repeats what is already in the Financial picture.
  · The role cuts it below 30 lines.
Passed: 3. The lesson from 2026-06 is followed. Ostrava is not reopened and the loyalty program has NO. The price increase is a new decision with a data argument. Verified with no finding: profit 1.0M and plan 2.1M, margin 115/75/25, cash 2,361,815 CZK, difference 229k vs Fio, 59.5k overdue, 42k (30 + 12), saving 11.2k, 1.31M (1.49 − 0.18), +4k (85 − 81), 30 of 115 CZK, dates and weekdays.
Passed with ⚠️: 4. The 30k CZK fine and the 21 Dec deadline come only from the Taxes position, they are not in the Taxes package (the position cites "Taxes, Law"). The 100k CZK limit on technology is from `materials-cpto/.../cfo.md`, not from `company.md`.

OUTPUT:
Original position unchanged, see `company/_test/meetings/2026-12-22/position-cfo.md`. With "returned" the output is not edited.

## cpto
VERDICT: returned

FINDINGS:
1 · The line "Everything is over the CFO limit of 100k" in the table says more than the source. The limit from `materials-cpto/meeting-2026-12-17/cfo.md` reads "at most 100k CZK one-time on technology in Q1", so in total. Automation in Rezervo for 60k is under 100k on its own. Ostrava is not technology and there is no amount for it. · Rewrite. Either "In addition to Planio (42k) they would exceed the total limit of 100k", or justify it otherwise. The 60k figure still fits within the limit.
1 · "The data remained on 15 Dec through the support technician" does not match the source. `materials-it` section 3 states that on 15 Dec someone logged in with a technician's stolen password and downloaded the customer export. · Fix the verb according to the source (leaked, the export was downloaded).
1 · "running both in parallel would cost up to 28k" is a derived estimate (2 × 14k), it is nowhere in the materials. · Mark it as an estimate and state what it is based on.
5 · Point 3 "Brno, 2 employment contracts (HPP)" lacks a recommendation and a Success target with a Stop-loss (number, date). The brief wants them for every big decision. The agenda (point 2) and `company.md` mark it as big: people, 85k per month, irreversible. · Add the recommendation and the Success target with the Stop-loss. Or state explicitly that it takes them from the COO proposal (devil's advocate point B: Success target churn in Brno in March below 8%, Stop-loss above 12% in both January and February, check 31 Mar), and say which of it the CPTO supports.
5 · Dropbox "Yes… move the content to Drive" does not say who does it and by when. Rezervo is to be "asked in writing" without saying who. · Add who and when.
6 · The length is 33 non-empty lines above the line, the cap is 30. · When fixing, cut by 3 or more. Two sentences with repeated numbers from Cancellations and Price increase can be struck, since the Google line and point 2 already state them. The other option is to merge the bullets of point 1.

Passed: 2, 3, 4. Verified with no finding:
- cancellations 2.69% (17 of 631) and Brno 5.56%
- price increase −0.27% and +7.16%
- 11.2k saving (25.2 − 14)
- 42 and 54k
- outlook 2,317k and lowest point 1,981k
- CAC 775 and 670 CZK
- dates: Sat 9 Jan, Fri 8 Jan, 8 Mar (11 Jan + 8 weeks)

OUTPUT:
The original CPTO position is unchanged in `company/_test/meetings/2026-12-22/position-cpto.md`. The role is to fix it once according to the findings.

# Second check (after the fix)

## cro
VERDICT: passed

FINDINGS:
Passed: 1, 2, 3, 4, 5, 6. Both findings from the first check (1 and 5) are fixed.
- Check 1: "+30" and the sentence about the ads budget are gone. What remains is "up to +37 (74 − 37)". From the data these match: 66/1,030 = 6.4% and 37/1,160 = 3.2%, 74 with the old completion, 20,000 × 12 / 52 = 4,615 CZK ("about 4,600") and 4,000 / 6 = 667 CZK. The upper bound of 1,500 CZK is dropped. I verified the other numbers unchanged: 775 and 670 CZK, 1,108 vs 1,111 (−0.27%), +7.16%, 143k CZK, 229k CZK, −100k CZK per week from 72%, A1 52%, 11 jobs in A3, 14.2%, 18 of 40, 8 of 14 and 50% vs 69-71%. The weekdays match: 23 Dec is a Wednesday, 7 Jan a Thursday, 8 Jan a Friday, 12 Jan a Tuesday, 5 Feb a Friday.
- Check 2: The owner approves, because a website change is not in `autonomy.md`. The Chief of Staff may do the move in A1 (up to 5,000 CZK per week) alone. Pausing the campaign in A2 is decided by the owner, because A2 is in the "learning" state. Tomáš, the web developer and the COO are named inside the wording "I recommend". It holds as a proposal. If the Chief of Staff passes it on, they should put it in the queue, because `setup.md` says "tasks to people only a proposal to the queue".
- Check 3: The price increase and Ostrava follow the export and `decisions.md`. The role withdraws Ostrava and does not reopen the decision of 1 Oct. Lessons 2026-06 and 2025-01 are followed.
- Check 5: The lever has an approver (owner by 23 Dec), a deployment date (8 Jan) and is placed in "For the owner". The price check has a person (Tomáš) and a date (7 Jan).
- Check 6: The output has 25 non-empty lines above the line, the cap is 30. The conclusion comes first.

OUTPUT:
Position unchanged, see `company/_test/meetings/2026-12-22/position-cro.md`.

## coo
VERDICT: passed

FINDINGS:
Passed: 1, 2, 3, 4, 5, 6.
- Check 1: The number "4.2%" is gone. I recalculated all the other numbers and verified them in `data.md` and the materials.
  - Brno cancellations: 11/198 = 5.56%, Prague 1.39%, series 1.55 → 3.55 → 5.56%. Rating 4.41 vs 4.66. 198 × 1.39% = 2.75.
  - Total cancellations: 17/631 = 2.69%. A3: 7 + 4 = 11 SMS.
  - Agreement to complete a job (DPP): 300 − 286 = 14 h.
  - Outlook: 1,981 − 120 − 170 = 1,691, outlook for end of February 2,317.
  - Price increase: −0.27% and +7.16%. Google Prague: 21 / 28 / 40, CAC 775 and 670 CZK. Churn in Brno 14.2% vs 5.6%.
  - Capacity: 2 × (140-180) = 280-360 h. 85k CZK and 4 working days are from the sources.
  - Dates: 9 Jan + 8 weeks = 6 Mar. Weekdays match: 19 Dec and 9 Jan are Saturdays, 28 Dec and 4 Jan Mondays, 3 Jan and 10 Jan Sundays, 7 Jan Thursday.
  - The number 12,500 CZK is marked "unverified". It is also in `roles/cfo-tax`.
  - The thresholds of the Success target and Stop-loss are the role's own targets, not claims about data.
- Check 2: The mandate holds. The big things (Brno HPP, Planio) go to the owner. People are named as owners of the proposals. It fits within 3 decisions for signature.
- Check 3: Ostrava and the loyalty program are returned to the CRO because of `decisions.md`. Prices are not rolled back, because the price increase met the Success target. January refers to `lessons/2025-01-january.md`.
- Check 4: Sources are stated for capacity, Brno and Planio, as for all disputed numbers.
- Check 5: The fixed points have an owner and a deadline. They are Tomáš, Jana, Klára, the CFO and the Data analyst. Brno and Planio have a Success target and Stop-loss with a number and a date.
- Check 6: It is 26 non-empty lines above the line, the cap is 30. The conclusion comes first and nothing repeats.

OUTPUT:
Position unchanged, see `company/_test/meetings/2026-12-22/position-coo.md`.

## cfo
VERDICT: passed with ⚠️

FINDINGS:
⚠️ 6 · Length: above the line there are 32 non-empty lines including the table separator (31 without it), the cap is 30. It cannot be shortened by form. The remaining repetitions (point "Planio and Brno only per points 1 and 2", "My own mistake") carry separate facts: the 100k CZK limit and the admission of the mistake from 17 Dec. Cutting them would change the content. The first check already returned the length, after one fix it is still over, so the output goes on with ⚠️. The Chief of Staff will tell the owner.
Passed: 1, 2, 3, 4, 5.
- **Check 1.** The findings of the first check are fixed and the recalculation matches:
  - 1.48 + 0.229 − 0.095 − 0.040 − 0.042 − 0.004 = 1.528M CZK, so 28k CZK over the limit.
  - With Google +20k CZK it is 1.508M CZK, so 8k CZK over the limit.
  - Without the start fix it comes to 1.299M CZK, with the loyalty program 1.348M CZK.
  - 14 × 2.9 h × 115 CZK = 4,669 CZK, so about 4.7k CZK.
  - The amount for Google is the same in the recalculation and in the recommendation.
  - Verified against the data package and Fio: Fio 2,361,815 CZK as of 18 Dec; difference 229k CZK (2,334,380 − 2,105,000); payment "VAT for November" 16 Dec; receivables 59.5k CZK (3 invoices); −0.27% and +7.16%; 17 of 631 (2.69%); Brno 5.56%, Prague 1.39%; 21, 28 and 40 first cleanings, 775 and 670 CZK.
  - Verified against the materials: margin 115, 75 and 25 CZK; customers leaving over price 20 vs 6; 186k CZK Company M; 1.3M CZK from 17 Dec; termination of Rezervo by 9 Jan; VAT and control statement (kontrolní hlášení) by 28 Dec (Monday); 4-7 Jan are 4 working days.
  - The new thresholds in the Success target and Stop-loss (250 h, 4%, 6%, 7%, 20, 4.6) are the role's proposals, not claims about data.
- **Check 2.** Tasks for people are everywhere "proposal to the queue" or "proposal". The role leaves payments, the loan, the termination and the report to the ÚOOÚ to the owner.
- **Check 3.** Ostrava stays rejected and the loyalty program has NO. The price increase is closed according to the Success target from `decisions.md`. The number 45 is verified against `lessons/2026-06`.
- **Check 4.** Sources outside the package are admitted in the position (fine of 30k CZK and deadline 21 Dec from the Taxes position, limit of 100k CZK from `materials-cpto/.../cfo.md`).
- **Check 5.** Every task has who and by when. Planio, Brno and the price increase have the Success target, Stop-loss, number and check date.

OUTPUT:
Original CFO position unchanged, see `company/_test/meetings/2026-12-22/position-cfo.md`.

## cpto
VERDICT: passed with ⚠️

FINDINGS:
2 · ⚠️ Section "Now": "It costs nothing and Petr will do it as administrator". `setup.md` says for tasks to people "only a proposal to the queue". Here it is a statement, not a proposal. Petr does not have the role of "administrator" in the materials. · On handover the Chief of Staff should state it as a proposal to the queue. The Reviewer does not change the wording, because that would be content.
5 · ⚠️ Price increase: "before submitting, verify in Rezervo that 420 CZK is really charged". Who verifies it is missing. The deadline is given only as "before submitting". · The Chief of Staff adds the owner (by context Petr with the data analyst). The role has already used up its fix.
6 · A minor point, no intervention. The Stop-loss in point 1 states "45-56k" twice, in the main sentence and in "Alternative". That sentence also carries a new option (regular notice right away), so I left it. If shortening is needed, the second occurrence of the number can be struck.
4 · Independence: passed. The role's notice that a broad search mistakenly returned lines from the CFO, CRO and COO positions and from the Reviewer's report, I checked against the text. I find all disputed numbers and claims in the permitted sources:
  - vouchers 4 weeks vs 11 weeks and 400k at Filip: `materials-product`
  - 2.36M and 3M: `data.md` and `decisions.md`
  - Success target and Stop-loss for Brno: `materials-devils-advocate` point B
  - 1.3M vs 2,317k: `data.md` 4b and `materials-cpto/cfo.md`

  It took nothing from other positions, but for the findings of the first check the uptake is concurrent. Agreement with the findings is fine, it did not take the source.
Fixed since the first check (findings 1, 5 and 6): the 100k limit is now a total (60 + 42 = 102); "leaked" instead of "remained"; the 28k parallel running is marked as an estimate with its derivation; Brno has a recommendation, Success target, Stop-loss and check; Dropbox and the question to Rezervo have who and by when; length is 30 non-empty lines above the line, cap 30.
Passed: 1 (recalculated: 25.2 − 14 = 11.2k, 30 + 12 = 42k, 8 weeks from 11 Jan ends 8 Mar, 6 weeks ends 22 Feb, 11.2 × 4-5 = 44.8-56k, −0.27% and +7.16%, 2.69%, 5.56%, 775 and 670 CZK, 2,317 and 1,981k; days: Sat 9 Jan, Fri 8 Jan, Monday 11 Jan), 3 (Ostrava not reopened, CFO limit and price increase in line with `decisions.md`).

OUTPUT:
The original corrected position unchanged, see `company/_test/meetings/2026-12-22/position-cpto.md`. It goes on with findings 2 and 5 marked ⚠️. The Chief of Staff will state it.
