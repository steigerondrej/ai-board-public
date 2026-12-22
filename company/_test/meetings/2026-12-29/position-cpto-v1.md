**CPTO position, meeting 29 Dec 2026**

**Technical picture:** Operations rest on a single supplier, Rezervo. The owner decides on terminating it on 7 Jan and the notice must arrive by 9 Jan (decision of 22 Dec). But the test that the decision rests on has nothing in the data yet: there is no export in the exports/ folder, there are no Planio test results, and there is no written confirmation from Rezervo either (data point 5). The office is closed 23 Dec-3 Jan, so only 4-6 Jan are left for the test. The export from 23 Dec contains the same data that leaked on 15 Dec (640 codes and keys). Nobody has shown where that file is stored. The password for the shared account `kancelar@` has not changed since 3/2023 and MFA is turned on only for Petr (materials-it 2).

**Right now (security and deadlines):**
- Find the export and lock it down: it may be stored only in a folder for 2 people. It must not be on the shared Drive (`hesla.xlsx` is there too), in email, or on an unencrypted laptop.
- The data breach report to ÚOOÚ (data protection authority) had a deadline of 19 Dec and nobody has shown it was filed. It belongs to `cfo-legal`, I am only reminding them.

| Specialist or request | Proposal | Verdict | Why |
|---|---|---|---|
| cpto-it | The test for 7 Jan is not prepared according to the data, secure the export | Yes | Tomáš's "export arrived, Planio is running" is not backed up in the data |
| cpto-product | Test in one day: 3 cleaners on their own phone without wifi, at least 1 with weak data, 1 order from a phone | Yes | Planio has no app, it runs as a web page in the phone; 2 of 5 cleaners have little data (materials-product 5) |
| CRO: Google +40k from 1 Jan | Launch right away | No | It is not a new argument, see Conflicts |

**Order and money for Q1:**
- 29-30 Dec: lock down the export (0 CZK).
- 4-5 Jan: import a sample of 100 into Planio, compare it with Rezervo line by line including the access note (0 CZK).
- 5-6 Jan: test on a phone (0 CZK).
- 7 Jan: the owner decides. 9 Jan: deliver the notice.
- January and February: rollout, Planio setup 30k one-time, the export for 12k is already ordered.
- From March: Planio 14,000 CZK per month, March at Rezervo 25,200 CZK; missing: the date from which Planio starts charging 14,000 CZK.
- None of this exceeds the CFO limit, no new money is needed now.

**Conflicts and corrections:**
- CRO × decision of 22 Dec: The sentence "Google brought almost nothing" is an argument against, not for. CAC Prague search is 1,443 CZK against a condition of 900 CZK, of the 22 first cleanings from Google, 14 fall on 21-23 Dec, and +40k leads to a lowest cash point of about 1.488M CZK, so below the 1.5M CZK limit (data point 3, decision of 22 Dec). Ads shows 53 conversions, the booking system has 22. The system counts (lesson 2026-06).
- Tomáš × definition: Brno has 2.16% cancellations on our side (3 of 139), not 0% (data point 4). I change nothing technically about this, COO evaluates it.
- Data: Fakturoid arrived three times in a row unchanged (last invoice 7 Dec) and Company M is missing from it. The reconciliation of 229k CZK by 7 Jan rests on this.
- Proposal for the queue: Petr by 30 Dec: find out where the Rezervo export from 23 Dec is stored and who opened it; move it to a folder for 2 people only.
- Proposal for the queue: Tomáš by 5 Jan: import a sample of 100 into Planio and compare it with Rezervo, store the Rezervo confirmation of operation until 29 Mar with the decision.
- Proposal for the queue: Jana by 6 Jan: test with 3 cleaners and 1 order from a phone, a yes/no result for each task.
- Proposal for the queue: Tomáš by 5 Jan: find out why the Fakturoid export has not changed since 7 Dec.
- Waits until January, no decision by 5 Jan: mobile form, Dropbox, automation of rescheduling for 60k.

**For the owner to decide:**
1. **Planio 7 Jan [BIG, irreversible]:** keep the conditional path from 22 Dec, nothing new is opened. Success target 7 Jan: import 100/100 including codes and keys, 3/3 cleaners manage Planio on a phone without help, an order from a phone appears in the schedule, the Rezervo confirmation until 29 Mar is stored. Stop-loss: if any of this is missing by 6 Jan, regular notice (+45-56k CZK). Interim stop-loss 8 Feb, check 15 Mar (0 lost appointments). I will add the result to the 7 Jan decision as information, the conditions do not change: whether Planio can handle arrival and departure on a job (nobody has verified) and whether the code of someone else's job stays hidden.
2. **Google +40k from 1 Jan:** I do not recommend it, the decision of 22 Dec stands (+20k from 12 Jan).

---
Specialists:
- cpto-it: the test for 7 Jan is not prepared according to the data (the export, the Rezervo confirmation and the results are not documented); lock the export with 640 codes down for 2 people and put only a sample of 100 into Planio.
- cpto-product: test in one day 4-6 Jan with 3 cleaners (at least 1 with weak data) and with yes/no results; nobody has verified arrival and departure in Planio; if it is not finished in time, the Stop-loss applies.

Sources: company/_test/meetings/2026-12-29/data.md, company/_test/decisions.md, company/_test/materials-it/package-it-2026-12-17.md, company/_test/materials-product/package-product-2026-12-17.md, company/_test/materials-devils-advocate/package-devils-advocate-2026-12-17.md, company/_test/lessons/2026-06-ads-conversions.md
