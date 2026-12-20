# Orchestration: who calls whom, and when

## Five building blocks

| Block | What it is | Has its own judgment? | In Claude Code | Examples |
|---|---|---|---|---|
| **Agent** | A role with a mandate, knowledge and its own context | yes | `.claude/agents/<id>.md` (points to `roles/<id>/`) | Chief of Staff, CRO, Reviewer |
| **Scenario** | A procedure: who, in what order, what gets handed to whom, what gets saved | no, the agent that started it carries it out | skill `.claude/skills/<nazev>/` | board meeting, morning standup, exam |
| **Script** | A mechanical step that always gives the same result | no | `scripts/` | output length check, chapter validity check, score calculation |
| **File** | Memory and state | no | company folder, `roles/` | `rozhodnuti.md`, `fronta.md` |
| **Trigger** | When a scenario starts | no | scheduled task or the owner | weekdays 6:00, "call a board meeting" |

The rule: **only what needs judgment is an agent.** What can be described as a procedure is a scenario; what can be calculated is a script.

Agents are all the roles in the [org chart](organigram.md) (33). **Not** agents: the board meeting, morning standup, learning round, exam and connecting your company (scenarios), and the length, validity and score checks (scripts).

## Levels and who may call whom

Claude Code can nest agents at most three levels below the main conversation. We use two and keep one in reserve.

| Level | Who | Whom they may call | Who calls them |
|---|---|---|---|
| **0** | **Chief of Staff** = the main conversation. The owner always talks to this role | board, independent roles, services, analytics | owner or trigger |
| **1** | CRO, COO, CFO, CPTO | their specialists and the Data analyst (follow-up question on data) | Chief of Staff |
| **1** | Devil's advocate, Reviewer, Exam grader, Retro, Data analyst, Librarian, Researcher, Guide | nobody | Chief of Staff (scenario), the Data analyst also by board members |
| **2** | Specialists | nobody (they have no tool for calling agents) | only their superior |

A specialist from another team is never called directly. When the CRO needs the CFO's view, they say so in their position, and the Chief of Staff handles it as a conflict or a follow-up question.

## Who sees what

| Who | Sees | Does not see |
|---|---|---|
| Board member at a board meeting | data package, company folder, outputs of their specialists | positions of other board members (independence) |
| Specialist | data package, company folder, the brief from their superior | other specialists |
| Reviewer, Exam grader | the result, the data, the key or the rules | how the author reasoned |
| Retro | everything from the board meeting | |
| Chief of Staff | everything | |

## Models

| Group | Model | Why |
|---|---|---|
| Chief of Staff, board, Data analyst, Guide | Opus | decisions and synthesis |
| Specialists | Opus (later the cheapest one that passes the exam) | not optimizing yet |
| Exam grader | Sonnet | since 20 Dec 2026 to save usage (before: Opus, earlier Fable). Checked by re-grading two past exams (51 answers): 94 % point agreement with Opus, same run verdicts and critical errors, Sonnet slightly stricter, grading half the cost. A different model than the Opus roles, so it does not favor its own style (Panickssery et al. 2024). Spot-check calibration by the owner stays |
| Devil's advocate | Fable | a different model from the board, strongest at judging someone else's work; runs only on big decisions (1-3 times a month) |
| Retro | Opus | since 17 Dec 2026 instead of Fable because of usage limits. The same model as the board is acceptable here, because it analyzes mistakes documented in the board meeting files (Reviewer findings, owner corrections), not text quality |
| Reviewer, Researcher, Librarian | Sonnet | frequent and more mechanical tasks, a different model from the authors |

The model is one line in the agent definition and can be changed without touching the role.

## Six scenarios

| Scenario | Trigger | Flow | Waits for the owner? |
|---|---|---|---|
| **Conversation** | the owner asks | Chief of Staff → roles as needed → Reviewer → answer | the owner is present |
| **Board meeting** | weekly (default Tuesday, done by 6:00) or "call a board meeting" | Data analyst → board all at once (+ their specialists) → Reviewer → synthesis and conflicts (max. 3 rounds) → Devil's advocate on big things → triage → minutes → Retro | **no**, the result waits in the queue |
| **Morning standup** | weekdays 6:00 | Data analyst → roles on metrics outside their band → Reviewer → triage → catalog actions with autonomy are executed, the rest goes to the queue → Morning coffee summary | **no** |
| **Learning round** | weekly (default Monday 4:00), skill `kolo-uceni` picks roles by their rhythm and chapter validity | Researcher → Librarian → exam → log | **no**, monthly summary |
| **Exam** | after a role change, quarterly, ad hoc; continuous spot check weekly | general (test company) and company-specific (real company): the role answers questions in a clean context → Exam grader → for the company exam the cause of the error → results, missing context and data go to the connecting backlog | **no**, spot check in the queue |
| **Connecting your company** | new company, new position, connecting backlog | Guide: from materials or by interview, setup, data, knowledge, proactivity, trial run ([onboarding.md](onboarding.md)) | yes for the interview; working through the backlog runs on its own |

## The board meeting step by step

```
Trigger (Tuesday, done by 6:00)
 │
 ├─ 1. Data analyst ─────────────► porady/<datum>/data.md
 │
 ├─ 2. All at once, they don't see each other:
 │     CRO ──► their specialists ──► stanovisko-cro.md
 │     COO ──► …                 ──► stanovisko-coo.md
 │     CFO ──► …                 ──► stanovisko-cfo.md
 │     CPTO ─► … (if enabled)    ─► stanovisko-cpto.md
 │
 ├─ 3. Reviewer checks every position (fails → back once)
 ├─ 4. Chief of Staff: conflicts (max. 3 rounds of questions to roles), priorities, decisions for signature
 ├─ 5. Devil's advocate on every big decision
 ├─ 6. Triage: what the Chief of Staff may do alone, what goes to the owner's queue
 ├─ 7. Librarian: writes to rozhodnuti.md, pouceni/
 └─ 8. Retro ──► porady/<datum>/retro.md
                         │
                         ▼
               fronta.md + weekly summary for the owner (1 screen)
```
