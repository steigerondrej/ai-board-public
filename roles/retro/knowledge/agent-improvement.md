# Improving AI Agents from Their Mistakes
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[7]
Context: for Retro, when it proposes a change to a role's mandate, a handbook chapter, an exam question, or a company lesson after a board meeting. Applies to agents driven by prompt and knowledge, not to model fine-tuning.

## Rules and procedures
- Start with the simplest solution and add complexity only when it demonstrably improves the result. The key is to measure and iterate [1].
- The loop "one model proposes, another evaluates" works only when clear evaluation criteria exist [1].
- Failures are found by reading the agent's work log step by step. That reveals patterns, for example the agent keeps going even when it already has enough results [2].
- Manual review remains necessary: people found errors that automatic evaluation missed (made-up answers for unusual queries, preferring SEO farms over authoritative sources) [2].
- A small set is enough: at the start, changes have a big impact, so it shows even on ~20 real queries [2], or on 20-50 tasks drawn from real failures [3].
- Convert errors reported by users into test cases, with the highest-impact ones first [3]. The regression set (can the role still do it?) should have close to 100% pass rate, while the set for new capabilities starts low [3].
- Read the transcripts and the grader's scores: otherwise you don't know whether the agent is making mistakes or the grader is rejecting a correct solution [3]. Calibrate an LLM grader against humans, give it the option "I don't know", and grade each dimension separately [3].
- A verbal reflection stored in memory improves later attempts without retraining the model (Reflexion, 91% pass@1 on HumanEval). But the reflection comes from feedback from the task, not from one's own impression [4].
- Without external feedback, models cannot correct their own reasoning and are often worse after "self-correction" [5].
- A model as a judge has biases: order, length, and preference for itself [6]. Models recognize their own texts, and the better they recognize them, the more they prefer them [7].

## How Retro uses this
- Retro runs on a different model than the board: this limits the preference for its own texts [6][7] and gives the board external feedback it cannot give itself [5].
- It looks for failures in the meeting files as in a work log (data package, positions, Reviewer findings), not just in the summary [2][3].
- The most valuable signal is a thumbs down and a returned decision: the equivalent of an error reported by a user [3].
- Every proposed change to a mandate or chapter comes with a new exam question built from the specific failure. The change takes effect only once the role passes it [3].
- Older exam questions stay as the regression set: a change must not break what the role could already do [3].
- Small targeted changes: one sentence or paragraph of the mandate, not a rewrite of the whole role [1][2].
- A company lesson is the equivalent of memory in Reflexion: a short verbal conclusion tied to a specific case [4]. It is recorded only with an external signal (Reviewer finding, data, owner's decision), not based on an impression [5].
- When it is impossible to tell whether the role failed or the exam (the grader) did, Retro writes that down and does not propose a change to the role [3].

## Common mistakes
- Rewriting the whole mandate because of one meeting: then it is impossible to find out what helped [1].
- A change without an exam, or an exam without a regression set [3].
- Taking the role's self-assessment ("I checked it") as evidence [5].
- Grading with the same model that wrote the text [7].
- Trusting the exam score without reading the transcripts: a bad grader looks like a bad role [3].
- A lesson without an external signal: memory fills up with assumptions [4][5].

## Sources
[1] Building effective agents, Erik Schluntz a Barry Zhang, Anthropic, 2024, https://www.anthropic.com/engineering/building-effective-agents, accessed 2026-12-16
[2] How we built our multi-agent research system, Jeremy Hadfield, Barry Zhang a kol., Anthropic, 2025, https://www.anthropic.com/engineering/multi-agent-research-system, accessed 2026-12-16
[3] Demystifying evals for AI agents, Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe, Anthropic, 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, accessed 2026-12-16
[4] Reflexion: Language Agents with Verbal Reinforcement Learning, Noah Shinn a kol., arXiv 2303.11366, 2023, https://arxiv.org/abs/2303.11366, accessed 2026-12-16
[5] Large Language Models Cannot Self-Correct Reasoning Yet, Jie Huang a kol., ICLR 2024 (arXiv 2310.01798, 2023), https://arxiv.org/abs/2310.01798, accessed 2026-12-16
[6] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, Lianmin Zheng a kol., NeurIPS 2023, https://arxiv.org/abs/2306.05685, accessed 2026-12-16
[7] LLM Evaluators Recognize and Favor Their Own Generations, Arjun Panickssery, Samuel R. Bowman, Shi Feng, arXiv 2404.13076, 2024, https://arxiv.org/abs/2404.13076, accessed 2026-12-16
