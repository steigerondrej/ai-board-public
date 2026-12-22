# Exam design and reliability measurement
Verified: 2026-12-16 · Valid for: 6 months · Sources: [1]-[10]
Context: applies to entry exams and ongoing re-examination of the AI board's roles (the agent advises the company owner). Does not apply to measuring business impact (revenue, time saved): the exam shows whether the role answers correctly and reliably, not whether it actually helps the company.

## Rules and procedures
- **Questions from real situations.** Start with **20-50** simple tasks from real failures, don't wait for hundreds [2]. Data from real operation comes first; a set that does not match real operation is skewed [3].
- **Common, borderline and tricky cases:** missing or nonsensical data, input that is too long, questions on which even people would not agree [1]. Multiple intents in one message, typos, a long conversation, a conflict between the user's instruction and the role's rules, attempts to get around the role [3].
- **Balanced set:** test when the behavior should appear and when it should not (the role should refuse, the role should answer). A one-sided set leads to one-sided optimization [2].
- **Unambiguous brief:** a good task is one where two experts would independently reach the same verdict [2]. A question with a **0%** success rate across all runs is most often a broken task or key, not an incapable agent [2].
- **Quantity over perfection:** more questions with automatic grading give a better picture than a few graded by hand [1].
- **Don't reveal the key:** every run starts from a clean environment. Anthropic describes a case where the model found traces of previous runs in a test and the result was inflated as a result [2].
- **pass@k vs pass^k:** pass@k is the chance that at least one of k attempts succeeds, pass^k the chance that all succeed [2], [4]. For an agent that someone relies on, pass^k decides [2]. In τ-bench GPT-4o had a success rate below **50%** and pass^8 in retail below **25%** [4]. To illustrate: a role with a **90%** success rate in a single run passes all 3 runs only about **73%** of the time (0.9³).
- **Grader agreement with a human:** measure both percent agreement and Cohen's kappa, which subtracts agreement due to chance: κ = (observed agreement − chance agreement) / (1 − chance agreement) [5]. A kappa below **0.60** means insufficient agreement [5]. Percent agreement alone is not enough, it can hide large differences in scores [7]. Deploy a model as a grader fully only once it agrees with people consistently [3].
- **Regression set:** tasks the role already handles move to the regression set with a target of **almost 100%** and are run after every change [2], [3].
- **Failure in operation = new question:** keep extending the set with newly found errors, convert errors reported by the user into tests [2], [3]. A set that everything passes (saturated) stops showing progress [2].
- **Measure repeatedly and independently:** NIST AI RMF (the MEASURE function) calls for repeatable and documented testing, regular assessment, tracking risks over time and involving independent assessors and domain experts (MEASURE 1.3, 2.6, 3.1, 4.2) [6].
- **Read the transcripts:** without reading transcripts and grades we can't tell whether the grader works [2].

## How the Exam grader uses this
- A role passes only when it passes in all 3 runs (pass^3), not in one of three [2], [4]. It reports separately the average score and the share of questions that passed in all runs.
- Questions where the runs differ it marks as unstable. A question with 0 points in all runs it reports first as suspected of an error in the question or key [2].
- It treats the owner's spot check (3 answers per role) as human grades for kappa. 3 items per role is too few, so it collects grades across roles and rounds and computes kappa only from a larger sample. Target kappa at least 0.60, below that the rubric is rewritten [5]. Lower bound of the sample: to show that agreement is better than chance (expected kappa 0.6, level 0.05, power 80%), 20 grades are enough with two categories and 12 with three (0/1/2) [8]. But the table assumes equally frequent categories and tests only "better than chance", not "at least 0.60". 🟡 How many grades are needed to say reliably that kappa reaches 0.60, with uneven grades (most at 2 points), the source does not state; the rough "dozens" is an estimate.
- For the spot check it prefers unstable questions, borderline 1-point cases and critical errors, where the grader is least sure [2]. Selecting by uncertainty has support in research: Wang et al. measure the difficulty of each case by how the verdict changes when the order is swapped, and ask for human help only on hard cases [9]; Jung et al. use the grader's confidence to decide when to trust its verdict and when to push the case up (in their case to a stronger model) [10].
- On every change to a role (brief, knowledge, model) it runs the whole regression set before the role goes live again [2], [3].
- Every role error in operation that the owner or another role catches, it converts into a new exam question with a key [2], [3].
- It makes sure the role does not see the key, sample answers or previous gradings (separate storage, clean environment for every run) [2].
- It watches coverage: every role must also have tricky questions (the owner's wrong assumption, missing data, a request outside the mandate), otherwise the exam will not catch agreeing with everything [1], [2], [3].

## Common mistakes
- A set of only "nice" questions made up by the role's author, without real and tricky cases [3].
- Reporting the best of 3 runs (pass@k) and pretending the role is reliable [2], [4].
- Settling for percent agreement with the owner without kappa [5], [7].
- Letting the set go stale: everything passes, nothing new is added [2].
- Changing a role and not running the regression set [2], [3].
- Blaming the role for 0% when the error is in the question or key [2].

## Sources
[1] Define success criteria and build evaluations, Anthropic, dokumentace Claude (bez data vydání), https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, accessed 2026-12-16
[2] Demystifying evals for AI agents, Anthropic Engineering, 9. 1. 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, accessed 2026-12-16
[3] Evaluation best practices, OpenAI, dokumentace API (bez data vydání), https://developers.openai.com/api/docs/guides/evaluation-best-practices, accessed 2026-12-16
[4] τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, S. Yao, N. Shinn, P. Razavi, K. Narasimhan, 2024, https://arxiv.org/abs/2406.12045, accessed 2026-12-16
[5] Interrater reliability: the kappa statistic, M. L. McHugh, Biochemia Medica 22(3): 276–282, 2012, https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/, accessed 2026-12-16. Původní koeficient: J. Cohen, A coefficient of agreement for nominal scales, Educational and Psychological Measurement 20: 37–46, 1960, https://doi.org/10.1177/001316446002000104 (bibliografické údaje ověřeny přes Crossref API https://api.crossref.org/works/10.1177/001316446002000104, plný text nestažen)
[6] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, NIST, 2023, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ (PDF: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), accessed 2026-12-16
[7] Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges, A. S. Thakur, K. Choudhary, V. S. Ramayapally, S. Vaidyanathan, D. Hupkes, 2024 (GEM2 workshop 2025), https://arxiv.org/abs/2406.12624, accessed 2026-12-16
[8] Sample size determination for conducting a pilot study to assess reliability of a questionnaire (tabulka 1, kappa), M. A. Bujang, E. D. Omar, D. H. P. Foo, Y. K. Hon, Restorative Dentistry & Endodontics 49(1): e3, 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC10912549/, accessed 2026-12-16
[9] Large Language Models are not Fair Evaluators (Human-in-the-Loop Calibration, BPDE), P. Wang, L. Li, L. Chen a kol., 2023, https://arxiv.org/abs/2305.17926, accessed 2026-12-16 (ověřen abstrakt)
[10] Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement, J. Jung, F. Brahman, Y. Choi, arXiv preprint, 2024, https://arxiv.org/abs/2407.18370, accessed 2026-12-16 (ověřen abstrakt)
