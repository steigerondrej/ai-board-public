# What to automate with and for how much
Verified: 2026-12-17 · Valid for: 3 months for manufacturers' prices and discounts (until 2027-03-17), 12 months for everything else · Sources: [1]–[14]
Context: A small service company with no development team of its own that already knows what and why it wants to automate (that is decided by `coo-processes`, see `roles/coo-processes/knowledge/what-to-automate.md`), and is working out what to use and at what cost. TCO and migration of a regular system are handled in `roles/cpto-it/knowledge/system-replacement.md`, here only what is different with AI. Model manufacturers' prices change, they are valid as of the verification date; they do not apply to companies that train or run the model themselves.

## Rules and procedures
### Ladder: from the cheapest solution
- Order: 1) a simple rule or a ready-made function in a tool the company already has; 2) an integration tool (connecting systems without code); 3) AI built into a ready-made product; 4) a custom solution on top of a model API; 5) leave it to a person. Move to the next step only when the previous one cannot handle the task [product].
- AI is a means, not a goal; allow for the conclusion that AI is not the best fit for the given problem and that an established technology will solve it better [9].
- No AI at all when: the task is deterministic (the same input must always give the same result: price calculation, wages, a deadline); an error is expensive or goes out without review (money, promises to customers, decisions about people); the volume is small and building and checking it will not pay back [9] [product].
- Generative AI can confidently state falsehoods (confabulation) and people tend to trust it too much (automation bias) [10]; fully accurate outputs under all conditions are not realistic [9].
- For high-risk decisions influenced by AI, a person should confirm the output; where that is not possible in real time (chatbot), the check must happen at another stage and there must be a way to complain and reach a person [9].
- Small companies mostly start with AI built into tools they already have, or with ready-made tools without connecting them; a custom solution is a higher step [11].
### Build or buy with AI
- Ready-made SaaS with AI: you pay a license (often per user), the company has no influence over the model, the prompts or where the data goes; the general build vs buy framework and TCO are in `system-replacement.md` [product].
- Custom solution on top of an API: you pay for tokens, integration, prompt maintenance and a test set on your own samples, monitoring and switches between models [product]. Running AI costs computing power and requires ongoing investment in maintenance; in the brief, count on hidden costs and on a strategy against vendor lock-in [9].
- Models have a lifespan: the manufacturer marks a model as deprecated, sets a retirement date and then requests to it fail; for publicly released models it gives at least 60 days' notice and recommends testing a replacement on your own tasks in advance [2]. Every switch = retest the set of samples and adjust the prompts [product].
- Even within the same version, behavior and price change: a newer tokenizer from one manufacturer turns the same text into about 30% more tokens [1]. Errors and changes in a model you take over carry into the results and it is hard to trace where they came from [10].
- Reduce dependence on the manufacturer: prompts and the test set stored at the company, an application written so the model can be swapped, and at least once a year a trial run on another manufacturer's model [product].
### Token costs
- Price = input tokens × input price per million + output tokens × output price per million; the price lists of all three manufacturers are per 1M tokens and output is several times more expensive than input [1][3][6].
- Input = everything sent to the model in each request: instructions, tool definitions, conversation history, attached documents, search results [1]. That is why cost grows with the length of the input more than with the number of requests: a longer context is paid for again in every request [product].
- For some models a long input also raises the price per token: e.g. above 200k tokens in a request [6], above 272k [3] or above 100k for one smaller model [1] (as of 2026-12-17).
- Cheaper options, from the simplest: a smaller model, if it holds up on the samples; a shorter context (a summary instead of the whole history, only relevant documents); prompt caching; batch processing; combinations of these (discounts stack at manufacturer [1]) [1][product].
- Prompt caching (Anthropic, as of 2026-12-17): reading from the cache 0.1× the base input price (for some models 0.05× or 0.025×), writing 1.25× (5 minutes) or 2× (1 hour); it pays off after 1 or 2 reads respectively [1].
- Prompt caching (OpenAI): turned on automatically, discount on input up to 95%, from 1,024 tokens; put unchanging instructions at the start, variable data at the end, the whole beginning of the request must match [4]. Google: automatic (implicit) caching, cached tokens 90-95% cheaper, no guarantee of savings; from 12 Jan 2027 writing 1.25× for Gemini 4 models [7].
- Batch processing: 50% discount at all three manufacturers, result within 24 hours, so only for what nobody is waiting on (overnight processing, sorting, evaluating tests) [1][5][8].
- The price for the same performance falls quickly: a query at GPT-3.5 level became more than 280× cheaper between 11/2022 and 10/2024 [13]. So do calculations for 1-3 years with today's price and a price-drop scenario, do not promise savings from the drop [product].
### Benefit: what really counts
- Only time saved that is really freed up counts: fewer paid hours, a person not hired during growth, or other work that has value. Someone on a permanent contract with nothing else to do saves the company nothing; only a cost that we avoid by the choice is relevant [14] [product].
- Human review is a cost: minutes of review × number of outputs × rate; without it, the tendency to over-trust shows up as errors [10] [product].
- Error rate is a cost: share of wrong outputs × number × cost of the fix (correction, discount, lost customer). Error rate is measured on your own samples, not by the supplier's promise [product].
- Be careful with borrowed numbers: an AI assistant in customer support (5,172 operators) raised the number of resolved cases per hour by 15% on average, mainly for less experienced staff; for the most experienced only a little and quality dropped slightly [12]. One study from a large company is not an estimate for a small one.

