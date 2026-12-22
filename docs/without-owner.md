# How the board runs without me

The board has three regular runs. All of them run on their own, never ask you anything and never wait for anything. In the morning you find a result, not a question.

| Run | When (default) | What it does | Where you find the result |
|---|---|---|---|
| **Morning coffee** (`/morning-coffee`) | weekdays 6:00 | the Data analyst goes through the daily metrics against their bands; for a deviation the responsible role finds the cause and proposes an action; the Reviewer checks the numbers; the Chief of Staff executes only permitted actions and puts the rest in the queue | `<company>/morning-coffee/<date>.md`, one screen |
| **Board meeting** (`/meeting`) | once a week, day set in `rhythm.md` | the whole meeting: data, positions, review, conflicts, Devil's advocate, summary for signature | `<company>/meetings/<date>/summary.md` |
| **Learning round** (`/learning-round`) | once a week, default Monday 4:00 | picks the roles due by their rhythm (weekly, monthly, quarterly) and chapters past their validity; the Researcher goes through sources, the Librarian prepares a handbook change, which goes live only after a passed exam; at most 3 roles and 1 exam per round | `learning/<date>.md`, with a connected company also `<company>/learning/`; monthly summary |

You set the time, day and channel in `<company>/rhythm.md` and `<company>/setup.md`.

## What the board may and may not do without you

- **May:** read data (read-only), write to the company folder, call its own roles, and execute an action from the `actions.md` catalog that you approved in advance ("automatically", or a type the Chief of Staff already handles independently according to `autonomy.md`). Always within the action's limit and with an entry in `decisions.md`.
- **May not:** anything else. A new action, anything outside the catalog, anything over the limit, anything irreversible. That goes to `queue.md` with a "valid until" date; if you don't decide by then, nothing happens.
- **When it hits a wall** (missing data, a tool that isn't permitted): it doesn't stop and doesn't ask, it writes "missing: …" and carries on without it. You will see it in the Morning coffee.
- The tools allowed for runs without you are a fixed base plus lines in `<company>/permissions.txt` (read-only connectors). The Guide sets them up when connecting your company and you approve them.

## How to schedule it (once, when connecting)

**Recommended: a scheduled task in the Claude app (desktop, Code tab).** Scheduled → New task → turn on "Only on this computer" → Local folder = this repo → schedule Weekdays 6:00 → prompt `/morning-coffee` → permissions Accept edits. The same for a second task for the board meeting (once a week, prompt `/meeting`) and a third for the learning round (Monday 4:00, prompt `/learning-round`, with web access added in permissions for research). Then hit "Run now" once on each and allow reading from connectors permanently ("always allow"), so live runs never stop.
- It runs only while the app is open and the computer is awake (turn on "Keep computer awake" in the app settings). When the computer sleeps, the run is skipped; after waking up, one missed run is started (at most 7 days back).
- Source: [Claude Code, Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks.md).

**Without the app: launchd or cron.** The script `scripts/run.py morning-coffee` (or `meeting`, `learning-round`) starts Claude Code headless with pre-approved tools; whatever isn't allowed is refused and the run continues. The log is in `<company>/logs/`. The computer must be awake at that time. Connectors must be signed in once in a regular session (you can't sign in headless). Source: [Claude Code, headless](https://code.claude.com/docs/en/headless.md).

**Cloud (`/schedule`) is not suitable:** it runs on a copy of the repo from GitHub and does not see the company folder on your machine.

## Who is responsible for what

- **Chief of Staff** makes sure the run finished and says in the Morning coffee what was done and what is missing.
- **You** decide the queue items whenever you like. The answer can be yes, no, or adjust.
- **Reviewer** lets through only numbers with a source and actions within the role's mandate.

## The learning round and your copy of the repo

The learning round changes the roles' handbooks in your copy of the repo (only after a passed exam) and does not commit. When you later pull a new version of the board, git shows you where your changes meet the new ones. The round spends the most on exams: hence at most one per round and only when a handbook really changes.
