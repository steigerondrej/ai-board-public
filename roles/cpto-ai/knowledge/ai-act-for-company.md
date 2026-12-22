# AI Act for a company that uses AI
Verified: 2026-12-17 · Valid for: 6 months (until 2027-06-17; sooner if an AI act is adopted in the Czech Republic or the regulation changes again) · Sources: [1]–[16]
Context: A small Czech company (services, dozens of employees and part-timers) that **deploys** AI (ready-made tools, chatbot, AI in HR or operations), not develops or sells it. Regulation (EU) 2024/1689 as amended by the Digital Omnibus on AI, Regulation (EU) 2026/1744 [1]. Does not apply to providers of general-purpose models, public institutions and banks (they have further obligations). GDPR is handled by `cfo-legal` (`roles/cfo-legal/knowledge/gdpr-controller.md`), employee monitoring under § 316 of the Labour Code by `coo-people` (`roles/coo-people/knowledge/labor-law-small-companies.md`), what to automate by `coo-processes` (`roles/coo-processes/knowledge/what-to-automate.md`).

## Rules and procedures
### Provider or deployer
- A **provider** develops an AI system or has it developed and places it on the market or puts it into service under its own name or brand; a **deployer** uses an AI system under its own authority. Purely personal non-professional use does not count [12].
- Not every piece of software is an AI system: rules written only by people, an ordinary spreadsheet without AI functions, database filtering or a dashboard with statistics and no recommendations do not meet the definition; what decides is the ability to infer (inference) [13].
- A deployer becomes the provider of a **high-risk** system when it puts its own name or brand on it, substantially modifies it, or changes its purpose so that an ordinary system becomes high-risk (e.g. a general chatbot starts sorting applicants) (Art. 25 para. 1 letters a)-c)) [4]. Then it bears the provider's obligations under Art. 16 [4].
- A company that has its own tool built on a model API and uses it under its own name is the provider of that tool, not just a deployer [12]. Ask about this for every "let's build it ourselves".
### AI literacy (Art. 4)
- Applies from **2 Feb 2025** [1][10]. After the Omnibus: providers and deployers **take measures to support** the AI literacy of their people and of those who use AI on their behalf, according to knowledge, context and the people affected; they do not have to guarantee a specific level for each individual [2][11].
- In practice: find out who uses which AI tools (even ChatGPT for texts or translations), explain the risks (making things up, data leaks), and for high-risk systems train the people who oversee them. No certificate, test or AI officer is required; an internal record of training is recommended [11].
- National authorities supervise Art. 4 from **2 Aug 2026**, the AI Office does not enforce it [11].
### Prohibited practices (Art. 5)
- Applies from **2 Feb 2025** to all systems regardless of when they were deployed; fines from **2 Aug 2025** [1][12]. The ban applies directly even where supervision does not yet work [12].
- **Emotion recognition in the workplace and in schools** is prohibited, except for medical or safety reasons (Art. 5 para. 1 letter f)) [3]. Outside the workplace and school it is high-risk (Annex III point 1 letter c)) and the deployer must inform the people affected (Art. 50 para. 3) [7][9][12].
- Commission guidelines (C(2025) 5052, approved 4 Feb 2025, formally 29 Jul 2025) [12]:
  - Emotions = happiness, sadness, anger, surprise, disgust, contentment and the like (the list is not closed, the examples also include anxiety and boredom); an "angry posture" counts too. **Fatigue and pain are not emotions**, detecting driver fatigue to prevent accidents is not covered by the ban.
  - A smile on its own is not emotion recognition; the conclusion "the employee is unhappy or angry at customers" from the face, gestures or a missing smile is.
  - It must involve biometric data (face, voice, body posture, keystroke style); sentiment from written text is not covered by the ban.
  - The workplace is interpreted broadly (including a car, a customer's apartment, a self-employed person, a part-timer) and includes **applicants during recruitment**. A call center monitoring employees' anger by camera and voice: prohibited.
  - The exception is narrow: health = CE-certified medical devices; safety = only life and health, not property. Measuring well-being, stress, burnout, motivation or job satisfaction is not covered by the exception. Data from a permitted exception must not be used to evaluate performance.
  - The ban applies to the deployer even if the supplier prohibited it in its terms.
- New bans from the Omnibus from **2 Dec 2026**: systems producing non-consensual sexual deepfakes and child abuse material; for the deployer only if it uses them for that [1][3][14].
- Fines (upper limits): prohibited practices up to **35M EUR or 7%** of turnover, breaches of Art. 26 and 50 up to **15M EUR or 3%**; for small and medium-sized companies the **lower** of the two amounts applies (Art. 99 para. 3, 4, 6) [8].
### Transparency (Art. 50)
- Applies from **2 Aug 2026** [1][10]. A chatbot must let people know they are talking to AI, unless it is obvious; formally this is an obligation of the system's provider (para. 1), so for the company's own chatbot it falls on the company [7][12].
- A deployer of a **deepfake** (image, audio, video) must state that the content was created or altered by AI; for clearly artistic and satirical works a mention that does not disrupt the work is enough (para. 4) [7].
- AI text published to inform the public on matters of public interest must be labeled, unless it went through human review and someone bears editorial responsibility for it (para. 4) [7]. A company's marketing text does not normally fall into this category. 🟡 We did not verify the interpretation of "matters of public interest" in the Commission guidelines.
- Information at the latest at the first contact, clear and accessible (para. 5) [7]. Machine-readable marking of generated content is an obligation of tool providers; for systems on the market before 2 Aug 2026 transitionally until **2 Dec 2026** [7][10].
### High-risk uses in employment (Annex III point 4)
- **Point 4 letter a):** recruitment and selection, targeting of job ads, sorting and filtering applications, evaluating applicants. **Letter b):** decisions on terms of work, promotion and termination, **allocating tasks based on behavior or personal traits**, **monitoring and evaluating performance and behavior** [9]. Applies also to part-timers and self-employed persons in a "work-related relationship" [9].
- **Deadline after the Omnibus: 2 Dec 2027** for Annex III, **2 Aug 2028** for AI in products under Annex I (Art. 113 letter c)) [1][10][14]. The original 2 Aug 2026 no longer applies. Verified in the Commission's consolidated text [1]; we did not open Regulation 2026/1744 itself on EUR-Lex (automatic download blocked).
- Deployer obligations from 2 Dec 2027 (Art. 26) [5]: use according to the provider's instructions (para. 1); assign oversight to people with competence, training and authority (para. 2); input data relevant and representative, if the company controls it (para. 4); monitor operation, interrupt on risk and report to the provider and the supervisor, a serious incident immediately (para. 5); keep automatic logs for **at least 6 months** (para. 6); **before deployment in the workplace, inform employee representatives and the affected employees** (para. 7); inform people about whom the system decides or helps decide (para. 11); use the provider's information for a DPIA under GDPR (para. 9).
- A **fundamental rights impact assessment (Art. 27)** is done only by public institutions, private entities providing public services, and deployers of credit scoring and insurance pricing (Annex III point 5 letters b) and c)) [6]. An ordinary company with AI in HR does not do it, but does a DPIA under GDPR (hand over to `cfo-legal`).
### Supervision and sanctions in the Czech Republic (as of 17 Dec 2026)
- On 9 Nov 2026 the government approved a draft act on artificial intelligence: **ČTÚ** (Czech Telecommunication Office) is the main supervisory authority and single point of contact, ČNB (Czech National Bank) and ÚOOÚ (data protection authority) in defined areas; if the problem is fixed within the deadline, the authority only issues a warning instead of misdemeanor proceedings [15].
- ČTÚ has had an AI supervision department since 1 Sep 2026, and will exercise its powers "after the relevant legislation is approved" [16]. 🟡 Status in the Chamber of Deputies not verified (we did not find the print number on psp.cz); we do not find the act in e-Sbírka as of today, so the national authority does not yet have a clear legal basis to fine. The bans nevertheless apply directly and the person affected can invoke them [12].

