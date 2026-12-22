# Proactivity and the Chief of Staff

The board doesn't just wait for the board meeting. It watches agreed metrics, and when they move, it proposes or carries out a pre-agreed action. The Chief of Staff or the owner decides.

## Automation never waits

Scheduled runs (board meeting, watcher, learning, exams) run while the owner sleeps. So the following applies:

1. **No automatic run stops because of the owner.** It never asks and never waits for confirmation. Whatever needs the owner is written to `<company>/queue.md` and the run continues.
2. **What is pre-approved happens.** Catalog actions the owner has allowed (automatically or after calibration) are executed right away.
3. **What isn't approved is not done and waits in the queue.** Every queue item has a "valid until" date. If the owner doesn't decide by then, nothing happens and the item expires. The exception is only actions the owner explicitly marked in the catalog as "if I don't answer by X, do it".
4. **Permissions are set in advance.** Every trigger has a list of tools it may use (reading data, writing to the company folder, catalog actions). It is set once when connecting your company ([onboarding.md](onboarding.md)). When a run hits something outside the list, it doesn't ask: it writes "missing permission: …" to the queue and continues without it.
5. **In the morning the owner finds a result, not a question.** The Morning coffee shows what ran, what was executed and what waits in the queue.

## How it runs

```
Morning standup (weekdays, default 6:00, see [setup.md](setup.md))
  → Data analyst pulls the watched metrics
  → deviation from the band?  no → nothing, just a line in the daily log
                              yes → responsible role: cause + proposed action from the catalog
  → Reviewer (numbers, source, mandate)
  → Chief of Staff: may I do this alone (or is it automatically allowed)?
       yes → execution (catalog actions only, preview first) → entry in the log
       no  → queue.md (valid until …) → the run continues
  → Morning coffee for the owner
```

## What the company sets up

**`<company>/metrics.md`: watched metrics**

| Metric | Definition | Source | How often | Normal band | Alert at | Act at | Watched by role |
|---|---|---|---|---|---|---|---|

**`<company>/actions.md`: catalog of pre-agreed actions.** The owner approves every item. An action outside the catalog always goes to the owner.

| ID | Trigger (metric and threshold) | Action (concretely) | Limit (how much, how often) | Reversible? | Executed by (role, tool) | Who decides | If the owner doesn't answer |
|---|---|---|---|---|---|---|---|

**A met trigger is not an obligation (owner, 16 Dec 2026).** The specialist always reports that the trigger was met, but recommends what they themselves think, including not carrying out the action, with a reason and a date when they will reassess. When they recommend not carrying out the action, the owner decides, even if the action otherwise has autonomy (neither the Chief of Staff nor the automation executes it at that moment).

"Who decides" is one of: **automatically** (the owner allowed it in advance, no calibration), **Chief of Staff** (after calibration), **owner**. "If the owner doesn't answer": by default *nothing*, otherwise *do it after X hours*.

Example: "A3 · cost per conversion in campaign X is above 150 % of the band 3 days in a row · reduce the campaign's daily budget by 20 % · max. once a week, down to 50 % of the original at the lowest · reversible immediately · Performance ads, ad account · Chief of Staff (after calibration)".

## Chief of Staff: when it may decide alone

It may do so only when **all** of the following hold at once:

1. the action is in the catalog and within its limit,
2. the owner explicitly allowed autonomy for this type of decision (see calibration),
3. the action is reversible,
4. the data is complete and the Reviewer found nothing,
5. the cause is clear, no role disagrees and nothing contradicts the company's decisions,
6. **the Chief of Staff is sure.** When it hesitates, that is a "no" and it goes to the owner.

**Never alone:** anything irreversible, money above the limit from settings, anything about people (hiring, pay, departures, shifts, performance reviews), contracts and terms, communication outside in the company's name, and the Chief of Staff's own proposals.

**Tasks for people:** it may independently only *pass on* a task a human has already decided (at the board meeting, in the action catalog). It does not choose on its own who gets what based on performance or behavior. The reason: an AI that assigns tasks to people based on their behavior or evaluates their performance is high-risk under the AI Act (Annex III, point 4(b)) ([Chief of Staff handbook](../roles/chief-of-staff/knowledge/triage-and-escalation.md)). ⚠️ To be verified by the Law and contracts specialist.

## Autonomy calibration

Autonomy is earned **per decision type**, not all at once.

