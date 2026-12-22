# Memory for AI agents and knowledge maintenance
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[6]
Context: for the company memory of the AI board in markdown files, which the roles read before a meeting and a decision. Does not apply to operational data in databases and CRM (their own rules apply there) or to one-off notes inside a single session.

## Rules and procedures
- Context is a limited resource: the longer it is, the worse the model recalls individual facts ("context rot"). The goal is the smallest set of text with the highest informational value, not "everything we know" [1].
- The model uses information in the middle of a long input much worse than at the beginning or the end, even when the model is built for long context [4]. Hence short files, the most important thing on top, and an index instead of one giant file.
- Load only when needed: keep only lightweight references in context (file paths, the index) and read the content with a tool when it is needed [1][2].
- Structured notes outside the context survive a reset and a conversation summary. At the start of work, read the memory; at the end, write the state: what is done and what remains [1][2].
- Keep the memory current, coherent and organized; create a new file only when necessary [2].
- Conflicts do harm: when two pieces of context contradict each other, or the context contradicts what the model knows from training, the reliability of answers drops [3]. Hence **one home for every fact**, other places only link to it. A duplicate is a future conflict.
- Every piece of knowledge has a review date. After the deadline, check it: if it still holds, just move the date; if not, correct it and set a new date [5]. Regular audit: sort by the date of last edit and find what nobody has touched for a long time [5].
- Withdraw outdated content, don't delete it: the content stays findable with a visible "no longer valid" label and disappears from regular search; full removal is an exception [6]. For the memory tool, Anthropic recommends deleting files that have not been used for a long time [2]; for the company memory, use an archive instead.
- Always write dates in absolute form (2026-12-16), never "last week" or "this year": an agent reads the note on another day and recalculates the relative date wrongly, or not at all. (own rule from the mandate, no external source)

## How the Librarian uses this
- Keeps `index.md` as the index: one line per file (what is in it, verification date). The roles read the index first and then only what they need.
- Keeps the memory files short; when a file grows beyond one screen or mixes two topics, it proposes a split. It puts the summary and the valid state on top, the history at the bottom.
- Before writing a new fact, it checks whether the fact already has a home. If it does, it edits it there and leaves a link elsewhere; it does not create a duplicate.
- When a new fact contradicts an old one, it does not overwrite it silently: it writes both with dates and sources and flags the conflict for a decision. A conflict in memory is exactly what confuses the model [3].
- For every handbook chapter and every memory file, it watches the validity date. Monthly it lists what has expired and proposes: confirm, correct, or mark "superseded" and archive.
- It deletes nothing. It marks invalid content "no longer valid since <YYYY-MM-DD>, superseded by …" or moves it to the archive and removes it from the index.
- It converts every relative date in incoming text to an absolute one before saving it.
- At the end of every board meeting, it writes the state (what was decided, what is pending), so that the next session can continue without repetition [2].

## Common mistakes
- Stuffing everything into the context "just in case": the model then overlooks exactly the important thing in the middle [1][4].
- The same piece of data in three places; after the first change there are three versions of the truth and the agent picks a random one [3].
- Memory without a verification date: in a year nobody can tell what still holds (the same reason people stopped trusting the lessons learned system at NASA, see the chapter on records).
- Deleting outdated content instead of archiving it: the trace of why something changed disappears, and the same mistake is repeated.
- Creating a new file for every small thing; the index grows and search gets worse [2].
- Relative dates ("yesterday", "from next month") in permanent memory.

## Sources
[1] Effective context engineering for AI agents, Anthropic (Engineering blog), 2025-09-29, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, accessed 2026-12-16
[2] Memory tool (dokumentace), Anthropic, průběžně aktualizováno, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, accessed 2026-12-16
[3] Knowledge Conflicts for LLMs: A Survey, Rongwu Xu, Zehan Qi, Zhijiang Guo, Cunxiang Wang, Hongru Wang, Yue Zhang, Wei Xu, 2024, https://arxiv.org/abs/2403.08319, accessed 2026-12-16
[4] Lost in the Middle: How Language Models Use Long Contexts, Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang (TACL), 2023, https://arxiv.org/abs/2307.03172, accessed 2026-12-16
[5] Manage existing GOV.UK content, GOV.UK content and publishing guidance (Government Digital Service), bez data na stránce, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/manage-existing-govuk-content/, accessed 2026-12-16
[6] Retire outdated content, GOV.UK content and publishing guidance (Government Digital Service), bez data na stránce, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/retire-content/, accessed 2026-12-16
