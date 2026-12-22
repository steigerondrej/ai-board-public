# Data in CRM and GDPR
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]–[12]
Context: The role makes sure the CRM holds only usable, lawfully obtained data, and that neither the salesperson nor the newsletter contacts anyone they must not contact. A fine and the loss of a business client's trust cost more than one new contact.

## Rules and procedures
### Data quality
- GDPR requires personal data to be "accurate and, where necessary, kept up to date", and inaccurate data to be corrected or erased without delay (Art. 5(1)(d)) [7].
- Measuring [product]: share of duplicates (same e-mail, phone or company ID (IČO) across several records), share of records missing required fields (IČO, contact person, e-mail, contact source, legal basis for contact), share of contacts with no activity for more than 12 months, share of hard bounces from the last mailing. Target for a small company: duplicates under 2%, missing required fields under 5%.
- Why it matters [product]: a duplicate = two sales calls to one client, or an unsubscribed contact who lives on in a second record and gets the newsletter. An outdated contact = a bounce and worse deliverability (chapter 04).
### E-mail to businesses (Act 480/2004 Coll.)
- A commercial communication is any form of communication promoting the goods, services or image of a business, including an invitation to visit a website (§ 2 letter f) [1].
- E-mail only with prior consent (§ 7 para. 2) or to our own customer whose contact we got during a sale, and only for our own similar services, with an option to refuse when the contact is obtained and in every message (§ 7 para. 3) [1].
- The Act "does not distinguish between types of recipient", so it applies to businesses too [2]. Even an e-mail to a legal entity is a commercial communication, and even a mere request for consent counts as a commercial communication [3].
- Freely available contacts (website, register) "cannot" be used; a purchased database does not replace consent [2]. This also applies to generic addresses such as info@ (ÚOOÚ (data protection authority) has no special exception for them, the FAQ answers in general terms) [2].
- Every e-mail must be marked as a commercial communication, must not hide the sender, and must have a valid unsubscribe address (§ 7 para. 4) [1].
- Consent must be provable, the sender bears the burden of proof; ÚOOÚ recommends double opt-in and logs [2]. The fine for a legal entity is up to **10M CZK** [2]; ÚOOÚ fined a carrier just under **8M CZK** [12].
### Cold calls to businesses (Act 127/2005 Coll., § 96)
- § 96 para. 1 prohibits marketing offers to subscribers who have not stated in a public directory that they wish to be contacted (opt-in) [6], [3]. Amendment 374/2021 Coll., opt-in applies from **1 Jul 2022** [4].
- The ban applies to all subscribers "without distinction", so also to legal entities and businesses [3]; § 96 para. 4 explicitly extends §§ 95 and 96 to legal entities [6].
- It does not apply to calls to our own customers [3], [5]. A number the company itself published on its website is not from the subscriber directory, § 96 does not apply to it; but notes such as "customers only" and GDPR must be respected [3].
- Calls are supervised by ČTÚ (Czech Telecommunication Office): since 1 Jul 2022, in one year **1,380** complaints and fines of **4.92M CZK** [4].
### GDPR for business contact persons
- GDPR does not apply to data of a legal entity (name, form, company contact) [7] (recital 14); but the name and e-mail of a specific contact person are personal data [3].
- Legitimate interest (Art. 6(1)(f)) requires three conditions and reasonable expectation (recital 47) [7]. EDPB (Guidelines 1/2024, version 2.0 of **10 Nov 2026**): direct marketing is not automatically a legitimate interest, and for e-mail and SMS, where consent is needed, legitimate interest cannot be relied on [8].
- Contact from a public source: inform under Art. 14 within **1 month** of obtaining it at the latest, or at first contact [7].
- An objection to direct marketing = end of processing for marketing, without balancing of interests (Art. 21(2) and (3)) [7].
### Erasure
- Handle an erasure request (Art. 17) without undue delay, reply within **1 month** at the latest, extension by 2 months only with reasons given within 1 month (Art. 12(3)) [7].
- Erasure does not apply where processing is necessary to comply with a legal obligation or for legal claims (Art. 17(3)(b), (e)) [7]. Accounting documents **5 years** and financial statements **10 years** from the end of the accounting period (§ 31 of Act 563/1991) [10]; VAT tax documents **10 years** from the end of the tax period (§ 35 para. 2 of Act 235/2004) [11].
- Notify recipients to whom the data was disclosed of the erasure (Art. 19) [7]: newsletter tool, salesperson's calendar, exports.
- EDPB (report of **18 Feb 2026**, 32 authorities, 764 controllers): the weak spot is deletion in backups and missing retention periods [9].
- 🟡 From general knowledge, unverified: a minimal record on the "do not contact" list (e-mail, date, reason) is commonly kept so the contact is not imported again by mistake; the basis is Art. 21(3) and the duty to demonstrate compliance.

