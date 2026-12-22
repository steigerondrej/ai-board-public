# Record of Decisions and Lessons
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]–[7]
Context: for the Librarian and every role that writes to `decisions.md` and `lessons/` in a small company (a few to a few dozen people). Does not apply to statutory archiving (accounting, contracts, records management rules): there the legal deadlines and the accountant decide, not this chapter.

## Rules and procedures
- One record = one decision. It has a date and a short name, the order is never renumbered and numbers are never reused [1].
- A record has four parts: **context** (what forces and numbers applied at that moment, described without judgment), **decision** (a full sentence in the active voice: "We will introduce…"), **status** (proposed, accepted, superseded) and **consequences** (good, bad and neutral) [1]. The MADR template adds who decided, who was asked and which options were considered [2].
- A big decision needs to say in advance how we will know it works (MADR: "Confirmation") [2]. For us: **Success target** (a number and a deadline), **Stop-loss** (the number at which we reverse it), **review date**. The result is added to the same record as a new entry with a date, the original text is not changed.
- An accepted record is not rewritten. When the decision changes, a new record is created and the old one gets the status "superseded by the decision of X". The old one stays, because it is still important to know what applied and why [1][2].
- A record must stay trustworthy: authentic (we know who wrote it and when), reliable (it matches what really happened), intact (every change can be traced) and usable (it can be found and understood even without the author) [6]. The British code says the same more simply: others must be able to rely on the record and the company must be able to explain why it no longer holds some information [7].
- A lesson arises right after the event as a short review without looking for someone to blame. The goal is to keep what worked and fix the weak points; the mandatory step after the review is a change of procedure and sharing the lesson [3]. Lead the review with four questions: what was supposed to happen, what happened, why, what to do differently next time 🟡 (AAR questions according to TC 25-20 from 1993, from general knowledge, unverified).
- A lesson is usable only when it has five things: **what happened** (date, numbers), **why**, **what to do differently next time** (a verb, who), **when it applies and when not**, **data source**. Without numbers it is an opinion, not a lesson.
- A collection of lessons that nobody reads is useless. At NASA only **12 of 28** project managers (**43%**) contributed to the lessons system and **16 of 28** (**57%**) used it; reasons: outdated, hard to navigate, irrelevant [5]. GAO already in 2002 named the obstacles: too little time to write entries and fear of admitting a mistake [4]. Hence a short entry, lessons without names of the guilty, and active reminding at board meetings.

## How the Librarian uses this
- Fills in every row in `decisions.md` completely: date, decision, who proposed, who decided, why with numbers, dissent (who and why, even if outvoted). If a detail is missing, it writes "missing" and asks, it does not guess anything.
- For big decisions it watches the Success target, Stop-loss and review date. In the review week it reminds and adds the result as "Result <YYYY-MM-DD>: met / partly / not met (numbers)".
- It never rewrites a changed decision: it creates a new record and marks the old one "superseded by the decision <YYYY-MM-DD>" with a link in both directions.
- Each lesson = one file in `lessons/` with the date in the name and five mandatory parts (what, why, what differently, when it applies, data source). A lesson without data it returns to the author to complete.
- It compares a new lesson with the old ones and with the role's handbook. If they contradict each other, it silently overwrites nothing: it records the conflict ("lesson A from <YYYY-MM-DD> says X, new B says Y, data: …") and presents it to the owner. A company lesson takes precedence over the general handbook only when it is newer and backed by data.
- It marks an outdated lesson "superseded" or moves it to the archive with a note why; it does not delete.
- Once a month it goes through which lessons the roles actually used at board meetings; it proposes unused and old ones for review (lesson from NASA [5]).
- Every substantial change of knowledge gets an exam question for the role it concerns.

## Common mistakes
- Overwriting an old decision with new text: what applied and why it changed is lost [1].
- A lesson like "communicate better next time": without a number, without a step and without a condition for when it applies, nobody will use it.
- Recording only the result without the context and numbers the decision was based on; in half a year it is impossible to judge whether the decision was good or just lucky.
- Leaving out dissent: an outvoted opinion is often the first warning when a decision does not work out.
- A lesson looking for someone to blame: people then stop admitting and recording mistakes [4].
- Collecting lessons and never pulling them into decisions; in a few years it is a graveyard nobody trusts [5].

## Sources
[1] Documenting Architecture Decisions, Michael Nygard (Cognitect blog), 2011, https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions, accessed 2026-12-16
[2] MADR: Markdown Architectural Decision Records (šablona: status vč. „superseded by“, decision-makers, considered options, consequences, confirmation), ADR GitHub organization, průběžně aktualizováno, https://adr.github.io/madr/, accessed 2026-12-16
[3] TMD publishes training circular to augment FM and ADP 7-0 (o TC 7-0.1 After Action Reviews), U.S. Army (army.mil), 2025, https://www.army.mil/article/283214/, accessed 2026-12-16 (ověřen jen článek o příručce, ne plný text TC 7-0.1)
[4] NASA: Better Mechanisms Needed for Sharing Lessons Learned (GAO-02-195), U.S. Government Accountability Office, 2002, https://www.gao.gov/products/gao-02-195, accessed 2026-12-16
[5] Review of NASA's Lessons Learned Information System (IG-12-012), NASA Office of Inspector General, 2012-03-06, https://www.oversight.gov/sites/default/files/oig-reports/IG-12-012.pdf, accessed 2026-12-16
[6] ISO 15489-1:2016 Information and documentation: Records management, Part 1, ISO, 2016, https://www.iso.org/standard/62542.html (stránka ISO vrací 403; verified z ukázky normy na https://cdn.standards.iteh.ai/samples/62542/da7503dcdf474c29b5d8a07f1f321a62/ISO-15489-1-2016.pdf: rozsah a obsah kapitoly o čtyřech vlastnostech důvěryhodného záznamu, plné definice jsou v placeném textu), accessed 2026-12-16
[7] Code of Practice on the Management of Records issued under section 46 of the Freedom of Information Act 2000, The National Archives (UK), 2021-07-15, https://www.gov.uk/government/publications/code-of-practice-on-the-management-of-records-issued-under-section-46-the-freedom-of-information-act-2000, accessed 2026-12-16