1. **Blind learning:** decisions of each type go to the owner's queue. The Chief of Staff **writes its own verdict in advance into `calibration.md` (not into the queue) and shows it to the owner only after the owner decides.** In the queue, the Morning coffee or any output before the decision, the verdict is not there, not even as "hidden: …". If it showed it right away, the owner would anchor on it and the agreement would be inflated (automation bias, see the [handbook](../roles/chief-of-staff/knowledge/triage-and-escalation.md)). The run doesn't wait for the answer:
   ```
   A3 · campaign X: cost per conversion 3 days at 162 % of the band (source)
   Role proposal: reduce budget by 20 % (adjustable: by how much, for how long)
   YES / NO / adjust
   ```
   After the decision: "I would have decided the same (12th agreement in a row)" or "I would have decided differently, because …".
2. **Threshold by cost of error** (the owner changes the values in [setup.md](setup.md)):

   | Decision type | Threshold for requesting autonomy |
   |---|---|
   | cheap and reversible (under the limit) | 10 agreements in a row |
   | costlier (over the limit), but reversible | 20 agreements in a row and a good result on the last 5 |
   | irreversible, about people, contracts | never |

   Agreement with the owner is not proof the decision was good: even 10 agreements out of 10 allow a true error rate of up to about 26 %. That is why the **later outcome** is tracked along with agreement (was the Success target met, did the Stop-loss hold). Only the owner grants it, explicitly.
3. **Revocation:** autonomy for a given type goes back to learning when the owner reverses its decision, when an action's Stop-loss is hit, or when the type's results get worse. The owner can take it away at any time with a single word.

An overview is kept in `<company>/autonomy.md`:

| Decision type | Cost of error | Sent to owner | Agreements in a row | Last disagreement | Results (good / bad) | Status (learning / autonomous since / revoked) |
|---|---|---|---|---|---|---|

## What the owner receives

- **The queue** (`queue.md`): what waits for their decision, each item in the alert format (3 lines, see [communication.md](communication.md)) and with a "valid until" date. They answer whenever they want. The answer is not only yes or no: the proposal can be **adjusted** (amount, date, scope). People use a recommendation more when they can adjust it at least a little (Dietvorst et al. 2018, see the handbook).
- **Morning coffee** (every weekday, default 6:00): the output of the morning standup, see below.
- **Weekly summary** (default Tuesday 6:00): the result of the board meeting, at most 3 decisions for signature, what was done during the week, checks of Success targets and Stop-losses, the connecting backlog in one line. Once a month it includes a summary of learning and role scores.
- The owner sets the time and channel themselves ([setup.md](setup.md)). Alerts outside these two outputs only for things that would expire before the owner sees them.

## Morning coffee

A fast standup over the important KPIs, every weekday morning. It runs on its own (Data analyst, roles on metrics outside their band, Reviewer, Chief of Staff), and the owner gets one screen to read over coffee:

```
☕ Morning coffee · Tue 17 Dec

KPIs (against the normal band)
🟢 <metric>  <value>  (<change vs. yesterday / average>)
🟡 <metric>  <value>  (<change>)  ← what is going on, 1 sentence
🔴 <metric>  <value>  (<change>)  ← cause, 1 sentence

Stuck: <what is hanging, who owns it, deadline within 24 h; "nothing">
Overnight: <catalog actions that were executed; "nothing">
In the queue: <count>, expiring today: <what>
For today: <one thing that deserves attention, or "nothing, it's running">
```

- Only metrics marked as daily in `metrics.md`.
- **Stuck items:** tasks and decisions that aren't moving. What isn't resolved within 24 hours goes to the weekly board meeting (after Scaling Up, see the [handbook](../roles/chief-of-staff/knowledge/rhythm-and-meetings.md)).
- 🟢 metrics in a single line together when there are many. Attention belongs to 🟡 and 🔴.
- When everything is within the band, the Morning coffee is three lines long. That is good news, not a bug.

## Chief of Staff: the whole role

1. Triages decision proposals by the rules above.
2. Sends the owner the Morning coffee, the weekly summary and alerts.
3. Watches the deadlines for Success and Stop-loss checks and reminds about them.
4. Prepares the board meeting agenda and checks that decisions from the meeting were carried out.
5. Runs the board meeting: assembles positions, finds conflicts, prepares decisions for signature ([orchestration.md](orchestration.md)).

⚠️ A detailed specification of the Chief of Staff role comes as the first role in phase 2.

## Technique

- The morning standup is the skill `morning-coffee`, the board meeting the skill `meeting`. They are started by a scheduled task in the Claude app or by `scripts/run.py` from launchd or cron; how, what it may and may not do: [without-owner.md](without-owner.md) (verified 17 Dec 2026 in the Claude Code documentation).
- Executing an action: only through a tool that supports a preview (dry run), and always with an entry in `decisions.md`.
