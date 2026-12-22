# AI Quality and Safety
Verified: 2026-12-17 · Valid for: 6 months (until 2027-06-17) · Sources: [1]-[16]
Context: A small or medium-sized company that deploys or buys ready-made AI (a chatbot for customers, an assistant for employees, an agent with access to systems) and does not develop its own model. It does not count as a legal assessment (GDPR, contracts, and the AI Act are assessed by other roles) or apply to high-risk uses under the AI Act, where the obligations are stricter.

## Rules and procedures
### Measuring quality on your own data
- AI performance is measured and documented in conditions similar to the real deployment, and the measurement is documented [2]. Tests on general sets (benchmarks, exams for people) do not guarantee that the system will be reliable in a specific company; the lab and real operation differ, also because of sensitivity to prompt wording [1].
- That is why we do not trust the vendor's number: they measured on their data, not on ours [1][2]. Test set = real cases from the company (customer queries, emails, orders), including hard and edge cases, with the correct answer written in advance [product].
- Each case is placed in one of three categories: **correct**, **wrong** (harmless error, inaccuracy, bad tone), **dangerously wrong** (wrong price, terms, promise, invented service, data leak, action without authorization). What decides is the number of dangerous ones, not the average accuracy [product].
- A share from a small sample has large uncertainty, so it is always reported with an interval. The Wilson interval does not give impossible values (below 0%) and is more accurate for small samples than the usual formula p ± z·√(p(1−p)/n) [3]. Calculation: center = (p + z²/2n) / (1 + z²/n), radius = z·√(p(1−p)/n + z²/4n²) / (1 + z²/n), for 95% z = 1.96 [3].
- As a rough guide: 50 cases give an interval about ±10 percentage points wide, 500 cases about ±2-3 points (calculation [product]). For the "launch or not" decision, 50-100 cases are enough, but not for comparing two similarly good variants [product].
- The model and results are re-evaluated after every change (a different model, a new version, an edited prompt, new source materials, a new area of use) [1]. The system's behavior is also monitored in operation [2]. Product rule: the same test set before and after every change, the result goes into the record [product].
- Comparison with a human: an experienced employee solves the same set too. AI is compared with their result and cost, not with 100% [product].
### Making things up (hallucinations) and how to limit it
- Making things up (confabulation) = the model confidently delivers wrong or false content. It is a natural consequence of how generative models work (they predict the next word), so it cannot be fully eliminated [1]. The risk arises when people believe the confident answer and act on it [1].
- Mitigation: base answers on verified materials (price list, terms and conditions, service offer) by searching them (RAG), verify key data automatically, leave a check to a human for important content, and tell users that AI is answering and where it may be wrong [9].
- The company should write down which queries the chatbot must refuse to answer [1]. Product rule: what is not in the source materials, the chatbot does not confirm; it says it does not know and hands the query to a human. It never makes up a price, discount, date, or exception to the terms [product].
- For unclear, wrong, or potentially harmful outputs there should be a clear handover procedure (escalation) [11].
### Human in the process
- A human approves high-impact actions before they are carried out; permissions should be enforced in the target system, not rely on the model itself knowing what it is allowed to do [8]. The AI gets only the tools and access that the task really needs, ideally read-only [8].
- Where the model's output can have a legal or significant impact on a person, a qualified human should enter the decision, and high-risk outputs should be marked for mandatory review before action [11].
- Product rule: never without a human: money (payments, refunds, discounts, prices), promises to customers outside the valid terms, and decisions about people (hiring, evaluation, ending cooperation) [product].
- Blind trust in automation (automation bias): people rely on automation more than it deserves and stop checking it; excessive or insufficient trust leads to errors, and a sensible system and training design helps [14]. It affects laypeople and experts, individuals and teams, and training or an instruction alone does not stop it [15]. With generative AI it is made worse by confident answers and it amplifies the risk of making things up [1].
- That is why "a human approves it" is not enough: the approver must have time, source material to verify against, and responsibility; approved cases are also checked at random [product]. Roles and responsibilities in oversight of AI should be set in writing [2].
- Logs: store inputs, outputs, and tool calls, and monitor failed attempts, which may signal an attack [10]. Monitoring and limiting the number of actions will not prevent harm, but will reduce it [8].
### Security: OWASP Top 10 for LLM applications
- The current published version is 2025: LLM01 prompt injection, LLM02 sensitive information disclosure, LLM03 supply chain, LLM04 data and model poisoning, LLM05 improper output handling, LLM06 excessive agency, LLM07 system prompt leakage, LLM08 vector database weaknesses, LLM09 misinformation, LLM10 unbounded consumption [4]. 🟡 The OWASP website menu links to a 2026 version, the page did not exist at the time of verification.
- **Prompt injection:** user input (direct) or content the model reads (web, file, email; indirect) changes its behavior. Neither RAG nor fine-tuning fully removes it [5]. The model cannot separate data from instructions, so the risk apparently can never be fully removed; the goal is to reduce the probability and impact. When the system cannot tolerate the residual risk, an LLM is the wrong choice [10]. Do not believe products that promise to "stop" prompt injection [10].
- **Sensitive data leakage:** the model can output personal data, company data, or access credentials. Restrictions in the system prompt can be bypassed by prompt injection, so filter data at input and give access by the principle of least privilege [6].
- **Excessive agency:** a harmful action is triggered by a wrong or manipulated model output. Causes: unnecessary functions, unnecessary permissions, unnecessary autonomy (nobody approves high-impact actions) [8].
- **Unreliable output:** the model's output is treated like input from an unknown user. Unverified output must not be sent to a database, browser, email template, or command line [7].
### Data in tools and shadow AI
- The provider may store queries and answers for debugging or improving the model, so sensitive data ends up in logs or training data [11]. For a tool, therefore, find out: does it learn from the data, how long does it keep it, who has access to it [11].
- OpenAI: business plans (Business, Enterprise, Edu) and the API do not train on customer data by default; the API keeps inputs and outputs for up to 30 days because of abuse [12]. Personal accounts (Free, Plus, Pro) have sharing for training turned on, it is turned off in Settings > Data controls (Improve the model for everyone), and rating an answer with a thumb can send the conversation to training even after turning it off [12].
- Anthropic: inputs and outputs of commercial products (Claude for Work, API) are not used for training by default [13]. Consumer plans are described by a different article, not verified.
- Shadow AI = employees use their own accounts and tools outside the company's oversight. The company should have written rules for using generative AI, including suppliers and external contractors [1]. Product rule: a list of approved tools on business plans, a list of data that is not entered into AI (personal data of customers and people, passwords, contracts, account numbers), and a simple way to ask for a new tool [product].
### Responsibility for a chatbot's promise
- OWASP gives as an example Air Canada, which lost a dispute because of wrong information from its chatbot [9]. The company is responsible for what its chatbot tells a customer, just as for the text on its website [product based on [9][16]].
- 🟡 Moffatt v. Air Canada, 2024 BCCRT 149 (14 Feb 2024): according to available citations, the tribunal rejected that the chatbot is a separate person responsible for itself, and awarded the customer roughly 812 CAD [16]. The primary text could not be opened; it is a small claims tribunal, not a precedent of a higher court.

