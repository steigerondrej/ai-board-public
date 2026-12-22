# Existing setup: base, skills, agents, scheduled tasks
Verified: 2026-12-18 · Valid for: 6 months · Sources: [1], [2], [3], [4], [5]
Context: an owner who already works with Claude (or another AI) and has their own notes, skills, agents or recurring runs. For an owner with nothing, this chapter does not apply; `docs/second-brain.md` applies (setting up the base).

## Why do this before connecting
The board must not start a second, mismatched memory and a second set of meetings next to the existing ones. Two weekly marketing meetings with the same data and different thresholds give the owner two different answers, and neither will hold. What the owner already has is also the best input: their skills and notes contain thresholds, data sources, past decisions and their style.

## Inventory (read-only, with the owner's consent, paths outside the repo only those the owner gives or confirms)
| What | Where to look [1][2][3] | What matters to the board |
|---|---|---|
| Base, notes | a folder the owner names (workspace, Obsidian, Drive); `index.md`, `CLAUDE.md` | goals, facts, people, decisions, lessons, style |
| Instructions for Claude | `~/.claude/CLAUDE.md`, `CLAUDE.md` in their projects, `CLAUDE.local.md` | rules and preferences that could clash with the board |
| Skills and commands | `~/.claude/skills/*/SKILL.md`, `<project>/.claude/skills/`, `.claude/commands/` | what they do, thresholds, data sources, rhythm |
| Agents | `~/.claude/agents/`, `<project>/.claude/agents/` | roles that overlap with the board |
| Scheduled tasks | `~/.claude/scheduled-tasks/*/SKILL.md` (the brief); when they run is shown on the Scheduled page in the Claude app, have the owner open it [4] | what already runs on its own and when |
| Connectors | MCP tools available in the session | data sources (read-only) |
| Hooks | `~/.claude/settings.json`, `.claude/settings.json` (hooks section only) | what is triggered automatically |

`.env` files, keys and passwords are never opened, not even during the inventory.

## Decisions item by item (the owner decides, you propose)
For each item, one line in `connect.md`, section **What you already have**: what it is, what it does (1 sentence), what it overlaps with in the board, your proposal, the owner's decision, status.

| Decision | When to propose | What happens |
|---|---|---|
| **Board reads where it is** | base, facts, people: live and maintained | the path goes into `connect.md` and `data.md`; the fact is not copied (one home) |
| **Merge** | a skill or agent overlaps with a board role and carries company knowledge | company content (thresholds, sources, team, past decisions, style) is rewritten into the company folder (`metrics.md`, `data.md`, `company.md`, `lessons/`, `decisions.md`, `owner-style.md`) with a source; **general know-how** goes as a proposal to `roles/<role>/proposals/` (a role changes only through the Librarian and an exam) |
| **Replace with the board** | the board does the same thing and the owner does not want two versions | the old skill, agent or task is **moved to an archive** (the owner decides where), never deleted; the owner pauses the scheduled task in the app once the board takes over its rhythm |
| **Use as a data source** | a skill or script can pull numbers (ads, CRM) | write it into `data.md` as a "read-only via …" source, test query via the Data analyst |
| **Leave alongside** | does not overlap with the board, or the owner wants to keep it | just record it; watch for name collisions and duplicate runs |

Any action outside the company folder (moving to an archive, pausing a task, editing their `CLAUDE.md`) only after an explicit "yes" for that specific item. Deleting only after "yes, delete".

## Collisions to watch for [1][2][5]
- **A personal skill with the same name wins over a skill in the repo.** If the owner has their own `meeting`, `connect` or `morning-coffee` in `~/.claude/skills/`, theirs runs, not the board's. Solution: rename their skill (after a "yes"), or replace it.
- **For agents it is the other way around:** an agent in the repo (`cfo`, `cro`...) overrides the owner's personal agent with the same name. In the repo their agent then does not run; tell them so.
- **CLAUDE.md files add up** (personal, parent folders, project). In a conflict it is not defined which rule Claude will follow. If the repo sits inside their base, the base's `CLAUDE.md` is loaded too. List the conflicts (language, when to ask, where to save) and propose one wording.
- **Duplicate runs:** their weekly meeting and the board meeting on the same day over the same data. Propose one.

## Order in connecting
1. Ask what they already have (base, skills, agents, recurring runs). Nothing → `docs/second-brain.md`, offer setting up the base, do not push it.
2. Inventory according to the table, result at most 15 lines, sorted by overlap with the board.
3. The owner decides item by item (it is enough to say "1 merge, 2 leave, 3 replace"). Write it into `connect.md` right away.
4. Do the merge in step 5 of connecting (setup in pieces) as input; replacements and archiving only after the trial meeting, not before (so the owner is not left without either for a while).

## Common mistakes
- Rebuilding the owner's base into the board's structure. The base is theirs; the board adapts and reads.
- Copying facts into the company folder, so they exist twice and drift apart.
- Editing a board role directly based on the owner's skill, without a proposal and an exam.
- Deleting or switching off an old skill or task before the board demonstrably runs.
- Overlooking a name collision and wondering why `/meeting` does something different.
- Reading `.env` or settings with keys "for the inventory".

## Sources
[1] Anthropic, Claude Code: Extend Claude with skills, https://code.claude.com/docs/en/skills.md (umístění skillů, přednost osobní před projektovým), verified 2026-12-18.
[2] Anthropic, Claude Code: Subagents, https://code.claude.com/docs/en/sub-agents.md (umístění, přednost projektového před osobním), verified 2026-12-18.
[3] Anthropic, Claude Code: Manage Claude's memory, https://code.claude.com/docs/en/memory.md (CLAUDE.md se sčítají, rozpory nejsou rozhodnuté), verified 2026-12-18.
[4] Anthropic, Claude Code: Desktop scheduled tasks, https://code.claude.com/docs/en/desktop-scheduled-tasks.md (zadání úloh v `~/.claude/scheduled-tasks/`), verified 2026-12-18.
[5] Anthropic, Claude Code: Hooks, https://code.claude.com/docs/en/hooks.md (kde se hooky nastavují), verified 2026-12-18.
