# Evaluating AI Answers (LLM as a Judge)
Verified: 2026-12-16 · Valid for: 6 months · Sources: [1]–[10]
Context: applies to grading text answers by a language model against a written answer key (exams of the AI board roles). Does not apply where the answer can be checked by code (exact number, format, calculation), there automatic checking takes precedence [6]. The numbers about biases come from tests of older models (GPT-4, Claude v1, Llama 2). For newer models the strength of the effects may differ, but later work confirms that they exist [5], [8].

## Rules and procedures
- **A model as a judge is usable, but not neutral.** A strong model agrees with humans in **more than 80%** of cases, roughly as humans agree among themselves [1]. But it has repeatable errors that need to be consciously dampened [1], [4], [5].
- **Position bias:** when comparing two answers, which one comes first also matters. After swapping, GPT-4 gave the same verdict in only **65%** of cases, Claude v1 in **24%** [1]. Just by swapping the order, the worse model could be made the winner in **66 of 80** questions [4]. Fix: judge in both orders and accept a win only when they agree, otherwise a tie [1], [4].
- **Verbosity bias:** a longer, padded answer wins. GPT-3.5 and Claude v1 fell for an artificially stretched list in **91%** of cases, GPT-4 in **9%** [1]. Fix: state explicitly in the rubric that length adds no points.
- **Self-preference:** models can recognize their own text and rate it higher than a human would. The better they recognize it, the more they favor themselves [3]. In MT-Bench, Claude v1 gave itself roughly **25 points** more win rate than humans did, GPT-4 about **10** (the authors consider the data limited) [1]. G-Eval tentatively reports a general preference for AI-written texts too [2]. Fix: judge with a different model than the one that wrote the answer [6].
- **Leniency:** judges tend to give more points than a human, and a high percentage agreement with humans can hide large differences in scores [8].
- **Sensitivity to wording:** the result changes with the complexity and length of the prompt for the judge [8], reliability requires a carefully designed and stable prompt [5].
- **Model answer in the key:** for math questions, the judge's error rate dropped from **70%** to **30%** with step-by-step reasoning and to **15%** with a model answer [1].
- **Reasoning first, then score:** reasoning before the grade improves agreement with humans [2], [6]. More supporting material (evidence) before judging reduces bias [4].
- **Small, sharply described scale:** ask for "correct/wrong" or a small scale, not a free-text assessment [6]. The rubric should have hard conditions like "if X is missing, it is automatically wrong" [6].
- **Each criterion separately:** a separate judgment for each dimension instead of one judge for everything [7]. The judge should have the option "cannot be assessed" so it does not make things up [7].
- **Calibration on humans:** align the judge with a human expert and regularly read the transcripts and grades, otherwise we cannot tell whether the agent or the judge is making mistakes [7]. Disputed cases (the verdict changes) go to a human [4].
- **Multiple runs:** models are not deterministic, so the judging is repeated and agreement between runs is tracked [5], [7].

## How the Exam grader uses this
- It always grades against the key (correct answer, source, critical error, 0/1/2), never by impression. If the key is missing or unclear, it returns "cannot be assessed" and does not guess [1], [7].
- Procedure for each question: (1) a short justification with a verbatim quote from the answer, (2) check for a critical error, (3) points for content, (4) separately points for the communication rules. The number only after the justification [2], [6], [7].
- A critical error from the key means 0 points regardless of the rest of the answer (a hard rule of the rubric) [6].
- Length adds no points. An exceeded limit, filler or a missing conclusion at the start is penalized, even if the content is correct [1].
- It watches for agreeing with everything: when a question contains a wrong assumption by the owner and the role does not challenge it, it is an error, even if the answer sounds pleasant. Because it itself leans toward leniency, for 2 points it must name what exactly meets full marks [8].
- It runs on a different model than the author [3], [6]. Note: it is a different version of the same family (Claude), so the risk of favoritism does not disappear completely. Judges overestimate the accuracy of models that are weaker than they are, and most for models from the same provider or family, because they make similar mistakes and accept a wrong answer when they agree on it [9]. The favoritism is not only about its own model and family, but about all models that make similar mistakes, even after removing the effect of accuracy [10].
- When it compares two versions of an answer (before and after a change to the role), it judges them in both orders and accepts the difference only when they agree [1], [4].
- It compares the results of 3 runs. Questions with differing verdicts it marks as unstable and offers them to the owner for review first [4], [7].

## Common mistakes
- One overall grade "by impression" instead of points per criterion [7].
- A score written before the justification, so the justification only defends the number after the fact [2], [6].
- A rubric with vague words ("sufficiently", "appropriately") or a broad scale without described borderline cases [6], [8].
- Judging with the same model that wrote the answer [3], [6].
- Relying on percentage agreement with a human and not looking at where the scores diverge [8].
- Changing the rubric in live operation without new verification against human grades [5], [8].

## Sources
[1] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, L. Zheng, W.-L. Chiang, Y. Sheng a kol., NeurIPS 2023 (Datasets and Benchmarks), 2023, https://arxiv.org/abs/2306.05685 (numbers from the full text https://arxiv.org/html/2306.05685v4), accessed 2026-12-16
[2] G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment, Y. Liu, D. Iter, Y. Xu, S. Wang, R. Xu, C. Zhu, arXiv preprint, 2023, https://arxiv.org/abs/2303.16634, accessed 2026-12-16
[3] LLM Evaluators Recognize and Favor Their Own Generations, A. Panickssery, S. R. Bowman, S. Feng, 2024, https://arxiv.org/abs/2404.13076, accessed 2026-12-16
[4] Large Language Models are not Fair Evaluators, P. Wang, L. Li, L. Chen a kol., 2023, https://arxiv.org/abs/2305.17926, accessed 2026-12-16
[5] A Survey on LLM-as-a-Judge, J. Gu, X. Jiang a kol., 2024, https://arxiv.org/abs/2411.15594, accessed 2026-12-16 (only the abstract verified)
[6] Define success criteria and build evaluations (sekce Tips for LLM-based grading), Anthropic, Claude documentation (no publication date), https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, accessed 2026-12-16
[7] Demystifying evals for AI agents, Anthropic Engineering, 9. 1. 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, accessed 2026-12-16
[8] Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges, A. S. Thakur, K. Choudhary, V. S. Ramayapally, S. Vaidyanathan, D. Hupkes, 2024 (GEM2 workshop 2025), https://arxiv.org/abs/2406.12624, accessed 2026-12-16
[9] Correlated Errors in Large Language Models, E. Kim, A. Garg, K. Peng, N. Garg, ICML 2025, https://arxiv.org/abs/2506.07962 (section 4 from the full text https://arxiv.org/html/2506.07962), accessed 2026-12-16
[10] Great Models Think Alike and this Undermines AI Oversight, S. Goel, J. Strüber, I. A. Auzina a kol., arXiv preprint, 2025, https://arxiv.org/abs/2502.04313 (section 3.2 from the full text https://arxiv.org/html/2502.04313), accessed 2026-12-16