## Worked example: an assistant for customer replies
- Made-up prices [product]: input 50 CZK per 1M tokens, output 250 CZK per 1M. A request today: instructions 1,500 + customer question 500 = 2,000 input tokens, reply 300 output tokens.
- One request today: 2,000 × 50 / 1M = 0.10 CZK + 300 × 250 / 1M = 0.075 CZK = 0.175 CZK. At 300 requests a month 52.5 CZK.
- A) 10× more requests, same length: 3,000 × 0.175 = 525 CZK (10×).
- B) The same 300 requests, but with the customer's whole history (50,000 tokens): input 52,000 × 50 / 1M = 2.60 CZK + 0.075 = 2.675 CZK per request, 300 × 2.675 = 802.5 CZK (15×). The longer input cost more than a tenfold volume.
- C) Plan (10× volume and history): 3,000 × 2.675 = 8,025 CZK a month, 153× today.
- Cheaper variant of C: instead of the whole history a 3,000-token summary (prepared overnight in a batch at half price [1][5][8]): input 5,000 × 50 / 1M = 0.25 + 0.075 = 0.325 CZK, 3,000 requests = 975 CZK. Caching the instructions saves roughly another 200 CZK, if requests come one after another [1][4].
- Against that, people: review of 1 minute per reply × 3,000 × 300 CZK/h = 15,000 CZK a month; error rate 2% × 3,000 × fix 300 CZK = 18,000 CZK. Even in the most expensive variant, tokens are a smaller item than review and errors.
- Benefit: if the assistant shortens a reply from 6 to 3 minutes (including review), that is 150 hours a month, so 45,000 CZK, but only if the hours are freed up (no hiring at 10× growth). Otherwise the benefit is 0 and the project is a pure cost [14] [product].
- Conclusion: the length of the input and the cost of review decide, not the number of requests. Pilot: measure error rate and time on 200 of your own requests, with a shortened history; Stop-loss if error rate is over 5% or time does not drop by at least 2 minutes [product].

## How AI and automation uses this
- For every proposal it goes through the ladder from the rule up and writes why a lower step is not enough [9] [product].
- It calculates model cost from the length of input and output, the volume and the price as of the calculation date, always also for 10× volume and for a longer context; it marks prices as changeable, with a date [1][3][6].
- To tokens it adds human review, error rate and maintenance (tests, a switch to a new model at least once a year) [2][9] [product].
- It accepts benefit from time saved only with where the time is freed up; otherwise it reports it as zero [14].
- It buys or turns on nothing; what and why to automate it takes from `coo-processes`, systems and integrations it hands to `cpto-it`.

## Common mistakes
- Reaching for AI where a rule or a function in a tool is enough [9].
- Counting tokens only by the number of requests and forgetting that history and documents are paid for in every request [1][product].
- Taking the price from the price list as permanent and not allowing for model retirement and new testing [2].
- Putting variable data at the start of the prompt in your own tool, so caching does not work [4].
- Using batch processing for a task where the customer is waiting for the reply [5][8].
- Counting savings of time that is not freed up [14].
- Leaving human review and the cost of errors out of the costs [10].
- Taking the percentage improvement from a large company's study as an estimate for a small one [12].

## Sources
[1] Anthropic, Pricing (Claude API: ceny modelů, prompt caching, batch processing, long context, tokenizer), https://platform.claude.com/docs/en/about-claude/pricing, accessed 2026-12-17
[2] Anthropic, Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations, accessed 2026-12-17
[3] OpenAI, API Pricing, https://developers.openai.com/api/docs/pricing, accessed 2026-12-17
[4] OpenAI, Prompt caching (guide), https://developers.openai.com/api/docs/guides/prompt-caching, accessed 2026-12-17
[5] OpenAI, Batch API (guide), https://developers.openai.com/api/docs/guides/batch, accessed 2026-12-17
[6] Google, Gemini API Pricing, https://aistudio.google.com/docs/pricing, accessed 2026-12-17
[7] Google, Gemini API Context caching, https://aistudio.google.com/docs/caching, accessed 2026-12-17
[8] Google, Gemini API Batch API, https://aistudio.google.com/docs/batch-api, accessed 2026-12-17
[9] GOV.UK (Government Digital Service), Artificial Intelligence Playbook for the UK Government, 2025-02-10 (principy 4 a 6, Limitations of AI, Specifying your requirements), https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html, accessed 2026-12-17
[10] NIST, AI 600-1 Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, červenec 2024 (odd. 2.2, 2.7, 2.12), https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, accessed 2026-12-17
[11] OECD, AI adoption by small and medium-sized enterprises, 2025, https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/12/ai-adoption-by-small-and-medium-sized-enterprises_9c48eae6/426399c1-en.pdf, accessed 2026-12-17
[12] E. Brynjolfsson, D. Li, L. Raymond, Generative AI at Work, NBER Working Paper 31161 (2023), Quarterly Journal of Economics 2025; abstrakt přes arXiv https://arxiv.org/abs/2304.11771 (nber.org automatické stažení odmítl), accessed 2026-12-17
[13] Stanford HAI, AI Index Report 2025, hlavní zjištění č. 7, https://hai.stanford.edu/ai-index/2025-ai-index-report, accessed 2026-12-17
[14] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, accessed 2026-12-17
