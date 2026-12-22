# Contracts, SLAs and Supplier Dependence
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[8]
Context: When the booking system or SMS gateway goes down, a cleaning company can't take orders and clients don't get reminders. The role must be able to read an SLA, recognize dependence on a single supplier and have an exit ready.

## Rules and procedures
### SLA and availability
- A booking system is typically SaaS, one of the three cloud models in the NIST definition (SaaS, PaaS, IaaS) [2].
- Availability is measured monthly: Google Compute Engine guarantees ≥ 99.9% for a single instance and ≥ 99.99% for multiple zones [1].
- Conversion to downtime for a 30-day month (720 h): 99.9% = 43 min, 99.5% = 3.6 h, 99% = 7.2 h; for a 31-day month, 99.5% = 3.7 h [product].
- Credit for missing the target at Google: 10% of the monthly payment below 99.9%, 25% below 95%, 100% below 90% (single instance); the credit is a cap, not compensation for damages [1].
- The credit does not arrive on its own: the customer must file a claim within 60 days and document the outage times, otherwise the entitlement expires; the credit is deducted from future payments [1].
- The incident response time (e.g. critical error within 1 h, regular one within 1 business day) should be in the contract separately from availability [product].
### Dependence on a single supplier (lock-in)
- ENISA rates lock-in as a high-probability risk and high overall; with SaaS the data is typically in the provider's own schema, and without a ready-made export the customer must develop their own program to extract the data [3].
- ENISA warns that a provider's bankruptcy or takeover can lead to sudden changes in terms, and with an expensive migration even to the customer's collapse [3].
### Data Act: the right to switch cloud provider
- Regulation (EU) 2023/2854 applies from 12 Sep 2025 [4].
- Deadlines (Art. 25): notice period for starting the switch max. 2 months, transitional period max. 30 calendar days (the customer may extend it once), if technically unfeasible the provider notifies within 14 working days and extends up to 7 months, data must remain available for retrieval for at least 30 days after the switch [5].
- Charges (Art. 29): 11 Jan 2024 to 11 Jan 2027 only costs directly linked to the switch, from 12 Jan 2027 no charges for switching or for outgoing data transfer [4][5].
- Applies to providers regardless of size and also to SaaS; custom-built services are exempt only partially (Art. 31), export in a machine-readable format must be offered even so [5].
### Personal data processor (GDPR Art. 28)
- The booking system, SMS gateway and payroll accountant process personal data on behalf of the company, so they are processors; the company may use only processors with sufficient guarantees of technical and organizational measures (Art. 28 para. 1) [6].
- A further processor only with prior specific or general written authorization; with a general one the processor must report changes so that an objection can be raised (Art. 28 para. 2) [6].
- The contract must state the subject matter, duration, nature and purpose of processing, type of data and categories of persons, and bind the processor to: (a) act only on documented instructions, (b) confidentiality, (c) security under Art. 32, (d) rules for subprocessors, (e) help with data subjects' rights, (f) help with Art. 32-36, (g) delete or return the data after the end, (h) information and audits [6].
- The EDPB issued Guidelines 07/2020 on the concepts of controller and processor (final version 7 Jul 2021) [7].
### Notice periods and renewals
- An open-ended contract with repeated performance can be terminated at the end of a quarter with a notice period of at least 3 months, unless the parties agreed otherwise (§ 1999 of the Civil Code, OZ) [8].
- Contractual freedom applies between businesses (§ 1 para. 2 OZ), so automatic renewal and longer notice periods are commonly valid; I did not find a general statutory rule for automatic renewal of B2B contracts 🟡 from general knowledge, unverified [8].

## How Suppliers and partners uses this
- Keeps a register of 6 suppliers: contract end, notice period, the latest date to give notice, and a reminder 30 days ahead so the contract does not roll into an automatic renewal [8][product].
- For the booking system and SMS gateway it checks the SLA (availability, response time, credits) and after every outage over 1 h prepares a basis for the COO for a credit claim within 60 days [1].
- Once every six months it tests a data export from the booking system (clients, jobs, history) and verifies that it can be opened outside the system; from 12 Jan 2027 it also checks that leaving does not cost a fee [3][4].
- Checks that there is a processing agreement with points (a) to (h) with the booking system, SMS gateway and payroll accountant; missing points it hands to the lawyer, it signs nothing itself [6].
- For each critical supplier it has a one-page plan B: who is the backup, how long the switch takes, what to do on the first day of an outage (e.g. SMS by hand from a phone, orders into a shared spreadsheet) [product].

## Common mistakes
- Taking 99.5% as "almost always"; it is up to 3.6 h of downtime a month, possibly on a Monday morning [product].
- Expecting the credit to arrive automatically; without a claim within 60 days it expires [1].
- Testing the data export only when the company is already leaving the supplier [3].
- Having only an invoice from the payroll accountant without a processing agreement under Art. 28 [6].
- Tracking the notice period by the statute when the contract between businesses sets a different one [8].

## Sources
[1] Google Cloud, Compute Engine Service Level Agreement, https://cloud.google.com/compute/sla, accessed 2026-12-17
[2] Mell, P., Grance, T., NIST SP 800-145 The NIST Definition of Cloud Computing, 2011, https://csrc.nist.gov/pubs/sp/800/145/final, accessed 2026-12-17
[3] ENISA, Cloud Computing: Benefits, risks and recommendations for information security, 2009, https://www.enisa.europa.eu/publications/cloud-computing-risk-assessment, accessed 2026-12-17
[4] Evropská komise, Data Act explained, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, accessed 2026-12-17
[5] Bundesnetzagentur, Data processing services and provider switching (Data Act), https://www.bundesnetzagentur.de/EN/Areas/Digitalisation/DataAct/background/3-provider/artikel.html, accessed 2026-12-17
[6] Nařízení (EU) 2016/679 (GDPR), čl. 28, znění 27. 4. 2016, https://www.legislation.gov.uk/eur/2016/679/article/28/2016-04-27, accessed 2026-12-17
[7] EDPB, Guidelines 07/2020 on the concepts of controller and processor in the GDPR, 2021, https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-072020-concepts-controller-and-processor-gdpr_en, accessed 2026-12-17
[8] Zákon č. 89/2012 Sb., občanský zákoník, § 1, 1999, https://www.zakonyprolidi.cz/cs/2012-89, accessed 2026-12-17
