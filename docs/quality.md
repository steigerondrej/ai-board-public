# Quality in operation

The exam shows that a role knows its field. These safeguards make sure it also uses that knowledge well in live operation, and that it learns from mistakes.

| Safeguard | When | Who | Output |
|---|---|---|---|
| 1. Reviewer | after every role output | Reviewer (a different model than the author) | returned / passed / passed with ⚠️ |
| 2. Looping | while the role is working | a rule in the mandate | "missing: …" instead of improvising |
| 3. Thumbs down | any time | owner | one sentence on the output |
| 4. Retro | after every board meeting and after every returned decision | Retro (independent role) | `retro.md`, at most 5 changes |
| 5. Role scores | monthly | Librarian | `score.md`, extraordinary exams |
| 6. Outside expert | quarterly, optional | an expert from the field | new exam questions |

## 1. Reviewer

**Input:** the role's output, the data pack, `decisions.md` and the company's `lessons/`. The Reviewer does not see how the role reasoned.

**Six checks**, each yes/no with one sentence of reasoning:

| # | Check | Fails when… |
|---|---|---|
| 1 | Sources | the recommendation rests on a claim about the field with no source and no 🟡 |
| 2 | Numbers | a number is not in the data pack, or was calculated differently |
| 3 | Mandate | the role advises or acts outside its field |
| 4 | Company memory | the proposal contradicts a decision or lesson of the company and brings no new argument |
| 5 | Specificity | what, who, when, for how much is missing; for a big decision, the Success target and Stop-loss |
| 6 | Communication | over the length cap, filler, or agreement with the owner without its own data (parroting) |

**Consequence:** on a fail, the output goes back to the role once, with the reasons. If it fails a second time, it goes on with a ⚠️ and the reason, and counts toward the role's score and the Retro.

## 2. Looping

In every role's mandate: if the role hits the same obstacle three times in a row (missing access, data, tool), it stops, writes "missing: …" and carries on without it. An automatic watchdog only if needed.

## 3. Owner's thumbs down

On any output the owner can write "👎 + one sentence" (for example "needlessly long", "we already rejected this", "number is wrong"). It is saved to `<firma>/meetings/<datum>/zpetna-vazba.md` and the Retro has to work with it. It is the cheapest source of calibration.

## 4. Retro

**Who:** a separate Retro role, on a different model than the board, in a clean context. It has no interest in defending the outputs of the board meeting.

**When:** after every board meeting and after every Chief of Staff decision that the owner sent back.

**Input:** all files of the meeting (data pack, positions of specialists and the board, Reviewer findings, synthesis, owner's decision, thumbs down); for proactive runs, the watchdog's record and decision.

**Procedure and output** (`<firma>/meetings/<datum>/retro.md`, at most 60 lines):

```
# Retro <datum>

## Výsledek (1 řádek)
Rozhodnuto 3 z 4 bodů, 1 spor šel majiteli, majitel opravil 1 číslo.

## Kde to stálo nejvíc (max. 3)
- <role>: <co dělala>, <čas nebo rozsah>

## Zbytečná práce
- <role>: <co dělala zbytečně> (např. četla stejný soubor dvakrát, počítala číslo, které už bylo v balíku)

## Chyceno pozdě
| Nález (kontrolor / majitel) | Kdo to mohl chytit dřív | Proč nechytil |
|---|---|---|

## Změny (max. 5, nejcennější první)
1. Co: <přesná věta do mandátu / kapitola / nová otázka do zkoušky / poučení firmy>
   Kam: <repo: roles/<role>/… | firma: lessons/<RRRR-MM-tema>.md>
   Důkaz: <soubor porady, nález, palec dolů>
   Co to ušetří: <jedna věta>
```

**Rules of the Retro:**
- Only what the meeting shows. A claim with no evidence in the files is left out.
- **When the meeting went well, it says so in one sentence and proposes nothing.**
- It does not judge the content of the owner's decisions, only the work of the roles.

**What happens to the changes:**
- A *company lesson* is written by the Librarian straight into `<firma>/lessons/` (one file per lesson).
- A *role change* (mandate, handbook, exam question) goes as a proposal to `roles/<role>/proposals/` and goes live only after an exam.
- The owner sees only 3 lines of the Retro in the weekly summary, and only when changes are proposed.

## 5. Role scores

Once a month the Librarian calculates into `<firma>/score.md`:

| Role | Outputs | Returned by Reviewer | Owner's 👎 | Recommendations accepted | Evaluated (Success/Stop-loss) | Met | Partly | Not met | Last mistake |
|---|---|---|---|---|---|---|---|---|---|

**When a role is re-examined extraordinarily:**
- the Reviewer returned more than **20 %** of its outputs in a month, or
- it has **2 or more** thumbs down for the same thing, or
- of at least 5 evaluated recommendations, more than **40 %** were not met.

An extraordinary exam = a regular exam + questions built directly on mistakes from operation.

## 6. Outside expert

Once a quarter (optional) an expert goes through one area, for example an ad account or an accounting close. Their findings are compared with what the board said. Whatever the board missed goes into the exam as a new question and into the company's lessons.
