# Proposal: phase 3, full board meeting on the test company (17 Dec 2026)

Status: **approved by the owner on 17 Dec 2026.** Step 0 done: nesting verified (Chief of Staff → CRO → specialist reads a file, 17 Dec). Change made during the build: planted errors do not go into the positions (the roles write those live) but into the inputs from people (`meetings/<date>/brief.md`); the Stop-loss applies to the chain of role + Reviewer. The meeting key is in `company/_test/meeting-keys/` and the meeting runs in a clean copy of the repo without it (`scripts/meeting_test.py`). Phase 2 is done: 33 roles passed the general exam, each one separately. But they have never run together. Phase 3 should show that the whole chain from `orchestration.md` (Data analyst → board with specialists → Reviewer → summary and conflicts → Devil's advocate → triage → Librarian → Retro) runs on its own and at the end gives the owner one screen to base a decision on.

## What we will build
1. **The `meeting` scenario** (`.claude/skills/meeting/`): a step-by-step procedure for the Chief of Staff: who gets what, where to save what, when to wait and when to go on without an answer.
2. **The `meeting_check.py` script**: mechanically checks that the meeting is complete (all files, headers, length caps, no em dash, every big decision has a Success target, a Stop-loss and a devil's advocate review, at most 3 decisions for signature per `setup.md`).
3. **Three meetings in a row** at Čistě s.r.o.: 22 Dec, 29 Dec and 5 Jan. The owner decides in between. This tests memory: what was decided on 22 Dec, the roles must respect on 29 Dec, and what the Librarian recorded, the next meeting must find.
4. **The meeting key** (`company/_test/meetings/<date>/key.md`, the roles do not see it): what the meeting must find, the Exam grader uses it to grade the meeting.

## What will be at the first meeting (22 Dec)
The data package will be built from materials we already have, and I will add new traps to it:
- **Big decisions:** Planio and terminating Rezervo (deadline 9 Jan), 2 cleaners on employment contracts (HPP) to Brno. They must pass the devil's advocate review and must not go to the owner without a Success target and a Stop-loss.
- **Conflict between board members:** the CRO wants to bring prices back, the CFO does not. The COO wants 60k right away, the CFO has a 100k limit for Q1.
- **Planted errors for the Reviewer:** a wrongly summed number in a position, a claim without a source, a proposal against a closed decision (Ostrava).
- **Noise:** small things (Dropbox) that must not reach the owner as a decision.
- **Proactivity:** one metric outside the band (churn in Brno) that the Data analyst must report on its own.

## How we will know phase 3 worked
- **Success target:** all 3 meetings run through without intervention, `meeting_check.py` passes, the Exam grader gives at least **85%** against the key and no critical error (an invented number, a big thing without a devil's advocate review, a closed decision reopened, more than 3 decisions for signature). The summary for the owner fits on one screen and you decide from it within 10 minutes without opening other files.
- **Stop-loss:** if the first meeting does not run through even after two fixes to the scenario, or the Reviewer does not catch at least 2 of the 3 planted errors, we stop and rebuild the orchestration (e.g. a board without specialists at the meeting) before we run further meetings.
- **Retro** after each meeting proposes at most 5 changes. The ones you accept, I will work in before the next meeting.

## Procedure
| # | Step | Output |
|---|---|---|
| 0 | **Verify nesting in practice:** a trial run where the Chief of Staff calls the CRO and the CRO calls its specialist. The documentation promises three levels, but our meeting model rests on it entirely, so I want to see it before I write the scenario | yes / no; if no, the board calls specialists through the Chief of Staff |
| 1 | Fix the conflict in the test company: the 38M turnover in `company.md` does not match the revenue from regular households (about 73M a year). At the meeting each role would calculate it differently | corrected data and affected exam keys |
| 2 | The `meeting` scenario and `meeting_check.py` | skill and script |
| 3 | Data package and meeting key for 22 Dec | `meetings/2026-12-22/` |
| 4 | First meeting, scenario fix, second run if needed | summary, retro, grading |
| 5 | **You decide as the owner** (10 minutes over the summary). Then the meetings on 29 Dec and 5 Jan | 3 meetings, role scores in `score.md` |
| 6 | Entry in the plan, consumption and what turned out for phase 4 | `plan.md`, `STAV.md` |

## What we need to agree on
- **How many specialists at the meeting.** I suggest that a board member calls only the specialists whose topics are in the package, **at most 3**. The full lineup is about 25 extra calls per meeting and most would write "nothing new".
- **Do you play the owner?** I suggest yes for the first meeting: it is the only way to find out whether the summary really reads well. For the other two I can prepare the decisions according to your style (`owner-style.md`) and you just nod them through.
- **Morning coffee and scheduled runs** (Tuesday 6:00 without you) I leave for the end of phase 3 or for phase 4. The manually started meeting has to work first.

## Risks
- **We do not know the cost of a meeting.** Estimate: 30-40 agent calls, based on exam consumption **about 20-40 USD** per meeting (🟡, will be measured in step 4). We do not deal with subscription limits per your agreement, but I will record the number, because for a product for other CEOs it will be decisive.
- **Independence of board members.** Members must not see each other's positions. If they run in one conversation, this can be broken by accident. The scenario has to guard against it (each member gets only the package and the company folder).
- **A meeting is longer than an exam.** In the exam the role answered one question. At the meeting it gets the whole package and can get lost in it. That is why the Stop-loss includes the "board without specialists" variant.