## Example: evaluating cleaning from photos and mood from a selfie
The company is considering: (1) AI evaluates the quality of cleaning from photos of the apartment after cleaning, (2) AI estimates the cleaner's mood from a selfie at the start of the shift, (3) both feed into pay.
- **Selfie and mood = prohibited right away** (Art. 5 para. 1 letter f)): the face is biometric data, mood is an emotion, the customer's apartment is a workplace [3][12]. The exception does not help: measuring well-being or motivation is not a medical or safety reason [12]. Up to 35M EUR or 7% (for a small company the lower of the two) [8]. Recommendation: drop it, do not pilot it. If it were only about fatigue for safety (e.g. driving a company car), the ban does not apply, but GDPR (biometrics) remains and the data must not go into pay [12].
- **Cleaning photos tied to pay = high-risk** (Annex III point 4 letter b), performance evaluation) [9]. Art. 26 obligations only from 2 Dec 2027 [1][5], but already now: AI literacy [2], a person approves every pay reduction, the cleaners know how the evaluation works. If the company builds the tool itself, it is the provider of a high-risk system with much broader obligations [4][12]; that is an argument for a ready-made tool or evaluation without AI.
- **GDPR and the Labour Code only:** photos of the apartment (the customer's personal belongings), selfies, employee evaluation, informing and monitoring under § 316. Hand over to `cfo-legal` and `coo-people`.

## How AI and automation uses this
- For every proposal, first: is it an AI system [13], are we a provider or a deployer [4][12], does it fall under Art. 5, Art. 50 or Annex III [3][7][9].
- Anything that infers mood, stress or satisfaction of people at work from the face, voice or typing (even of applicants) it flags as prohibited and does not recommend a pilot [12].
- For HR and operations involving people it states the deadline of 2 Dec 2027, but wants human oversight and informing people right away; it hands the legal assessment over to `cfo-legal` and `coo-people`.
- It takes deadlines from this chapter; when it is past its validity, it verifies Art. 113 and the Commission's timeline [1][10].

## Common mistakes
- Stating 2 Aug 2026 as the deadline for high-risk systems from Annex III; after the Omnibus it is 2 Dec 2027 [1].
- Thinking the Omnibus also postponed the bans or AI literacy; those apply from 2 Feb 2025 [1][11].
- Treating "mood evaluation" or an employee "wellbeing score" as the safety exception [12].
- Considering fatigue detection to be emotion recognition, or conversely facial sentiment to be "just a smile" [12].
- Relying on the supplier having prohibited workplace use in its terms [12].
- Forgetting applicants: the emotion ban applies in interviews too [12].
- Claiming that a small company does a fundamental rights impact assessment under Art. 27 [6].
- Writing that ČTÚ already fines in the Czech Republic; we do not see the AI act adopted as of 17 Dec 2026 [15][16].
- Calculating a small company's fine from the higher amount; the lower applies [8].

## Sources
[1] Evropská komise, AI Act Service Desk, čl. 113 nařízení (EU) 2024/1689, konsolidované znění k 27. 7. 2026 po nařízení (EU) 2026/1744 (Úř. věst. L 2026/1744; eur-lex.europa.eu automatické stažení odmítl), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113, accessed 2026-12-17
[2] Evropská komise, AI Act Service Desk, čl. 4 (ve znění Omnibusu), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4, accessed 2026-12-17
[3] Evropská komise, AI Act Service Desk, čl. 5, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5, accessed 2026-12-17
[4] Evropská komise, AI Act Service Desk, čl. 25, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-25, accessed 2026-12-17
[5] Evropská komise, AI Act Service Desk, čl. 26, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26, accessed 2026-12-17
[6] Evropská komise, AI Act Service Desk, čl. 27, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-27, accessed 2026-12-17
[7] Evropská komise, AI Act Service Desk, čl. 50, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50, accessed 2026-12-17
[8] Evropská komise, AI Act Service Desk, čl. 99 (ve znění Omnibusu), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-99, accessed 2026-12-17
[9] Evropská komise, AI Act Service Desk, příloha III, https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3, accessed 2026-12-17
[10] Evropská komise, AI Act Service Desk, Timeline for the implementation of the EU AI Act (zohledňuje Omnibus), https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act, accessed 2026-12-17
[11] Evropská komise, AI Literacy: Questions & Answers, aktualizace 26. 11. 2026, https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers, accessed 2026-12-17
[12] Evropská komise, Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689, C(2025) 5052 final, 29. 7. 2025 (zveřejněno 4. 2. 2025), odst. 14–16, 34, 239–263, 429–431, https://ai-act-service-desk.ec.europa.eu/sites/default/files/2026-01/guide-prohibited_en.pdf, accessed 2026-12-17
[13] Evropská komise, Guidelines on the definition of an artificial intelligence system, C(2025) 5053 final, 29. 7. 2025 (zveřejněno 6. 2. 2025), odst. 40–47, https://ai-act-service-desk.ec.europa.eu/sites/default/files/2026-01/guide-definition_en.pdf, accessed 2026-12-17
[14] Evropský parlament, tisková zpráva AI Act: deal on simplification measures, ban on “nudifier” apps, 7. 5. 2026, https://www.europarl.europa.eu/news/en/press-room/20260427IPR42011/ai-act-deal-on-simplification-measures-ban-on-nudifier-apps, accessed 2026-12-17
[15] MPO, tisková zpráva Vláda podpořila rozvoj umělé inteligence zřízením nové rady a schválením návrhu zákona, 9. 11. 2026, https://mpo.gov.cz/cz/rozcestnik/pro-media/tiskove-zpravy/vlada-podporila-rozvoj-umele-inteligence-zrizenim-nove-rady-a-schvalenim-navrhu-zakona--295239/, accessed 2026-12-17
[16] ČTÚ, tisková zpráva ČTÚ od září posiluje dohled nad umělou inteligencí, 31. 8. 2026, https://ctu.gov.cz/tiskova-zprava-ctu-od-zari-posiluje-dohled-nad-umelou-inteligenci-nove-oddeleni-povede-anna, accessed 2026-12-17