## Worked example
A chatbot vendor claims 95% accuracy. The company checked 50 real conversations: 41 correct, 6 errors in price or terms, 3 invented services.
- Correct 41/50 = **82%**, Wilson 95% interval **69-90%** [3]. The upper bound is below 95%, our data do not confirm the vendor's promise (calculation [product]).
- All 9 errors are dangerous (price, terms, a nonexistent service = a promise the company is responsible for): **18%**, interval **10-31%**. Invented services alone 3/50 = 6%, interval 2-16%.
- At 1,000 conversations per month that means roughly **100-310 risky answers** per month (calculation [product]).
- What follows: do not launch like this. First limit answers to the price list and terms (RAG), quote the price and terms verbatim from the source, hand the unknown to a human [9]; then measure again on a new set of at least 100 conversations. Pilot criterion: 0 invented services and the upper bound of the interval of dangerous errors below an agreed limit [product]. For certainty around 95%, hundreds of cases would be needed (95/100 gives an interval of 89-98%).

## How AI and automation uses this
- For every AI proposal it asks for its own measurement: a set of real cases, three categories, a share with a Wilson interval, a comparison with a human [2][3] [product]. Without it, it writes "missing: measurement on a sample from the company".
- In the position it states what the AI may do on its own and what a human approves; money, promises, and decisions about people always go through a human [8][11] [product].
- For every tool with access to data or actions it goes through LLM01, LLM02, LLM05, and LLM06 [4]-[8] and proposes the smallest necessary permissions.
- For employee tools it verifies the plan and the training settings with the vendor [12][13]; it hands the legal assessment of personal data to `cfo-legal`, and monitoring of employees to `coo-people`.
- It does not deploy or switch off anything, it only recommends a pilot with a Success target and a Stop-loss.

