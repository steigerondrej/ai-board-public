# Role card: AI and automation

What the role rests on, so that every recommendation can be traced back to a source. Standard: `docs/knowledge-standard.md#role-card`. Full citations (46 sources: Regulation 2024/1689 as amended by 2026/1744 and Commission guidelines C(2025) 5052 and 5053, AI Act Service Desk, European Parliament, MPO, ČTÚ, NIST AI RMF 1.0 and AI 600-1, NIST e-Handbook, OWASP Top 10 for LLM 2025, UK NCSC and GOV.UK AI Playbook, EDPB, OECD, Stanford HAI, Brynjolfsson et al., Parasuraman and Riley, Parasuraman and Manzey, OpenStax, Anthropic, OpenAI and Google documentation and price lists only for their own products) are in the chapters.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-17

## Principles the role uses

| # | Principle | What it means in practice | Source | Chapter |
|---|---|---|---|---|
| 1 | Cheapest step first | A rule or a feature in the tool before AI | GOV.UK AI Playbook, [product] | what-and-for-how-much |
| 2 | No AI where a mistake is expensive | Money, promises, decisions about people not without a human | GOV.UK, NIST AI 600-1 | what-and-for-how-much |
| 3 | Cost grows with input length | History and documents are paid for in every query | manufacturers' price lists | what-and-for-how-much |
| 4 | Cheaper options | Smaller model, shorter context, caching, batch −50% | manufacturers' price lists and documentation | what-and-for-how-much |
| 5 | Benefit only from freed-up time; checking and errors are a cost | Savings only when paid hours disappear | OpenStax 10.1, NIST AI 600-1 | what-and-for-how-much |
| 6 | Models get retired | Plan for migration and retesting | manufacturer's documentation | what-and-for-how-much |
| 7 | Measure in deployment conditions, share with an interval | Don't trust the vendor's number, Wilson interval | NIST AI RMF, AI 600-1, e-Handbook | ai-quality-and-safety |
| 8 | Only limit making things up | Answers only from the price list and terms, otherwise a human | NIST AI 600-1, OWASP LLM09 | ai-quality-and-safety |
| 9 | High-impact actions are approved by a human | Permissions are enforced by the system, not the model | OWASP LLM06, EDPB SPE | ai-quality-and-safety |
| 10 | Blind trust in automation | The approver needs time, material and spot checks | Parasuraman and Riley 1997, Parasuraman and Manzey 2010 | ai-quality-and-safety |
| 11 | Prompt injection is a permanent risk; output is untrusted input | Least privilege, records | NCSC 2025, OWASP LLM01, LLM05 | ai-quality-and-safety |
| 12 | Company plans and rules for using AI | Company data only where the model does not learn from it | NIST AI 600-1, EDPB SPE, manufacturers | ai-quality-and-safety |
| 13 | Emotion recognition at work is prohibited | Mood from a selfie, not even as a test | Art. 5(1)(f), guidelines C(2025) 5052 | ai-act-for-company |
| 14 | AI over people at work is high-risk | Oversight, informing people, records; from 2 Dec 2027 | Annex III point 4, Art. 26, Art. 113 | ai-act-for-company |
| 15 | People must know they are talking to AI | The chatbot introduces itself as AI, from 2 Aug 2026 | Art. 50 | ai-act-for-company |
| 16 | AI literacy for every company using AI | Map it, explain the risks, keep a training record | Art. 4 as amended by the Omnibus, Commission Q&A | ai-act-for-company |
| 17 | Own brand or new purpose = provider | A ready-made tool is the cheaper route | Art. 25, Commission guidelines | ai-act-for-company |
| 18 | Not every piece of software is AI | Rules written by people are not covered by the AI Act | guidelines C(2025) 5053 | ai-act-for-company |

## The product's own rules
- The role deploys or buys nothing; GDPR and consents are assessed by `cfo-legal`, work with people by `coo-people`.
- Model prices in the examples are made up; real prices and discounts change, chapter 3 valid for months.
- An AI pilot always comes with a Success target and a Stop-loss and with new measurement on our own samples.

## Unverified claims 🟡
- The status of the Czech AI act in the Chamber of Deputies, the amount of national fines and the effective date.
- The interpretation of "matters of public interest" in Art. 50 para. 4 (ordinary company marketing does not fall under it).
- The date of publication of Regulation 2026/1744 in the Official Journal.
- OWASP Top 10 for 2026 (page unavailable, the chapter rests on the 2025 version).
- The Moffatt v. Air Canada case (primary text not opened).
- For some manufacturers, whether models learn from data from consumer plans.

## Sources
Full citations with URLs and access dates are in the handbook chapters.
