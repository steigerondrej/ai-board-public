# Developing the board: rules for changing roles, exams and scenarios

Applies only when you are changing the board itself (roles, handbooks, exams, scenarios, scripts). For operation on a company, the `CLAUDE.md` in the repo root applies.

The repo is the **product**: roles, their knowledge and exams. It contains no data or lessons of any real company. A real company is connected by a path to its folder (see `docs/architecture.md`).

## Before you change anything
- Read `docs/principles.md` and `docs/plan.md`.
- Run exams with the script `scripts/exam.py`, board meetings on the test company with `scripts/meeting_test.py` and the meeting check with `scripts/meeting_check.py`.
- Work on a role according to `roles/_template/` and the standard in `docs/knowledge-standard.md`.

## Rules
- **Roles are built one at a time with the owner.** Show the draft of the mandate, handbook and exam first, then write it down.
- **Every role has a card** (`roles/<role>/card.md`): principles, sources, the product's own rules and unverified claims. Update it when the handbook changes.
- **Knowledge without a source does not belong in the handbook.** Sources of level 1 and 2, never Wikipedia. Mark whatever comes from the model's general knowledge with 🟡.
- **A role change = an entry in `changelog.md` and a new exam.** Without a passed exam, a change does not count as done. A small change (a patch) is fine with a check exam, and the full exam goes in stages (`docs/certification.md`).
- **Save tokens (20 Dec 2026).** One development phase = one session: done, write to `STAV.md`, new session. Do mechanical work (renaming, texts, commits, translations) on Sonnet. Run exams only with the product owner's knowledge. For a repeated run caused by a test error, first fix it on one question, not with a whole exam.
- **Nothing company-specific belongs in the repo:** names of people, numbers, access, lessons of a specific company. Those belong in the company folder outside the repo. Exception: the made-up `company/_test/`.
- **No writes to external systems** from roles without the owner's explicit "yes".
- The repo is in English: plain language, no em dash. Titles of Czech laws and authorities stay in the original.
- Agent definitions in `.claude/agents/<role>.md` are generated from the template `roles/_template/agent.md`. They point to the role's files and do not copy the content.
- **Public copy:** `steigerondrej/ai-board-public` is content only, without development history. It is updated with `python3 scripts/publish.py "co se změnilo"` after a commit and with the product owner's knowledge. So never put anything company-specific or internal into versioned files (the private repo's history does not go out, the content does).