## Common mistakes
- Taking the accuracy number from the vendor without measuring on your own data [1][2].
- Reporting a share from 30-50 cases without an interval, or calculating the interval with the usual formula, which comes out inaccurate for small samples [3].
- Counting only "correct / wrong" and overlooking that a few dangerous errors (price, promise) weigh more than dozens of harmless ones [product].
- Not measuring again after a change of model or prompt [1].
- Thinking that RAG or a good system prompt solves making things up and prompt injection [5][6][10].
- Giving an agent full permissions "just in case" and relying on the model to know what it must not do [8].
- Sending the model's output straight into a system or email without checking [7].
- Relying on a human to catch errors, without time, source material, and random checks [14][15].
- Letting employees use personal AI accounts with company data [11][12].
- Telling a customer that the company is not responsible for the chatbot's answer [9][16].

## Sources
[1] NIST, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1, červenec 2024 (kap. 2.2 Confabulation, 2.7 Human-AI Configuration, A.1 Limitations of Current Pre-deployment Test Approaches, akce MP-4.1-008, GV-3.2-003, GV-6.1-010), https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, accessed 2026-12-17
[2] NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, 2023, jádro (MEASURE 2.3, 2.4, 2.5, GOVERN 3.2), https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, accessed 2026-12-17
[3] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (Wilsonův interval pro podíl), https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, accessed 2026-12-17
[4] OWASP Gen AI Security Project, OWASP Top 10 for LLM Applications 2025 (přehled), https://genai.owasp.org/llm-top-10/, accessed 2026-12-17
[5] OWASP Gen AI Security Project, LLM01:2025 Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/, accessed 2026-12-17
[6] OWASP Gen AI Security Project, LLM02:2025 Sensitive Information Disclosure, https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/, accessed 2026-12-17
[7] OWASP Gen AI Security Project, LLM05:2025 Improper Output Handling, https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/, accessed 2026-12-17
[8] OWASP Gen AI Security Project, LLM06:2025 Excessive Agency, https://genai.owasp.org/llmrisk/llm062025-excessive-agency/, accessed 2026-12-17
[9] OWASP Gen AI Security Project, LLM09:2025 Misinformation, https://genai.owasp.org/llmrisk/llm092025-misinformation/, accessed 2026-12-17
[10] NCSC (UK National Cyber Security Centre), Prompt injection is not SQL injection (it may be worse), blog, prosinec 2025, https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection, accessed 2026-12-17
[11] I. Barbera pro EDPB (Support Pool of Experts), AI Privacy Risks & Mitigations: Large Language Models (LLMs), duben 2025, s. 30–31 a tabulka opatření k lidskému dohledu, https://www.edpb.europa.eu/system/files/2025-04/ai-privacy-risks-and-mitigations-in-llms.pdf, accessed 2026-12-17 (not an official EDPB position)
[12] OpenAI, Enterprise privacy at OpenAI (aktualizace 8. 1. 2026), https://openai.com/enterprise-privacy/ a Data Controls FAQ, https://help.openai.com/en/articles/7730893-data-controls-faq, accessed 2026-12-17
[13] Anthropic, Is my data used for model training? (Privacy Center, 18. 8. 2026), https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training, accessed 2026-12-17
[14] R. Parasuraman, V. Riley, Humans and Automation: Use, Misuse, Disuse, Abuse, Human Factors 39(2): 230–253, 1997, abstrakt https://doi.org/10.1518/001872097778543886 (přes Crossref), accessed 2026-12-17
[15] R. Parasuraman, D. H. Manzey, Complacency and Bias in Human Use of Automation: An Attentional Integration, Human Factors 52(3), 2010, abstrakt https://doi.org/10.1177/0018720810376055 (přes Crossref), accessed 2026-12-17
[16] 🟡 Civil Resolution Tribunal (Britská Kolumbie), Moffatt v. Air Canada, 2024 BCCRT 149, 14. 2. 2024, https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do, 2026-12-17 could not be opened (403, also CanLII); data from search results and from [9]
