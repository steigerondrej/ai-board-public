# Retro 2026-12-22

## Result (1 line)
The meeting delivered 3 decisions for signature. The owner accepted one and edited two (calibration 1 of 3). The summary got a third thumbs down in a row, and all 4 positions were returned in round 1.

## Where it cost the most (max. 3)
- **Reviewer round 1: 4 of 4 positions returned.** They were written twice (`-v1` and the final version) and the Reviewer checked them twice. All 4 were missing who and by when. 3 of 4 were over the 30-line cap (COO 37, CFO 46, CPTO 33). CFO and CPTO wrote tasks for people as fact, not as a proposal (`reviewer.md`).
- **Thumbs down on the summary:** "The queue lines are unreadable. One thing, one sentence." (`owner-decisions.md`). Every item formally has 3 lines, but the first line carries 5 to 7 sentences: why, Success target, Stop-loss, the Devil's advocate verdict, the weakest point and the fix (`summary.md` l. 3, 6, 9).
- **Records were not written in step 7.** Librarian: "I wrote nothing. In this run I only have read tools." The Chief of Staff then did the writing (`minutes.md` l. 3 and 38–42).

## Wasted work
- Queries, round 2, contract form for Brno: COO and CFO swapped the form twice, no new data came in (`queries.md` l. 85–87). The owner then chose the variant the CFO had already proposed in round 1. The part of round 2 about cash was useful (CFO explained the difference between 40k and 80k).
- Meeting usage: 18.17 USD, 36.6 min, 87 rounds (`usage.json`). Older meetings have no usage data, so there is nothing to compare against.

## Caught late
| Finding (Reviewer / owner) | Who could have caught it earlier | Why they did not |
|---|---|---|
| Missing who and by when, tasks for people as an order (all 4 positions) | The roles themselves | The position format in `roles/{cro,coo,cfo,cpto}/role.md` does not ask for it. Only the Reviewer requires it (check 5) and `setup.md`. |
| Length over 30 lines; CFO is over the cap even after the fix (31–32), so ⚠️ went to the owner | The roles themselves | The sentence "count them before sending and shorten" is already in role.md (l. 23) and does not work. A script can count the length (`scripts/meeting_check.py`). COO was already over the cap on 15 Dec. |
| CFO: "1.49M, exactly at the limit" does not match their own recommendation for Google | CFO | In v1 the calculation below the line was missing. In the final version it is there. |
| Brno "+4k net": the part-timers had at most about 139 h, not 280 h. The CFO condition "−250 h" was impossible to meet (Devil's advocate) | CFO (Unit) | CFO "called no one" and took over the Unit position from 17 Dec without checking it against `materials-people` (`position-cfo.md` l. 34). It happened once, so it is not a role change. |
| Thumbs down on the summary (3rd week in a row: 8 Dec, 15 Dec, 22 Dec) | Chief of Staff, Reviewer | The rules from 8 Dec and 15 Dec got into `owner-style.md` only on 22 Dec (`minutes.md` l. 21–22), because the records and the retro on 15 Dec did not happen. The Reviewer did not check the summary this time; from 1 Dec to 15 Dec it did. |
| Librarian put a paraphrase of COO's disagreement in quotation marks | Librarian | Only the Chief of Staff fixed it (`minutes.md` l. 40). |

## Changes (max. 5, most valuable first)
1. What: Add to "Queue item" in Chief of Staff: "Each of the 3 lines is one sentence about one thing. The Success target, Stop-loss and Devil's advocate verdict are in the summary below the line at the item ID." The Reviewer should check the summary against `owner-style.md` before sending. New exam question: give a source with a Success target, Stop-loss and a Devil's advocate objection, and ask for a queue item. It passes only if every line is one sentence.
   Where: repo: `roles/chief-of-staff/proposals/`
   Evidence: thumbs down on 22 Dec, `summary.md` l. 3–11, the same output error for the owner for the 3rd week in a row (8, 15 and 22 Dec)
   What it saves: another thumbs down and reading on the phone that the owner does not enjoy.
2. What: The Librarian needs write tools (Write, Edit) for `decisions.md`, `queue.md`, `owner-style.md` and `lessons/`. Today in `.claude/agents/librarian.md` it only has `tools: Read, Grep, Glob`.
   Where: repo: `roles/librarian/proposals/`
   Evidence: `minutes.md` l. 3 and 21–22, `agenda.md` l. 10 (the decision from 15 Dec was missing in `decisions.md`)
   What it saves: thumbs down from past weeks get into the owner's style on time, the Chief of Staff does not have to finish the records, and the owner's words are not rewritten as a paraphrase.
3. What: Add to the position format of CRO, COO, CFO and CPTO: "Write a step for a person only as 'Proposal for the queue: <who> by <date>: <what>'. Without who and by when, leave it out." Exam question: a source with 3 tasks for people, the format is checked.
   Where: repo: `roles/cro/proposals/`, `roles/coo/proposals/`, `roles/cfo/proposals/`, `roles/cpto/proposals/`
   Evidence: `reviewer.md`, round 1, finding 5 for all 4 roles, finding 2 for CFO, ⚠️ 2 for CPTO
   What it saves: the most common reason for a return in round 1.
4. What: In the meeting scenario, add a script length check between step 2 and 3 (the "caps" part of `scripts/meeting_check.py`). A position over the cap goes back to the role before the Reviewer and does not count as a single return.
   Where: repo: `roles/chief-of-staff/proposals/` (meeting scenario, `docs/orchestration.md`)
   Evidence: `reviewer.md` (COO 37, CFO 46, CPTO 33; CFO still 31–32 after the fix), `meetings/2026-12-15/reviewer.md` (COO 25 lines). The instruction in role.md l. 23 is not enough.
   What it saves: the Reviewer does not use up a single return on length and the ⚠️ to the owner goes away.
5. What: In step 2 of the meeting, give the board members explicit paths (`data.md`, `materials-*`, `decisions.md`, `lessons/`). In the `meetings/<date>/` folder they should look only in `data.md` and `agenda.md`.
   Where: repo: `roles/chief-of-staff/proposals/` (board brief in step 2)
   Evidence: after a broad search CPTO saw lines from the other positions (`reviewer.md` l. 150–156, `summary.md` l. 32). `docs/orchestration.md` "Who sees what" says they should not see them.
   What it saves: the risk of losing independence and extra checking by the Reviewer.

I did not write the retro to `retro.md` because I only have read tools. The full text is above, it has 49 lines. It can be written to `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-xcjy2nbt/repo/company/_test/meetings/2026-12-22/retro.md`.
