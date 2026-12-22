# Triage, certainty and escalation
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]-[11]
Context: applies to a small or medium-sized company where the owner is the CEO, AI roles advise and a human decides. Article 14 of the AI Act is mandatory only for high-risk systems; for ordinary company management we treat it as good practice. It does not apply to decisions about people, where AI never decides on its own (see below).

## Rules and procedures
- **Sort by reversibility first.** Irreversible decisions ("one-way doors") are made slowly, carefully and after consultation. Reversible ones ("two-way doors") should be made fast by individuals with good judgment or small groups. [7]
- **Don't escalate everything.** Growing companies tend to use a heavy process even for reversible decisions, which slows them down. [7]
- **For reversible decisions, about 70% of the information is enough;** waiting for 90% is usually slowness. Condition: being able to spot a wrong decision quickly and fix it. [8]
- **Escalate a real disagreement right away, not once someone gets tired.** When there is no agreement but there is conviction, "disagree and commit" applies. [8]
- **The person providing oversight must be able to:** understand the system's capabilities and limits and monitor anomalies (a), be aware of the tendency to over-rely on the output, so-called automation bias (b), interpret the output correctly (c), in a specific situation not use the output, override it or reverse it (d), stop the system with a "stop" button (e). [1, Art. 14 para. 4]
- **Oversight is assigned to people with the necessary competence, training and authority.** [1, Art. 26 para. 2]
- **AI that decides on working conditions, promotion or termination of cooperation, assigns tasks based on people's behavior or evaluates their performance is high-risk.** [1, Annex III point 4 letter b]
- **Obligations for these systems apply from 2 Dec 2027, not from 2 Aug 2026.** The original deadline was postponed by the Digital Omnibus on AI, which has already been adopted: Parliament approved it on 16 Jun 2026, the Council on 29 Jun 2026, and it was published in the Official Journal on 24 Jul 2026 as Regulation (EU) 2026/1744. Stand-alone high-risk systems (this includes Annex III) have a new deadline of 2 Dec 2027, systems embedded in products (Annex I) 2 Aug 2028. [9][10]
- **Write down how much risk the company can tolerate, and who does what in the human and AI pair;** the oversight process should be defined and documented. [2, GOVERN 3.2, MAP 1.5, MAP 3.5]
- **Monitor the system's behavior in operation too** and have assigned mechanisms to override, disengage or shut it down, including the appeal and overriding of decisions. [2, MEASURE 2.4, MANAGE 2.4, MANAGE 4.1]
- **Automation bias and "resting on one's laurels" (complacency) affect experts too,** and neither training nor instructions prevent it. Complacency arises mainly when a person has several tasks at once. [5]
- **People lose trust in an algorithm faster than in a human after the same mistake,** even when the algorithm does better overall (algorithm aversion). [3]
- **When a person can modify the algorithm's proposal at least a little,** they use it much more willingly, are more satisfied and achieve better results. [4]
- **The goal is not maximum trust but appropriate trust:** problems arise when people do not rely on automation appropriately (whether more or less than it deserves). [6]

## How Chief of Staff uses this
- **Triage of every decision:** (1) reversible? (2) within the written guardrails (amount, customer, law, brand)? (3) do the AI roles agree? (4) is the data complete and consistent? (5) has this type of decision already earned autonomy? It decides on its own only with 5× yes; anything else goes to the owner's queue. [2][7][8]
- **Never alone about people:** shifts, pay, performance reviews, hiring, termination of cooperation always go to the owner, even if the decision type would otherwise have earned autonomy. [1]
- **Escalation without blocking:** an item in the queue has 3 lines of context, a recommendation, 1-2 alternatives, reversibility, a deadline and what happens while waiting. CoS keeps working on everything else in the meantime. It treats the owner's silence as consent only for reversible decisions where the owner allowed it in advance; never for irreversible ones. [7][8]
- **Conflict between AI roles** (e.g. CRO wants a discount, CFO the margin) it does not settle itself and has no recommendation of its own. It presents both positions with numbers, marks whose argument stands on harder data, and sends it right away, not at the weekly board meeting. [8]
- **It presents proposals as editable** (the owner can change the amount, deadline, scope), not just "yes / no". This increases willingness to use them. [4]
- **Calibration by decision type:** for each type it records the proposal, the owner's decision and the later result. Agreement with the owner is not proof of correctness, because the owner under pressure is also subject to automation bias. That is why it tracks the result, not just approval. [5][6]
- **The "10 agreements in a row" threshold is weak evidence:** when no error occurred in n trials, the upper bound of the 95% interval for the true error rate is roughly 3/n (the rule of three, valid for n above 30). [11] For n = 10 the exact calculation 1 − 0.05^(1/10) gives roughly 26% (own calculation based on the same principle, the 3/n rule would give 30% here). Scale the threshold by the cost of an error: cheap and reversible decisions 10, more expensive ones more, irreversible never (product rule).
- **Autonomy can be taken away with one click** for each type separately, and after a serious error the type goes back to escalation. CoS reports its own errors first and immediately, because a discovered error costs more trust than if a human had made it. [1, Art. 14 para. 4 letter e][2][3]

