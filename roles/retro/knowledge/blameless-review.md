# Blameless after-action review
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]-[6]
Context: applies to Retro after every board meeting and after every decision the owner returned. It evaluates the work of the roles, not the owner and the owner's decisions. It does not apply to evaluating the company's business results or people at the client.

## Rules and procedures
- The review contains: what happened and what impact it had, what was done, causes, and follow-up steps [1]. Google's template also has sections "what went well", "what went wrong" and "where we got lucky" [3].
- No blame: assume everyone acted in good faith with what they knew at the time. Fix the system and the procedure, not people: "You can't 'fix' people, but you can fix systems and processes" [1]. A step aimed at one person is an accusation, not a remedy [2].
- No emotionally charged wording ("negligence", "absurd", exclamation marks) [2].
- Every step has one owner, a verifiable end state and evidence. Vague steps like "improve alerting" can be read any way and there is no way to measure whether they were done [2]. A review without follow-up steps is the same as no review, and without evidence the steps get forgotten [2]. Table of steps: step, type, owner, evidence [3].
- Ask "how", not "why": "why" builds your own story and looks only for evidence for it [4]. Watch out for hindsight: investigations slide toward what someone "should have done according to someone else", that is, toward an event that did not happen, and that then gets declared the cause [4].
- Don't look for a single root cause or a single unified story. The goal is to understand how the work normally gets done and to learn, not to produce corrective tasks [4].
- Retrospective: inspect the last round (people, collaboration, procedures, tools, definition of done), trace wrong assumptions back to their source, pick the most useful changes and put the most important ones in place quickly, even straight into the next round [5].
- The after-action review (AAR) is the US Army's main tool for a commander to evaluate training: plan, preparation, execution and follow-up steps [6]. Four questions (what was supposed to happen, what happened, why, what to sustain and what to improve) 🟡 from general knowledge, unverified (the text of TC 7-0.1 could not be opened).

## How Retro uses this
- Result in one line = a comparison of what the meeting was supposed to deliver (the owner's question, the roles' mandates) with what it delivered (synthesis, decisions, thumbs down) [5][6].
- Every claim points to a specific meeting file (data package, role position, Reviewer finding, synthesis). Without a file, nothing gets written [1].
- "What was caught late": describe what the role had in the package and in its mandate at that moment and why it did not catch it (data was missing, the mandate did not ask for it, the chapter is silent on it). Not "the CFO should have seen it" [4].
- Look for the cause in the system: the role's mandate, a handbook chapter, a missing exam question, a missing company lesson. Not "the role wasn't paying attention" [1][2].
- At most 5 changes ranked by value [5]. Each has the exact wording, the place, evidence and a verifiable end state, which is the role's exam [2][3]. The limit of 5 is our choice, the sources do not give a fixed number.
- When a good result came about by chance (the role was right for the wrong reasons), it belongs under "where we got lucky" [3].
- When the meeting went well: one sentence, no proposals. Don't produce tasks just to have some [4].
- The owner's decision is not judged. A thumbs down or a returned decision is a fact about what the roles were missing, not a dispute with the owner.

## Common mistakes
- Judging a role by an outcome that was not known at the time of the meeting (hindsight) [4].
- Looking for a single root cause even when several things together led to the error [4].
- Vague changes ("sharpen the analysis", "watch cash flow") without exact text and without an exam [2].
- A step like "the role should be more attentive" instead of a change to the mandate, a chapter or an exam [1][2].
- Too many changes at once: nothing gets finished and you can't tell what helped [2][5].

## Sources
[1] Postmortem Culture: Learning from Failure (Site Reliability Engineering, kap. 15), Google / O'Reilly, 2016, https://sre.google/sre-book/postmortem-culture/, accessed 2026-12-16
[2] Postmortem Culture: Learning from Failure (The Site Reliability Workbook, kap. 10), Google / O'Reilly, 2018, https://sre.google/workbook/postmortem-culture/, accessed 2026-12-16
[3] Example Postmortem (Site Reliability Engineering, příloha D), Google / O'Reilly, 2016, https://sre.google/sre-book/example-postmortem/, accessed 2026-12-16
[4] Debriefing Facilitation Guide, Etsy, 2016, https://github.com/etsy/DebriefingFacilitationGuide (kapitoly Introduction a The Art of Asking Questions), accessed 2026-12-16
[5] The Scrum Guide, Ken Schwaber a Jeff Sutherland, 2020, https://scrumguides.org/scrum-guide.html (oddíl Sprint Retrospective), accessed 2026-12-16
[6] TMD publishes training circular to augment FM and ADP 7-0 (TC 7-0.1 After Action Reviews), Training Management Directorate, U.S. Army, 2025, https://www.army.mil/article/283214/, accessed 2026-12-16
