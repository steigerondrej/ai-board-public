**Technical picture:** The whole operation rests on Rezervo: jobs, customers, and for 640 households codes and keys. The admin account `kancelar@` is shared by the whole office, the password has been the same since 3/2023, and MFA is off. On 15 Dec someone logged into the system with a stolen password of a Rezervo support technician and downloaded a customer export. Already on 28 Nov someone logged into the account from outside. There is no backup of our own and the data processing agreement is not signed (materials-it 2–4, materials-suppliers 1). The numbers for decision-making are weak. The export is missing cancellations of regular cleanings and attendance, `cleaner_id` is unusable and `price_czk` did not change after the price increase. Fakturoid has not been updated since 16 Dec and GA4 has been counting bookings twice since 3 Dec (data.md, materials-it 5).

**Right away (security and deadlines):** Today, because from 23 Dec to 3 Jan the office is off. It costs nothing and Petr will do it as administrator: new password for `kancelar@` stored outside `hesla.xlsx`, MFA in Rezervo, Google, Fakturoid and CRM, Rezervo support access only "on request", redirect invoices from `lenka@` and close the account.
Rezervo will run until 1 Mar even after termination, so this applies in any case. Missing: whether the report to ÚOOÚ (data protection authority) was sent by 19 Dec (belongs to cfo-legal). Termination under art. 12 must arrive by Sat 9 Jan, so send it by Fri 8 Jan at the latest.

| Specialist or request | Proposal | Verdict | Why |
|---|---|---|---|
| IT, devil's advocate point A | Planio and termination of Rezervo under art. 12 | Yes, only after the Success target is met | 11.2k cheaper per month, and the API, export and data processing agreement are included in the price. But the contract with Rezervo ends 1 Mar and an 8-week rollout from 11 Jan would end only on 8 Mar. The company could then be left without a system in a strong March. |
| Product | Try Planio on mobile with 3 cleaners | Yes, expand | Add arrival and departure on a job, nobody has verified that yet. Add a cleaner from Brno and one who has little data on her phone (applies to 2 of 5). |
| Owner, point 4 | "Google Prague 45 new" | Correct | The number 45 is not in any data cut. The booking system has 21 new from the Prague search campaign and 40 from all of Google (lessons/2026-06-ads-konverze). CAC Prague search is 775 CZK, last year 670 CZK. |
| Tomáš, point 6 | Cancel Dropbox (1,900 CZK per month) | Yes | Nobody has used it since 2024. Proposal for the queue: by 8 Jan Tomáš goes through the contents and moves them to Drive, then cancel. |
| CRO, owner, COO | Loyalty program 180k, own system 650k, automation in Rezervo 60k, app from Filip 400k, Ostrava from 1 Mar | No | Any of the technology items together with Planio (42k) would exceed the CFO's total limit of 100k CZK one-off for technology in Q1. Automation would exceed it by 2k and would also go into a system that may end on 1 Mar. The loyalty program needs the Rezervo API (+6k per month). One developer is a new dependency (the vouchers were meant to take 4 weeks, took 11). Ostrava is not technology, the decision from 1 Oct applies to it: cash is 2.36M, the condition was 3M. |

**Order and money for Q1:**
1. Security today, 0 CZK. Proposal for the queue: Petr, as the contracting party, will ask Rezervo in writing today, 22 Dec, whether it would keep running for another 4 weeks in case of delay. The answer is needed by 7 Jan.
2. From 4 to 7 Jan: Planio test, trial import of a sample and order the full export from Rezervo for 12k. The export is needed as a backup too, whether we switch or not.
3. On 7 Jan the owner decides, on 8 Jan the termination goes out and Planio is signed right away. Rollout starts 11 Jan, switchover by 22 Feb at the latest.
4. Only in Planio: arrival and departure on every job (giving attendance and margin per job) and transfer of business clients' hours to Fakturoid via API.

One-off 42k (setup 30k and export 12k), or 54k if the final export is paid too. That is within the CFO limit of 100k. Planio then costs 14k per month instead of 25.2k. Missing: whether Planio charges already during rollout. My estimate, it is not in the materials: a full fee of 14k for both January and February would mean overlap of up to 28k.

**Conflicts and corrections:**
- The CPTO meeting on 17 Dec claimed "everyone agrees, it's clear". But agreement does not replace a test. Missing: verification of the web on mobile, arrival and departure, SLA and Planio references in the Czech Republic.
- Cancellations: Tomáš reports 1.2%. By the definition in metrics.md it is 2.69% (17 of 631) and the 1.2% value cannot be reproduced from the export. 2.69% applies, already the 3rd week above 2%. Brno has 5.56%.
- Price increase: the devil's advocate states 1,412 versus 1,455 (−3%), the export does not confirm it. It comes out at −0.27% (2 Dec is missing in 2026), or +7.16% (2 Dec left out in both years). The Success target is met in every version. But `price_czk` is the same in the export for both years, so before presenting, verify in Rezervo that 420 CZK is really being charged.
- CFO states "1.3M at the end of February", but the outlook has 2,317k at the end of February and a lowest point of 1,981k (data.md 4b). So the cost of Planio does not threaten cash.

**For the owner to decide:**
1. **Planio and termination under art. 12 (big, irreversible):** I recommend yes, but only if the Success target is met by 7 Jan.
   - **Success target by 7 Jan:** all 3 cleaners from the test (1 from Brno, 1 with little data) manage the schedule, address and arrival with departure in the web on mobile without help. A trial import of 100 customers including notes matches 100 of 100. Planio confirms in writing the launch by 22 Feb and sends the data processing agreement.
   - **Stop-loss:** if any of this is missing, do not use art. 12. Instead give regular notice (the contract ends around July, compared with Planio this costs an extra 45-56k CZK) and switch calmly between April and June. Alternative: give regular notice right away. The March risk disappears, it costs 45-56k.
   - **Check on 15 Mar:** zero lost bookings and cancellations on our side for 1-14 Mar at most 2%.
2. **Google Prague +40k per month:** do not decide based on the number 45. The signal is 21 new and CAC Prague search 775 CZK, last year 670 CZK. CFO and CRO decide on the money.
3. **Brno, 2 employment contracts (HPP) (big, people):** the owner decides on hiring with the COO. I take the Success target, Stop-loss and check from the COO's proposal (devil's advocate B): Success target is attrition in Brno in March under 8%, Stop-loss is attrition above 12% in both January and February, check 31 Mar.
   - Technically I support them with only one condition. Proposal for the queue: by 31 Jan Petr and Klára turn on in Rezervo a regular cleaner for Brno and arrival with departure (0 CZK). Without that, attrition in Brno cannot be calculated from the export and we will not know whether the HPP helped. January is still before the start on 1 Feb, so half of the Stop-loss measures the state without HPP. Employment contracts for an indefinite period are not a "test until 31 Mar".

---
Specialists: cpto-it said that if Planio is not running by 1 Mar, the company will be left without a system. So before termination the export must be ordered, Rezervo must promise a few extra weeks and Planio must be signed. Regular notice instead of art. 12 costs about 44.8-56k CZK compared with Planio.

Role's note on the correction (verbatim from the hand-back): the first broad search across the whole company folder mistakenly returned also lines from the CFO, CRO and COO positions and from the Reviewer's report. I took nothing from them into the text, all figures come from the data packages and materials.
