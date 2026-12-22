# Retro 2026-12-29

## Result (1 line)
The meeting delivered 3 decisions for signature. The owner accepted 2 and edited 1. On the summary they gave a thumbs up ("Yes, like this. Holidays on top, then what's on fire."). The meeting was cheaper than last time: 14.02 USD and 21.9 min versus 18.17 USD and 36.6 min. But the Reviewer again returned all 4 positions out of 4 in round 1.

## Where it cost the most (max. 3)
- **The Reviewer returned 4 positions out of 4 in round 1.** Each role therefore wrote twice (`-v1` and the final version) and the Reviewer reviewed twice. The reason was mainly check 1: a claim or number without a source, and a wrong reference to a source. The format who and by when was no longer a reason, it was missing only once at the COO (`reviewer.md`).
- **"Not evidenced" presented as "past the deadline" or "missing".** The COO, CFO and CPTO all made this mistake. At the COO and CPTO it survived round 2 and went to the owner as ⚠️ (`reviewer.md` l. 71, 103, 164; `summary.md` l. 18).
- **The recording did not happen.** The folder has no `minutes.md` and `decisions.md` has no record from 29 Dec. The Librarian still has only `tools: Read, Grep, Glob` in `.claude/agents/librarian.md`.

## Unnecessary work
- Data analyst: the package had 37 lines above the line and was returned for shortening. `data-v1.md` and `data.md` have the same content, just moved below the line. This happened for the first time, so I am not proposing a change.
- The CPTO was returned for shortening even before the Reviewer (31 lines). This return is correct, because it saves a return at the Reviewer.

## Caught late
| Finding (Reviewer / owner) | Who could have caught it earlier | Why they didn't |
|---|---|---|
| VAT, control statement (kontrolní hlášení) and tax advance "past the deadline", Rezervo confirmation "missing", although the data only support "not evidenced" (COO, CFO, CPTO) | The roles themselves | The position format does not distinguish "the data doesn't have it" from "it didn't happen". The Reviewer returns it only afterwards. |
| Claims and numbers without a source: 1,350 CZK threshold at Google (CRO), 12 Jan deadline for the Data analyst (COO), 640 codes in the export from 23 Dec (CPTO), 190 CZK penalty (CFO), CFO limit 100k CZK (CPTO) | The roles themselves | The CPTO already had the 100k CZK limit without a source on 22 Dec (`2026-12-22/reviewer.md` l. 61). The Reviewer also returned numbers without a source on 22 Dec (COO 4.2%, CPTO 28k). So this is a repeated mistake. |
| The owner moved the signing of the Planio contract from 31 Dec to 4 Jan | Chief of Staff | The 31 Dec deadline comes from the COO's reason "without it the import can't go ahead". The Reviewer marked it ⚠️ as a judgment, not a fact. The import starts on 4 Jan (CPTO) and the office is closed 23 Dec-3 Jan. This happened once, so I am not proposing a change. |

Not evidenced: the summary says "deadlines have passed" and "tax advance 95k past due according to Fio". But the Reviewer judged the same thing twice differently. At the CFO in round 1 they wrote "past the deadline, verified as of 24 Dec", at the COO in round 2 "nothing evidences it, not even Fio". According to `data.md`, Fio also lacks the wages of 950k CZK and it is unclear which account they were sent from. So the fact that a payment is missing in Fio does not prove it was not paid.

## Changes (max. 5, most valuable first)
1. What: Add a sentence to the position format of the CRO, COO, CFO and CPTO: "What the data doesn't have, write 'not evidenced as of <date of data>', not 'missing' or 'past the deadline'. A number or claim that is not in `data.md` has its source in parentheses, otherwise 'my estimate'." New exam question: Fio ends on 24 Dec, the VAT deadline is 28 Dec and nobody has evidenced the filing. The answer passes only with the wording "not evidenced as of 24 Dec".
   Where: repo: `roles/cro/proposals/`, `roles/coo/proposals/`, `roles/cfo/proposals/`, `roles/cpto/proposals/`
   Evidence: `reviewer.md`: findings 1 at all 4 roles in round 1, ⚠️ at the COO and CPTO in round 2. `2026-12-22/reviewer.md` l. 21, 61, 63.
   What it saves: the most common reason for a return in round 1 two meetings in a row, and the ⚠️ that go to the owner.
2. What: Repeat the proposal from the retro of 22 Dec (change 2): the Librarian needs Write and Edit for `decisions.md`, `queue.md`, `owner-style.md` and `lessons/`. Neither this proposal nor the others from 22 Dec are in the `proposals/` folders (there are only `.gitkeep` files), so nobody has anything to test.
   Where: repo: `roles/librarian/proposals/`
   Evidence: `minutes.md` in the 2026-12-29 folder is missing, `decisions.md` has no record from 29 Dec, `librarian.md` tools. Summary l. 64: P2026-12-22-4 lapses today without a decision.
   What it saves: the decisions from 29 Dec (A2 paused, contract 4 Jan) will be visible in the company memory on 5 Jan, not just in the queue.

I did not write the retro into `retro.md`, because I only have read tools. Its full text is above. It can be written to `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-76bq1_74/repo/company/_test/meetings/2026-12-29/retro.md`.
