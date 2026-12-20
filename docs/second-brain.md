# Second brain: the company's knowledge base

The board is only as good as its knowledge of the company. The board's memory (the company folder: goals, metrics, decisions, lessons) is one piece. The second brain is wider: everything you know about the company and your work that you otherwise keep explaining to AI over and over. If you have one, the board reads from it. If you don't, the Guide helps you set one up when connecting your company.

## Three situations

| You have | What happens when connecting |
|---|---|
| **Nothing** (notes in your head, in emails, scattered documents) | A small knowledge base is created from the skeleton below. The company folder for the board becomes part of it. |
| **Your own knowledge base** (a folder of notes, Obsidian, a workspace for Claude) | Nothing is rebuilt. You go through it together and decide for each part: the board reads it where it is / merge it into the board's memory / leave it aside. The company folder for the board can live inside your knowledge base. |
| **Your own skills, agents and scheduled tasks** (say your own CMO and regular meetings) | You go through them one by one: what it does, what it overlaps with in the board, and you decide: keep alongside, merge, replace with the board (the old one is archived), or use as a data source. Details: `roles/pruvodce/knowledge/existing-setup.md`. |

## Starter skeleton

```
<báze>/
├── CLAUDE.md        who you are, how you work, how to talk to you (Claude reads it on its own at every start)
├── index.md         catalog: one line per file, what is in it
├── facts.md         hard numbers with the date verified and a source (prices, limits, deadlines)
├── people/            one file per person or partner
├── know-how/        step-by-step procedures
├── zdroje/          originals (contracts, exports, materials), do not edit
├── vystupy/         finished analyses and reports
├── inbox/           everything new lands here, sorted once a week
└── company/           the board's memory (created by connecting: company.md, metrics, decisions, lessons, board meetings)
```

Start small. Ten good files are worth more than a hundred imported ones. You approve the structure, the Guide only proposes it.

## Rules that keep the knowledge base from going stale

1. **Every fact has one home.** A number lives in `facts.md` with a date and a source, other files point to it. A fact copied in five places drifts apart over time, and AI answers confidently from whichever copy it happens to read.
2. **Originals are not edited.** What came from outside lies in `zdroje/` unchanged. Notes are an extract. When a note doesn't fit, the original is still there.
3. **Decisions are written down with the reason**, including rejected ones. In the board, the Librarian does this in `company/decisions.md`. The board then doesn't reopen the same thing without a new argument.
4. **When you explain something to AI a second time, it belongs in the knowledge base.** A rule or preference goes to `CLAUDE.md`, a procedure to `know-how/`, a number to `facts.md`.
5. **A short tidy-up once a week**: sort the inbox, complete the catalog, mark outdated facts. In the board, the Librarian does this.
6. **Passwords and keys never belong in the knowledge base.** They belong in Claude connectors or in `.env`.
7. **Version it** (git, or at least a backup). Every change can be undone.

## How the board uses it

- When connecting, the Guide reads your knowledge base as source material and takes into the company folder only what the board needs (goals, metrics, decisions, lessons). It writes where each thing came from into `connect.md`.
- At a board meeting, roles read the company folder. When the folder is inside your knowledge base, the Data analyst and the roles can also look up `facts.md` or `people/` in it (read-only).
- The board does not write to your knowledge base outside the company folder. Proposed changes (a new lesson, a corrected fact) go to the queue.

## Sources
- Anthropic, Claude Code: Manage Claude's memory (CLAUDE.md and how it is loaded), https://code.claude.com/docs/en/memory, verified 2026-12-18.
- Forte, T. (2022): Building a Second Brain. Atria Books (the idea of external memory, sorting by what the information is needed for).
- Karpathy, A. (2025): LLM wiki (originals as an immutable layer, notes as their extract, a file catalog for AI), https://gist.github.com/karpathy.
