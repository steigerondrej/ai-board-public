# Continuous learning of roles

A handbook written once goes stale. SEO, ad platforms and AI change by the month, taxes and law with every amendment. That is why every role has a regular learning rhythm, and a change in knowledge goes live only after an exam.

## Rhythm by how fast the field moves

| Speed | Fields (examples) | How often sources are reviewed | Chapter validity |
|---|---|---|---|
| **Fast** | Ad platforms, SEO and AI search, AI tools | weekly | 3 months |
| **Medium** | Conversion and web, creative, measurement, processes, product | monthly | 6 months |
| **Slow** | Finance, reporting, taxes and law | quarterly + at every amendment | 12 months |

A role's rhythm is in the header of its `sources.md`.

## Where a role learns from

1. **Primary sources** (level 1): platform changelogs and help pages, official blogs, the statute book, regulators.
2. **Open libraries of skills and playbooks** (level 2): public collections of procedures for AI agents under MIT and similar licenses. We treat them as good starting material, not as truth:
   - every claim we take over is verified against a primary source, or marked 🟡,
   - we watch what context they were written for (B2B, SaaS, e-shop…) and record it in the chapter,
   - in `sources.md` we keep the version (date, commit) we built on, and follow their updates,
   - the license and author are recorded in `THIRD_PARTY.md` (a condition of the MIT license, and a necessity for a product).
3. **Academic research** (level 2), mainly **MIT**: Sloan School of Management and MIT Sloan Management Review (management, strategy, marketing, finance), Initiative on the Digital Economy (AI and productivity, digital markets), Center for Information Systems Research (IT and data in companies), CSAIL (AI). Each quarter the Researcher goes through what has been published there for each role's field. We take research as a strong argument, not as a rule: the chapter also needs the sample, field and year, and when the conclusion does not hold for a small company.
4. **Practice:** gaps the role hits while working, and findings from the Retro and the Reviewer.

## How one learning round runs

0. **Who is up:** the skill `learning-round` (a scheduled task, once a week) runs `scripts/learning_round.py splatne`: roles that are overdue by their rhythm or have a chapter past validity. At most 3 roles and 1 exam per round, the rest next time.
1. **The Researcher** (a scheduled task by the role's rhythm) goes through `sources.md` since the last round and writes for each piece of news: *changes the handbook / adds to it / has no effect*, with source and date.
2. Whatever changes or adds to the handbook is saved as a proposal in `roles/<role>/proposals/`.
3. **The Librarian** merges the proposals, edits the chapter and for every substantial change **adds an exam question** (type A or B), so that the new knowledge is verified.
4. **The role's exam.** If it passes: the change goes live, an entry goes into `changelog.md`. If it fails: the old version stays and the proposal goes back for rework.
5. **Summary for the owner** once a month, 1 screen: what changed in the fields and what it means for the company. Only things that change recommendations.

## Safeguards

- A chapter past validity is marked ⚠️ in the role's answers until the Researcher verifies it.
- The Researcher changes nothing directly. It only proposes. The Librarian writes to the handbook, the exam lets it go live.
- When the Researcher finds nothing two rounds in a row in a fast field, the source is suspect, not the field: the Librarian checks whether `sources.md` still points to the places where news actually appears.
