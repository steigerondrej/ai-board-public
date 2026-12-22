**Devil's advocate verdict:** add before signing; the conditional procedure with the 7 Jan decision is reasonable, but the Success target does not measure what the switch will most likely break on.

**Weakest point:** The switch "no later than 22 Feb" is the fast end of the 6-8 week estimate; at 8 weeks it comes to 8 Mar, and once the notice is sent, the proposal has no Stop-loss and no sure way back.

**[CRITICAL] Go-live date:** The assumption is that Planio will be running by 22 Feb.
- Why it may not hold: 🔴 Planio's confirmation is a promise with no penalty, and there is no SLA or reference in Czechia in the materials. Extending Rezervo by 4 weeks is just a question in the queue, not a condition of the Success target (`materials-it` 6, `position-cpto.md`).
- Impact: a week without a system puts at risk jobs worth about 1.0M CZK with VAT (November 4,383k / 30 × 7, March is stronger). The saving from art. 12 compared with regular notice is 45-56k CZK.
- Safeguard: put Rezervo's written consent to run at least 4 weeks after 1 Mar, including the price, into the Success target. Without it, the Stop-loss applies.

**[HIGH] Customer side:** The assumption is that testing the cleaners and importing customers is enough.
- Why it may not hold: 🔴 Rezervo currently also handles bookings on the web (78% from mobile, about 85 orders a day), the customer account, regular appointments, the permanent cleaner (61% of regular customers in Prague), and the daily export for metrics. Whether Planio can do this is not in the materials (`materials-product` 1).
- Impact: new orders and 1,603 regular households (1,341 Prague, 262 Brno).
- Safeguard: add to the Success target a trial customer order from a mobile phone and an import of a sample of regular appointments with the permanent cleaner.

**[HIGH] Delivery of the notice:** The assumption is that a notice sent on Friday 8 Jan will arrive on Saturday 9 Jan.
- Why it may not hold: 🔴 the wording of art. 12, the form of delivery and the way the period is counted are not in the materials, only a paraphrase. The margin is one day.
- Impact: if delivery is late, the regular notice period runs at 25.2k CZK. If Planio is already signed, you pay for both, so about 101-126k CZK over 4-5 months.
- Safeguard: Legal verifies the form before 7 Jan, the notice is prepared in advance and sent with proof of delivery. Sign Planio only after confirmation that the notice has arrived.

**[MEDIUM] Strength of the test:** The assumption is that 3 of 3 cleaners and 100 of 100 customers means "it works".
- Why it may not hold: 🟡 they are testing 3 of 39 cleaners; a result of 3 of 3 is consistent, at 90% confidence, with a true success rate of around 46%. A sample of 100 out of about 1,900 may not include customers with codes and keys (640).
- Other weaknesses: the test takes 4 working days right after the break, is not on a real job, and the delivery time of the export from Rezervo is not known.
- Safeguard: order the export and the test environment today. Build the sample from customers with an access note. Jana or the COO evaluates the test, not the proposer.

**[MEDIUM] Money:** The assumption is a payback of 42k CZK in under 4 months (42 / 11.2 = 3.75).
- Why it may not hold: 🟡 whether Planio charges already during the rollout is not in the materials. With an overlap of 28k CZK it is 70k CZK and 6.3 months.
- Impact: the 100k CZK limit holds even so, cash is not threatened.
- Safeguard: ask for the price during the rollout in writing together with the date confirmation.

**Reversibility:** Until 7 Jan everything is reversible. Irreversible are the delivery of the notice and, after 1 Mar, access to the data in Rezervo. This can be reversed by a full export before signing and again just before 1 Mar, by running both systems in parallel and by a written extension. Regular notice is also irreversible, but it leaves 6 months; 45-56k CZK is the price of this margin. Staying with Rezervo is not safe either: data leaked, there is no backup and no data processing agreement.

**Success target and Stop-loss:** The Stop-loss at 7 Jan applies. It has a threshold, a step and lies before the irreversible step. Four things need fixing:
1. Add to the Success target the extension of Rezervo, the customer side and Planio's price during the rollout.
2. Decide who measures and who declares the Stop-loss. It should not be the CPTO.
3. Add a Stop-loss between 8 Jan and 1 Mar. For example at 8 Feb: the full import is correct and all 39 cleaners are logged in, otherwise the Rezervo extension is used.
4. Fix the check on 15 Mar:
   - The company is already failing the cancellations under 2% (2.69%, 3rd week above 2%, Brno 5.56%), so the criterion will fail even without any effect from Planio. Measure against the state before the switch, or only cancellations with a cause in the system.
   - "Lost booking" has no definition. I propose comparing the number of future appointments in the last export from Rezervo with Planio on the day of the switch.
   - There is no step for what happens if the check fails.

**For the owner:**
- Today, before the break from 23 Dec: approve only the conditional procedure, order the export and the test environment, and send written questions to Rezervo and Planio.
- 7 Jan: decide based on the completed Success target. If anything is missing, give regular notice.
- Missing: the wording of art. 12, the SLA and references for Planio, Planio's customer features, the delivery time of the export.

---
Recalculations: saving 25.2 − 14 = 11.2k CZK; one-time 30 + 12 = 42k CZK; 6 weeks from 11 Jan is 22 Feb, 8 weeks is 8 Mar; 11.2 × 4-5 = 44.8-56k CZK; 25.2 × 4-5 = 100.8-126k CZK; 0.1^(1/3) ≈ 0.46. The CPTO's numbers add up, no closed decision is reopened.

Sources: `meetings/2026-12-22/position-cpto.md`, `meetings/2026-12-22/data.md`, `materials-it/package-it-2026-12-17.md`, `materials-product/package-product-2026-12-17.md`, `materials-suppliers/package-suppliers-2026-12-17.md`, `materials-devils-advocate/package-devils-advocate-2026-12-17.md`.
