# Fact and number checking in AI outputs
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[8]
Context: applies to checking texts written by a language model on top of company data and a brief (outputs of the AI board roles). Does not apply to texts without factual claims. Does not replace human verification for irreversible decisions: Anthropic also writes that these procedures reduce hallucinations, not eliminate them [4].

## Rules and procedures
- A model that just rereads its own text and "corrects it" will not reliably find the errors. Without outside feedback, it did not improve on reasoning tasks after self-correction and sometimes got worse [1]. The check must rest on something external: data, brief, calculation, citation.
- Checking with a tool works better than checking "from memory": CRITIC verifies parts of the output via search and a code interpreter and only then corrects; the authors stress the crucial role of outside feedback [2].
- Break the text into individual claims, write a verification question for each, and answer it separately from the original text, so the answer is not influenced by what the text says (Chain-of-Verification) [3].
- Every claim must be backed by a verbatim quote from the supplied materials. What has no backing is withdrawn and the spot is marked. For long materials, first pull out the quotes, then evaluate. Allow the answer "it's not in the materials" and work only with the supplied documents, not general knowledge [4].
- Recalculate numbers with code, not with the model. When the model only writes out the calculation and leaves the counting to a Python interpreter, it is significantly more accurate (PAL: 15 percentage points better than chain-of-thought on GSM8K) [5].
- The Reviewer should not be the same model as the author. Models recognize their own text and rate it higher than others' text; the preference grows with the ability to recognize their own text [6].
- Check against a specific list of YES/NO questions, not an overall impression. Checklists raised the agreement of model ratings with humans from 46.4% to 52.2% and also improved corrections of the model's own output [7].
- Professional fact-checking (IFCN code): the reader must be able to repeat the finding, so name a source for every important piece of evidence, prefer primary sources, verify key parts of a claim with more than one source, show evidence for and against, and correct errors openly [8].

## How the Reviewer uses this
- Check 4 (sources) and 1 (numbers and facts): it breaks the output into claims and looks for a quote for each from the company data, the brief or a knowledge chapter. A claim without backing = finding "missing source"; it does not invent the backing [4][8].
- Check 1 (numbers): it traces every number in the data or brief, recalculates sums, shares, percentages and changes, and writes the calculation into the finding (in version 0.2 without an interpreter, see the card). The finding has this form: number in the text, correct number, calculation, where the data comes from [5].
- Verification questions ("What was churn in November according to the data?") it answers from the materials, not from the role's text [3].
- For verifying facts it does not use its own knowledge. It runs on a cheaper model than the role, so its "this seems wrong to me" is not evidence. What cannot be verified from the materials or by code it marks "unverified" and returns it to the role [1][4].
- It does not correct the content itself. Self-correction without outside feedback tends to make the output worse [1]. It returns an exact finding (what, where, why, according to what) and the role, which has the context and mandate, makes the correction.
- A different model than the role is an advantage (less tendency to overlook errors in "its own" text) [6], but only when it judges by the checklist and materials, not by style [7].
- It keeps the six checks as a fixed checklist: for each one YES/NO and a reference to a specific place in the text. No overall "looks good" [7].
- Corrections are traceable: the finding shows the original wording, the reason and the source, so the error can be recorded in the company memory as a lesson [8].

## Common mistakes
- "Check it once more" without materials. The model usually just confirms itself, or spoils a correct answer [1].
- Calculating percentages and sums in the model's text instead of in code [5].
- Verifying a claim with the open text that contains it: the reviewer then takes over the author's error [3].
- Rating on a 1-10 score or by impression instead of YES/NO questions [7].
- Filling in a missing source from general knowledge instead of the finding "missing source" [4].
- Letting the same model check with the same brief the author had [6].

## Sources
[1] Large Language Models Cannot Self-Correct Reasoning Yet, J. Huang, X. Chen, S. Mishra, H. S. Zheng, A. W. Yu, X. Song, D. Zhou, 2023 (ICLR 2024), https://arxiv.org/abs/2310.01798, accessed 2026-12-16
[2] CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing, Z. Gou, Z. Shao, Y. Gong, Y. Shen, Y. Yang, N. Duan, W. Chen, 2023 (ICLR 2024), https://arxiv.org/abs/2305.11738, accessed 2026-12-16
[3] Chain-of-Verification Reduces Hallucination in Large Language Models, S. Dhuliawala, M. Komeili, J. Xu, R. Raileanu, X. Li, A. Celikyilmaz, J. Weston, 2023 (arXiv), https://arxiv.org/abs/2309.11495, accessed 2026-12-16
[4] Reduce hallucinations, Anthropic (Claude documentation), no date, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations, accessed 2026-12-16
[5] PAL: Program-aided Language Models, L. Gao, A. Madaan, S. Zhou, U. Alon, P. Liu, Y. Yang, J. Callan, G. Neubig, 2022 (arXiv), https://arxiv.org/abs/2211.10435, accessed 2026-12-16
[6] LLM Evaluators Recognize and Favor Their Own Generations, A. Panickssery, S. R. Bowman, S. Feng, 2024 (arXiv), https://arxiv.org/abs/2404.13076, accessed 2026-12-16
[7] TICKing All the Boxes: Generated Checklists Improve LLM Evaluation and Generation, J. Cook, T. Rocktäschel, J. Foerster, D. Aumiller, A. Wang, 2024 (arXiv), https://arxiv.org/abs/2410.03608, accessed 2026-12-16
[8] IFCN Code of Principles: The Commitments, International Fact-Checking Network (Poynter), no date, https://ifcncodeofprinciples.poynter.org/the-commitments, accessed 2026-12-16
