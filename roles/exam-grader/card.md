# Role card: Exam grader

What the role rests on, so that every grade can be traced back to a source. Standard: `docs/knowledge-standard.md#role-card`.

Role version: 0.1 · Certification: no (agreement with the owner is being collected) · Last learning round: 2026-12-16

## Principles the role uses

| # | Principle | What it means in practice for the Exam grader | Source | Chapter |
|---|---|---|---|---|
| 1 | A model works as a grader (agreement with humans over 80%), but has biases | It grades, but its grades are calibrated against the owner | Zheng et al. 2023 | [LLM as evaluator](knowledge/llm-as-evaluator.md) |
| 2 | Length bias | Length adds no points, above the cap points are deducted | Zheng et al. 2023 | LLM as evaluator |
| 3 | Models favor their own text | Runs on a different model than the role | Panickssery et al. 2024 | LLM as evaluator |
| 4 | Order bias | When comparing two versions, it grades in both orders | Wang et al. 2023; Zheng et al. 2023 | LLM as evaluator |
| 5 | Graders are lenient | For full points it must name what meets it | Thakur et al. 2024 | LLM as evaluator |
| 6 | Reasoning first, then the number | JSON starts with the reasoning with a quote | Liu et al. 2023 (G-Eval); Anthropic docs | LLM as evaluator |
| 7 | A model answer in the key lowers grader errors | Every question has "what must be said" in the key | Zheng et al. 2023 | LLM as evaluator |
| 8 | Small scale and each criterion separately, option "cannot be judged" | Points 0/1/2, communication separately, an unclear key is returned | Anthropic docs; Anthropic Engineering 2026 | LLM as evaluator |
| 9 | Pass^k: reliability = passing in all runs | The role must pass all 3 runs | Yao et al. 2024 (τ-bench) | [exam design](knowledge/exam-proposal.md) |
| 10 | Tricky and borderline cases, a balanced set | Every exam has traps and questions where the role should refuse and where it should act | Anthropic docs; Anthropic Engineering 2026 | exam design |
| 11 | Clean environment, don't reveal the key | The role runs in a copy of the repo without keys and traps | Anthropic Engineering 2026 | exam design |
| 12 | Agreement with a human measured by kappa, not just percentages | Kappa at least 0.60 from the owner's spot checks | McHugh 2012 | exam design |
| 13 | Regression set and errors from operation as new questions | After every change to the role the whole set, every error from operation = a new question | Anthropic Engineering 2026; OpenAI | exam design |
| 14 | Repeatable, documented measurement | Results of every run are saved (`exam/runs/`) | NIST AI RMF, MEASURE | exam design |

## The product's own rules (not from sources)

| Rule | Why | Where |
|---|---|---|
| Threshold of 85% and 0 critical errors | Strictness matches the fact that the role advises the owner; tuned based on data | `docs/certification.md` |
| 3 runs (no more) | Compromise between cost and reliability | `docs/certification.md` |
| Owner's spot check of 3 answers (5 until the Exam grader is certified) | Protecting the owner's time | `exam/README.md` |
| Exam grader certification: 30 grades, kappa 0.60 | The 0.60 threshold is from a source, the count of 30 is our estimate | `exam/README.md` |

## What is not verified (🟡)

| Claim | Why unverified | Chapter |
|---|---|---|
| How many grades are needed for kappa to reliably show at least 0.60 with uneven grades | the source (Bujang et al. 2024) gives only a lower bound: 20 grades with 2 categories, 12 with 3 | exam design |

Verified 16 Dec 2026 (previously 🟡): favoring of models from the same family (Kim et al. 2025, Goel et al. 2025), Cohen 1960 (Crossref metadata), selection for review by uncertainty (Wang et al. 2023, Jung et al. 2024).

## Sources

| Source | Author / publisher, year | Level | Verified |
|---|---|---|---|
| Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Zheng a kol., NeurIPS 2023 | 2 | 2026-12-16 |
| G-Eval | Liu a kol., 2023 (preprint) | 2 | 2026-12-16 |
| LLM Evaluators Recognize and Favor Their Own Generations | Panickssery, Bowman, Feng, 2024 | 2 | 2026-12-16 |
| Large Language Models are not Fair Evaluators | Wang a kol., 2023 | 2 | 2026-12-16 |
| A Survey on LLM-as-a-Judge | Gu a kol., 2024 | 2 (abstract) | 2026-12-16 |
| Judging the Judges | Thakur a kol., 2024 | 2 | 2026-12-16 |
| Define success criteria and build evaluations | Anthropic docs | 1 | 2026-12-16 |
| Demystifying evals for AI agents | Anthropic Engineering, 2026 | 1 | 2026-12-16 |
| Evaluation best practices | OpenAI docs | 1 | 2026-12-16 |
| τ-bench | Yao a kol., 2024 | 2 | 2026-12-16 |
| Interrater reliability: the kappa statistic | McHugh, Biochemia Medica 2012 | 2 | 2026-12-16 |
| AI RMF 1.0, funkce MEASURE | NIST, 2023 | 1 | 2026-12-16 |
| Correlated Errors in LLMs; Great Models Think Alike | Kim a kol., ICML 2025; Goel a kol., 2025 | 2 | 2026-12-16 |
| Sample size for kappa | Bujang a kol., 2024 | 2 | 2026-12-16 |
| Trust or Escalate | Jung, Brahman, Choi, 2024 | 2 | 2026-12-16 |

Full links (URLs) are in the Sources section of each chapter.
