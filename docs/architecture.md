# Architecture

## Five layers of every role

| Layer | What it is | Where |
|---|---|---|
| **1. Mandate** | What the role is responsible for, what it never does, who it reports to, what output it delivers | `roles/<role>/role.md` |
| **2. Field knowledge** | A verified handbook from primary sources, chapters with a date and expiry, a list of places for updates | `roles/<role>/knowledge/`, `roles/<role>/sources.md` |
| **3. Company memory** | Lessons, decisions including rejected ones, business context | `<company>/lessons/`, `<company>/decisions.md`, `<company>/company.md` |
| **4. Data** | The company's numbers, read-only, prepared by the data analyst | `<company>/data.md` (sources and access), package in `<company>/meetings/<date>/data.md` |
| **5. Proof of quality** | Entrance exam and score from operation | `roles/<role>/exam/`, `<company>/score.md` |

Layers 1, 2 and 5 (the exam) are the **product**: the same for every company, in this repo. Layers 3, 4 and the score belong to the **company**: they sit with the company (in its knowledge base), not in this repo.

## How it runs in Claude Code

Roles are Claude Code agents (`.claude/agents/<role>.md`). Claude Code can nest agents up to three levels below the main conversation and run dozens of them at once (verified in the documentation on 16 Dec 2026: code.claude.com/docs/en/sub-agents).

What an agent is, what a scenario and a script are, who may call whom, which models, and how the board meeting, the watchdog, learning and the exam work: [orchestration.md](orchestration.md).

The owner always talks to the Chief of Staff. Depending on the question, it calls a specific role ("ask the CFO...").

## Connecting your company

The repo with the board doesn't know any company. A company is a folder with a fixed structure (template `company/_template/`) that lives in the company's knowledge base, for example in the owner's second brain. The board is given the path to it and reads:

- `company.md`: business, goals, metrics and their caps, who is who, what counts as a "big decision", links into the rest of the knowledge base,
- `data.md`: where to get numbers from (connectors, databases), read-only,
- `decisions.md`: the decision log including rejected ones,
- `lessons/`: what the company has learned, one file per lesson (`YYYY-MM-<topic>.md`) with a "Applies to roles" line; a superseded lesson stays with a link to the new one,
- `meetings/`, `score.md`: outputs and results.

For tests there is a fictional `company/_test/` with deliberately prepared lessons and traps. It is used to verify that roles really work with company memory.

## Distribution (later)

Claude Code can package the board as a **plugin** (agents, skills and tests in one) and has official testing for it, `claude plugin eval` (cases, grading criteria, comparison with and without the plugin). That is the natural path to a product for other CEOs, before there is an app. ⚠️ [to verify in the exam phase]: whether `plugin eval` is enough for our exams, or whether we keep our own graders.

## What the app will be (phase 5)

It will be decided based on what hurts after operating in Claude Code. Options: a ready-made open source dashboard on top of our agents, our own app, or a simple dashboard over the board meeting files. If our own app, it will also contain people's tasks (today ClickUp and similar tools).
