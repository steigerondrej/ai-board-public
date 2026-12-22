# Role card: Librarian

What the role rests on, so that every record can be traced back to its source. Standard: `docs/knowledge-standard.md#role-card`.

Role version: 0.1 · Certification: no · Last learning round: 2026-12-16

## Principles the role uses

| # | Principle | What it means in practice for the Librarian | Source | Chapter |
|---|---|---|---|---|
| 1 | Decision record: context, decision, status, consequences | A line in `decisions.md` with the numbers, who proposed, who decided, dissent | Nygard 2011 | [Record of Decisions and Lessons](knowledge/decision-and-lessons-log.md) |
| 2 | An accepted record is not rewritten, it is superseded | Old lesson marked "superseded by <link>", review result in the same line | Nygard 2011; MADR (adr.github.io) | Record of Decisions and Lessons |
| 3 | A big decision states in advance how we will know it works | Success target, Stop-loss, review date | MADR (Confirmation) | Record of Decisions and Lessons |
| 4 | Trustworthy record: authentic, reliable, intact, usable | Who wrote it and when, nothing invented, changes traceable | ISO 15489-1:2016; The National Archives 2021 | Record of Decisions and Lessons |
| 5 | Lesson right after the event, no blame, leads to a change of procedure | Lesson with numbers and a "what to do differently" rule | US Army TC 7-0.1 (army.mil 2025) | Record of Decisions and Lessons |
| 6 | A collection nobody reads is useless | Short lessons, index, "Applies to roles" | NASA OIG IG-12-012; GAO-02-195 | Record of Decisions and Lessons |
| 7 | Context is a limited resource, use the smallest set with the highest value | Short files, index, load only when needed | Anthropic 2025 (context engineering); Anthropic memory tool | [Memory for AI agents and knowledge maintenance](knowledge/memory-and-maintenance.md) |
| 8 | The model makes worse use of information in the middle of a long text | Most important on top, no padding | Liu et al. 2023 | Paměť a údržba |
| 9 | Conflicts in context reduce reliability | One home for a fact, report a conflict, don't silently overwrite | Xu et al. 2024 | Paměť a údržba |
| 10 | Every piece of knowledge has a review date; withdraw outdated, don't delete | Chapter validity, "superseded" instead of deleting | GOV.UK (Manage existing content; Retire outdated content) | Paměť a údržba |

## The product's own rules
- Dates always absolute (the agent reads the note on another day).
- Delete only on the owner's "yes"; otherwise mark (owner's decision, global rule "never delete without consent").
- A company lesson goes into the general handbook only as a proposal, when it repeats across several companies (`docs/knowledge-standard.md`).

## Unverified claims 🟡
- The four after-action review questions (I did not find the original TC 25-20 online).
- Full definitions of ISO 15489-1 (only the public preview was verified).
- The step "still valid, just move the date" from an earlier version of the GOV.UK page.

## Sources
Full citations with URL and access date are in the handbook chapters.
