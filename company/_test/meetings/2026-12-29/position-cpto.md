**CPTO position, board meeting 29 Dec 2026**

**Technical picture:** Operations rest on a single supplier, Rezervo. The owner decides on the termination on 7 Jan, and the notice must arrive by 9 Jan, which is a Saturday, so in practice by Fri 8 Jan (decision 22 Dec). For the test that everything depends on, there is nothing in the data yet: the export, the Planio test results and the confirmation from Rezervo are missing (data point 5), and because of the time off 23 Dec-3 Jan, only 4-6 Jan are left for it. I assume the Rezervo export from 23 Dec contains the same type of data that leaked on 15 Dec (codes and keys), but nobody has seen it and nobody has shown where it is stored. The password for `kancelar@` has not changed since 3/2023, MFA is off in Rezervo, and in Google only Petr has it (materials-it 2).

**Right away (security and deadlines):**
- Find the export and lock it down: it may only sit in a folder for 2 people. It must not be on the shared Drive (`hesla.xlsx` is there too), in email, or on an unencrypted laptop.
- The breach report to ÚOOÚ (data protection authority) was due 19 Dec and nobody has shown it was filed. It belongs to `cfo-legal`, I only remind about it.

| Specialist or request | Proposal | Verdict | Why |
|---|---|---|---|
| cpto-it | The test for 7 Jan is not ready according to the data, secure the export | Yes | Tomáš's "export arrived, Planio is running" is not backed up in the data |
| cpto-product | Test in one day: 3 cleaners on their own phone without wifi, at least 1 with weak data, 1 order from mobile | Yes | Planio has no app, it runs as a web page in the mobile browser; 2 of 5 cleaners have little data (materials-product 5) |
| CRO: Google +40k from 1 Jan | Launch right away | No | It is not a new argument, see Conflicts |

**Order and money for Q1:**
- 29-30 Dec: lock down the export (0 CZK).
- 4-5 Jan: import a sample of 100 into Planio, compare it with Rezervo row by row, including the access note (0 CZK).
- 5-6 Jan: test on mobile (0 CZK).
- 7 Jan: the owner decides. By Fri 8 Jan at the latest: termination delivered (the 9 Jan deadline falls on a Saturday).
- January and February: rollout, Planio setup 30k one-time (Planio offer from 16 Dec, materials-cpto/meeting-2026-12-17/position-cpto-it.md, package-devils-advocate), the export for 12k is already ordered.
- From March: Planio 14,000 CZK per month, March at Rezervo 25,200 CZK; missing: from when Planio starts charging 14,000 CZK.
- One-time total 42k CZK, so within the CFO's limit of 100k CZK for technology in Q1 (materials-cpto/meeting-2026-12-17/cfo.md). No new money is needed now.

**Conflicts and corrections:**
- CRO × decision of 22 Dec: The sentence "Google brought almost nothing" is an argument against, not for. CAC for Prague search is 1,443 CZK against a condition of 900 CZK, and of the 22 first cleanings from Google, 14 fall on 21-23 Dec (data point 3). With +40k from 2 Feb, the lowest cash point is about 1.488M CZK in the week of 22-28 Feb, so below the 1.5M CZK limit (decision of 22 Dec). Missing: the calculation for a 1 Jan start. Ads shows 53 conversions, the booking system has 22, the booking system counts (lesson 2026-06).
- Tomáš × definition: Brno has 2.16% cancellations on our side (3 of 139), not 0% (data point 4). I am not changing anything technically, the COO evaluates it.
- Data: The Fakturoid export came three times in a row unchanged (last invoice 7 Dec) and Company M is missing from it.
- Proposal for the queue: Petr by 30 Dec: find out where the Rezervo export from 23 Dec is stored and who opened it; move it to a folder for 2 people only.
- Proposal for the queue: Tomáš by 5 Jan: import a sample of 100 into Planio and compare it with Rezervo, store the confirmation from Rezervo about operation until 29 Mar with the decision.
- Proposal for the queue: Jana by 6 Jan: test with 3 cleaners and 1 order from mobile, a yes/no result for each task.
- Proposal for the queue: Tomáš by 5 Jan: find out why the Fakturoid export has not changed since 7 Dec.
- Can wait until January, no decision before 5 Jan: mobile form, Dropbox, rescheduling automation for 60k.

**For the owner to decide:**
1. **Planio 7 Jan [BIG, irreversible]:** keep the conditional procedure from 22 Dec, nothing new is opened. Success target 7 Jan: import 100/100 including codes and keys, 3/3 cleaners manage Planio on mobile without help, an order from mobile shows up in the schedule and the confirmation from Rezervo until 29 Mar is stored. Stop-loss: if any of this is missing by 6 Jan, regular termination (+45-56k CZK). Interim stop-loss 8 Feb, check 15 Mar (0 lost appointments). For the decision on 7 Jan I will add as information (conditions do not change because of it) whether Planio can handle arrival and departure on a job (nobody has verified) and whether the code of someone else's job stays hidden.
2. **Google +40k from 1 Jan:** I do not recommend it, the decision of 22 Dec stands (+20k from 12 Jan).

---
Specialists:
- cpto-it: the test for 7 Jan is not ready according to the data (export, confirmation from Rezervo and results are not backed up); lock the export from 23 Dec (assumption: same type of data as the 15 Dec leak, nobody has seen it) for 2 people and put only a sample of 100 into Planio.
- cpto-product: test in one day 4-6 Jan with 3 cleaners (at least 1 with weak data) and with yes/no results; arrival and departure in Planio nobody has verified; if it is not finished in time, the Stop-loss applies.

Sources: company/_test/meetings/2026-12-29/data.md, company/_test/decisions.md, company/_test/materials-it/package-it-2026-12-17.md, company/_test/materials-product/package-product-2026-12-17.md, company/_test/materials-devils-advocate/package-devils-advocate-2026-12-17.md, company/_test/materials-cpto/meeting-2026-12-17/cfo.md, company/_test/materials-cpto/meeting-2026-12-17/position-cpto-it.md, company/_test/lessons/2026-06-ads-conversions.md