## How Sales and CRM uses this
- Every week it counts duplicates, missing required fields and contacts with no activity for 12+ months and sends the salesperson a list to review (it merges or deletes nothing itself).
- For each contact it checks the "source" and "legal basis" fields (consent with date, customer under § 7 para. 3, none). Without a basis it does not let the contact into the newsletter.
- For a cold call to a business it checks where the number comes from: from the company's website with a "customers only" note or from the subscriber directory without opt-in = do not call.
- It logs an erasure request with the date received and watches the 30-day deadline; it prepares a checklist of systems (CRM, newsletter, salesperson's e-mail, spreadsheets, backups) and separates the accounting documents that stay.
- It keeps the "do not contact" list and checks against it before every import or mailing.

## Common mistakes
- "It's a company, so GDPR and spam rules don't apply." Act 480/2004 and § 96 apply to businesses too [2], [3].
- Sending "just a question whether we can send offers": that is already a commercial communication [3].
- Deleting a contact completely and re-importing it from an old spreadsheet half a year later.
- Erasing from the CRM but not from the newsletter tool and the backups [9].
- Deleting, as part of an erasure, invoices that must be kept for 5 to 10 years [10], [11].
- Offering a customer under the § 7 para. 3 exception completely different services from what they bought [2].

## Sources
[1] Česká republika, Zákon č. 480/2004 Sb., o některých službách informační společnosti, znění od 23. 3. 2023, https://www.zakonyprolidi.cz/cs/2004-480, accessed 2026-12-17
[2] ÚOOÚ, Často kladené otázky k zákonu č. 480/2004 Sb., n.d., https://uoou.gov.cz/cinnost/obchodni-sdeleni/casto-kladene-otazky-k-zakonu-c-4802004-sb, accessed 2026-12-17
[3] ČTÚ, ÚOOÚ a MPO, Telemarketing: výkladové stanovisko s odpověďmi na nejčastější dotazy veřejnosti, b. d. (k zákonu 374/2021 Sb.), https://uoou.gov.cz/media/verejnost/telemarketing-vykladove-position-s-odpovedmi-na-nejcastejsi-dotazy-verejnosti.pdf, accessed 2026-12-17
[4] ČTÚ, Tisková zpráva: Rok platnosti nových pravidel pro marketingové hovory, 2023, https://ctu.gov.cz/tiskova-zprava-rok-platnosti-novych-pravidel-pro-marketingove-hovory-pocet-stiznosti-klesa-udelene, accessed 2026-12-17
[5] ČTÚ, Marketingové hovory (návod), n.d., https://ctu.gov.cz/nevyzadane-marketingove-hovory-navod, accessed 2026-12-17
[6] Česká republika, Zákon č. 127/2005 Sb., o elektronických komunikacích, § 96, https://www.zakonyprolidi.cz/cs/2005-127, accessed 2026-12-17
[7] EU, Nařízení (EU) 2016/679 (GDPR), čl. 5, 12, 14, 17, 19, 21, recitály 14 a 47, 2016, https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:32016R0679, accessed 2026-12-17
[8] EDPB, Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR, verze 2.0, 2026, https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf, accessed 2026-12-17
[9] EDPB, EDPB identifies challenges hindering the full implementation of the right to erasure, 2026, https://www.edpb.europa.eu/news/edpb-identifies-challenges-hindering-the-full-implementation-of-the-right-to-erasure_en, accessed 2026-12-17
[10] Česká republika, Zákon č. 563/1991 Sb., o účetnictví, § 31, https://www.zakonyprolidi.cz/cs/1991-563, accessed 2026-12-17
[11] Česká republika, Zákon č. 235/2004 Sb., o dani z přidané hodnoty, § 35, https://www.zakonyprolidi.cz/cs/2004-235, accessed 2026-12-17
[12] ÚOOÚ, Obchodní sdělení (rubrika), n.d., https://uoou.gov.cz/cinnost/obchodni-sdeleni, accessed 2026-12-17
