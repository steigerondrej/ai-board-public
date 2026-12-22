**Technical picture:** The whole operation runs on Rezervo: jobs, customers, and for 640 households the codes and keys. The admin account `kancelar@` is shared by the whole office, the password has been the same since 3/2023, and MFA is off. On 15 Dec the data stayed accessible to a support technician, and on 28 Nov someone logged into the account from outside. There is no own backup, and the data processing agreement is not signed (materials-it 2-4, materials-suppliers 1). The numbers for decisions are weak. The export is missing cancellations of regular cleanings and attendance, `cleaner_id` is unusable, and `price_czk` did not change after the price increase. Fakturoid has not been updated since 16 Dec and GA4 has been counting bookings twice since 3 Dec (data.md, materials-it 5).

**Right away (security and deadlines):** Today, because the office is closed from 23 Dec to 3 Jan, and at no cost (Petr does it as administrator):
- new password for `kancelar@`, stored outside `hesla.xlsx`;
- MFA in Rezervo, Google, Fakturoid and the CRM;
- Rezervo support access only "on request";
- redirect invoices from `lenka@` and close the account.

Rezervo will run until 1 Mar even after termination, so this applies either way. Missing: whether the report to ÚOOÚ (data protection authority) went out by 19 Dec (that belongs to cfo-legal). The termination under Art. 12 must arrive by Sat 9 Jan, so it must be sent by Fri 8 Jan at the latest.

| Specialist or request | Proposal | Verdict | Why |
|---|---|---|---|
| IT, devil's advocate point A | Planio and termination of Rezervo under Art. 12 | Yes, only after the Success target is met | 11.2k per month cheaper, and API, export and the data processing agreement are included in the price. But the contract with Rezervo ends on 1 Mar and the 8-week go-live from 11 Jan ends on 8 Mar. The company could be left without a system in a strong March. |
| Product | Try Planio on mobile with 3 cleaners | Yes, expand | Add check-in and check-out on the job, nobody has verified that. Add a cleaner from Brno and one who has little data on their phone (applies to 2 of 5). |
| Owner, point 4 | "Google Prague 45 new" | Correct | The number 45 is not in any data cut. The booking system shows 21 new from the Prague search campaign and 40 from Google overall (lessons/2026-06-ads-konverze). CAC for Prague search is 775 CZK, last year 670 CZK. |
| Tomáš, point 6 | Cancel Dropbox (1,900 CZK per month) | Yes | Nobody has used it since 2024. Move the content to Drive before cancelling. |
| CRO, owner, COO | Loyalty program 180k, own system 650k, automation in Rezervo 60k, app from Filip 400k, Ostrava from 1 Mar | No | All are above the CFO limit of 100k. The loyalty program needs the Rezervo API (+6k per month). Automation would go into a system that may end on 1 Mar. One developer is a new dependency (vouchers were supposed to take 4 weeks, took 11). For Ostrava the decision from 1 Oct applies, cash is 2.36M and the condition was 3M. |

**Order and money for Q1:**
1. Today security, 0 CZK.
2. From 4 to 7 Jan: test Planio, trial import of a sample, and order a full export from Rezervo for 12k. The export is needed as a backup either way, whether we switch or not. Ask Rezervo in writing whether it would keep running for another 4 weeks in case of a delay.
3. On 7 Jan the owner decides, on 8 Jan the termination goes out and Planio is signed right away. Go-live starts 11 Jan, switchover by 22 Feb at the latest.
4. Only in Planio: check-in and check-out on every job (giving attendance and margin per job) and transfer of business clients' hours to Fakturoid via API.

One-off 42k (setup 30k and export 12k), or 54k if a final export is paid as well. That is within the CFO limit of 100k. Planio then costs 14k per month instead of 25.2k. Missing: whether Planio bills already during the go-live (running both in parallel would cost up to 28k).

**Conflicts and corrections:**
- The CPTO meeting on 17 Dec claimed "everyone agrees, it's clear". Agreement does not replace a test: missing are verification of the web on mobile, check-in and check-out, the SLA and Planio references in the Czech Republic.
- Cancellations: Tomáš reports 1.2%, by the definition in metrics.md it is 2.69% (17 of 631) and the 1.2% value cannot be reproduced from the export. 2.69% applies, already the 3rd week above 2%. Brno has 5.56%.
- Price increase: the devil's advocate states 1,412 versus 1,455 (-3%), the export does not confirm this. It comes out at -0.27% (2 Dec is missing in 2026), or +7.16% (2 Dec left out in both years). The Success target is met in every version. But `price_czk` in the export is the same for both years, so before presenting, verify in Rezervo that 420 CZK is really being charged.
- The CFO states "1.3M at the end of February", but the outlook has 2,317k at the end of February and a lowest point of 1,981k (data.md 4b). The price of Planio therefore does not endanger cash.

**For the owner to decide:**
1. **Planio and termination under Art. 12 (big, irreversible):** I recommend yes, but only if the Success target is met by 7 Jan.
   - **Success target by 7 Jan:** all 3 cleaners from the test (1 from Brno, 1 with little data) manage schedule, address and check-in and check-out on their own in the web on mobile. A trial import of 100 customers including notes matches 100 out of 100. Planio confirms in writing go-live by 22 Feb and sends the data processing agreement.
   - **Stop-loss:** if any of that is missing, do not use Art. 12, give regular notice (the contract ends around July, compared to Planio this costs an extra 45-56k CZK) and switch calmly between April and June.
   - **Check on 15 Mar:** zero lost bookings and cancellations on our side for 1-14 Mar at most 2%.
   - Alternative: give regular notice right away. The March risk disappears, it costs 45-56k.
2. **Google Prague +40k per month:** do not decide based on "45". The signal is 21 new and CAC for Prague search of 775 CZK, last year 670 CZK. The CFO and CRO decide on the money.
3. **Brno, 2 HPP (employment contracts):** the owner decides with the COO. Technically first turn on a permanent cleaner and check-in and check-out for Brno in Rezervo (0 CZK), otherwise it will not be possible to measure whether the HPP helped. Today we cannot calculate departures in Brno or capacity from the export. Employment contracts for an indefinite period are not a "test until 31 Mar".

---
Specialists: cpto-it said that if Planio is not running by 1 Mar, the company will be left without a system. Before termination, the export must therefore be ordered, Rezervo must promise a few extra weeks and Planio must be signed. Regular notice instead of Art. 12 costs about 44.8-56k CZK compared to Planio.