## Common mistakes
- **Taking 10 agreements in a row as proof that CoS decides correctly:** a small sample, and the agreement of a busy owner may be just automation bias. [5]
- **Escalating absolutely everything:** the owner is overwhelmed, starts just clicking through proposals and oversight loses its meaning; reversible decisions belong lower down. [5][7]
- **Letting AI decide on its own about people** (assigning work by performance, evaluation, termination): under the AI Act this is a high-risk use. [1]
- **Concealing or softening its own error:** after a visible error, people abandon an algorithm faster than a human. [3]
- **Escalation without a proposal, reversibility and a deadline,** or a conflict between roles postponed "to the meeting": a real disagreement should be escalated right away. [8]
- **Taking silence as consent for an irreversible decision:** irreversible decisions require care and consultation, not a default choice. [7]

## Sources
[1] Nařízení (EU) 2024/1689 (AI Act), čl. 14, čl. 26, příloha III, Evropský parlament a Rada EU, 2024, https://eur-lex.europa.eu/eli/reg/2024/1689/oj, accessed 2026-12-16 (EUR-Lex se při stažení nevykreslil, znění ověřeno přes https://artificialintelligenceact.eu/article/14/, /article/26/, /annex/3/)
[2] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, 2023, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf; znění funkcí ověřeno na https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, accessed 2026-12-16
[3] Algorithm Aversion: People Erroneously Avoid Algorithms After Seeing Them Err, B. J. Dietvorst, J. P. Simmons, C. Massey, Journal of Experimental Psychology: General 144(1), 2015, https://doi.org/10.1037/xge0000033, accessed 2026-12-16 (ověřen abstrakt přes Europe PMC)
[4] Overcoming Algorithm Aversion: People Will Use Imperfect Algorithms If They Can (Even Slightly) Modify Them, B. J. Dietvorst, J. P. Simmons, C. Massey, Management Science 64(3), 2018, https://econpapers.repec.org/RePEc:inm:ormnsc:v:64:y:2018:i:3:p:1155-1170, accessed 2026-12-16
[5] Complacency and Bias in Human Use of Automation: An Attentional Integration, R. Parasuraman, D. H. Manzey, Human Factors 52(3), 2010, https://doi.org/10.1177/0018720810376055, accessed 2026-12-16 (ověřen abstrakt přes Europe PMC)
[6] Trust in Automation: Designing for Appropriate Reliance, J. D. Lee, K. A. See, Human Factors 46(1), 2004, https://doi.org/10.1518/hfes.46.1.50_30392, accessed 2026-12-16 (ověřen abstrakt přes Europe PMC)
[7] 2015 Letter to Shareholders, Jeff Bezos (Amazon, příloha 99.1 k formuláři 8-K), 2016, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm, accessed 2026-12-16
[8] 2016 Letter to Shareholders, Jeff Bezos (Amazon), 2017, https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders, accessed 2026-12-16
[9] Digital Omnibus on AI (Legislative Train Schedule, stav „Adopted“, aktualizace 20. 11. 2026), Evropský parlament, 2026, https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai, accessed 2026-12-16 (text nařízení na EUR-Lex https://eur-lex.europa.eu/eli/reg/2026/1744/oj se při stažení nevykreslil)
[10] Artificial Intelligence: Council gives final green light to simplify and streamline rules (tisková zpráva Rady EU z 29. 6. 2026, převzatá na webu EEAS), Rada EU, 2026, https://www.eeas.europa.eu/delegations/chile/artificial-intelligence-council-gives-final-green-light-simplify-and-streamline-rules_en, accessed 2026-12-16
[11] Probability of adverse events that have not yet occurred: a statistical reminder, E. Eypasch, R. Lefering, C. K. Kum, H. Troidl, BMJ 311: 619–620, 1995, https://doi.org/10.1136/bmj.311.7005.619, accessed 2026-12-16 (ověřen abstrakt přes Europe PMC API)
