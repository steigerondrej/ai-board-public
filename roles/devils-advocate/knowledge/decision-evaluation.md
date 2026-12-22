# Reviewing a big decision after the deadline: judge against criteria set in advance
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[12]
Context: At the review deadline, the Devil's advocate compares a big decision (over 50k CZK per month, a change of prices or terms, a new city, anything irreversible) with the Success target and the Stop-loss that the owner approved in advance. It applies to a small or medium company (10–200 people), where the decision record is a line in the log plus a supporting document. How the Success target and the Stop-loss are set is in `roles/cro/knowledge/owner-recommendations.md`, the premortem in `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`, the review of the roles' work in `roles/retro/knowledge/blameless-review.md`. Here is only what is extra for reviewing decisions. It does not apply to ongoing weekly management or to evaluating people.

## Rules and procedures
### Decision quality is not outcome quality
- In 5 studies, people rated the same decision as better thought out, and the decision maker as more capable, when it turned out well, even when they had all the same information as the decision maker. They did so even when they themselves said the outcome should not be taken into account (outcome bias) [1].
- Merely knowing that the outcome distorts the evaluation is not enough. It helps to go through the decision again from the point of view of the decision maker at the time of deciding [1].
- The outcome is legitimate information only where it hints at what the decision maker knew and the evaluator did not [1]. When the log says what was known, this exception almost disappears [product].
- Annie Duke calls this "resulting": too tight a link between the quality of the outcome and the quality of the decision. An outcome is a mix of skill and luck, and nobody can say how much of each [2].
- Decision quality can be judged already at the time of the decision by six requirements: an appropriate frame, creative alternatives, relevant and reliable information, clear values and trade-offs, sound reasoning, commitment to follow through. A decision is only as good as its weakest link [3].
- A good decision can be spoiled by poor execution or an unpredictable event, and a bad one can be saved by luck [3].
- That is why the review gives two separate grades: **outcome** (worked / partly / did not work) and **decision quality** (which of the six links was weak, based on what was known then) [3] [product].
### Hindsight and why a record is needed
- Those who know the outcome consider it more probable than they would have estimated in advance, and they mostly are not aware of this influence. They overestimate what they would have known without knowing the outcome (hindsight bias) [4].
- It has three levels: distorted memory (what I thought back then), inevitability (it had to turn out this way) and foreseeability (I knew it). It prevents learning and increases overconfidence [5].
- It helps to think through the opposite: how what did not happen could have happened [5].
- Write down individual people's expectations and assumptions before the decision, and then compare them with reality. It shows repeated mistakes and blind spots of the team and of the manager [6].
- That is why the review rests only on the record from the time of the decision: Success target, Stop-loss, deadline, assumptions, risks, who disagreed and why. What is missing from the record is not filled in from memory; write "not recorded" [product].
### Review procedure
1. **Criteria:** a table Success target and Stop-loss | threshold | actual | met. The threshold word for word from the log, the number measured with the same definition as at the time of the decision; if the definition changed, say so [product].
2. **Assumptions:** mark each one from the supporting document as held / did not hold / unverified, with a number [product].
3. **Risks and disagreement from the time of the decision:** did they materialize? No grading of who "was right" [product].
4. **Signals outside the criteria:** what happened that the criterion did not capture. It is recorded as a **new criterion with a date** for the next review; the old criterion and threshold are not rewritten [product]. A criterion built from data we already know is a hypothesis, not a test; change confidence only based on data it was not built from [12].
5. **Verdict:** worked / partly / did not work, decision quality, what next (continue, adjust, return it). It is added to the same log line as "· **Result d. m.:** …" [product].

Template: new city Brno from 1 Sep, budget 80k CZK per month, review on 1 Dec [product]

| Criterion (log 2 Sep) | Threshold | Actual as of 1 Dec | Met |
|---|---|---|---|
| Success target: new regular customers in Brno | 25 by 30 Nov | 19 | no |
| Success target: branch contribution after direct costs | positive from November | +14k CZK in November | yes |
| Stop-loss: cost per inquiry | over 900 CZK 4 weeks in a row | at most 780 CZK | not triggered |
| Assumption: 2 cleaning teams by 30 Sep | 2 teams | 1 team, the second from 3 Nov | did not hold |
| Risk (CFO's disagreement): Prague customers leaving | more than 5 of 140 | 2 of 140 | did not materialize |
| New signal, was not a criterion: cancellations within 30 days | nothing | 18% (Prague 6%) | new criterion from 1 Dec |

Verdict: **partly**. The Success target in customers was not met mainly because of the hiring assumption (weak link: information), the Stop-loss was not triggered, the new cancellations criterion will be checked on 1 Mar [product].
### After action review and decision journal
- An after action review (AAR) according to TC 25-20 is a professional discussion of an event focused on performance standards, where the participants themselves find out what happened, why, and how to sustain the strengths and improve the weaknesses [7]. It should take place in a no-blame atmosphere [7].
- Four questions from the army handbook: what did we want to do, what actually happened, what was right or wrong and why, what will we do differently next time [8].
- Principles from practice: hold it soon, but not immediately; it is not led by the leader of the action but by someone with distance; it is a learning tool, not a way to assign responsibility; write the conclusions down quickly and pass them on [8].
- A post-mortem dissects the past for a report. An after action review is planned in advance, looks forward and ends with a plan for the next similar action [9]. Darling, Parry and Moore brought it into companies [10].
- The decision journal for us is a line in the log plus the supporting document. The review only adds to it, never rewrites the original text [6] [product].
### No blame: the boundary with Retro
- The Devil's advocate evaluates the decision against its criteria, not the work of the roles or the owner. The no-blame procedure is in the Retro chapter and is not repeated here [product].
- When a weak link lies in the supporting document (an alternative was missing, an unverified assumption), the Devil's advocate hands it to Retro in one sentence and does not analyze it further [product].
- The evaluator should be someone who is not responsible for the original decision: whoever decided tends to defend past steps [11]. That is why the Devil's advocate runs outside the board [product].
### When a review means a new decision
- **A triggered Stop-loss** always opens a new decision for the owner (continue, adjust, return it), not "we'll wait another month" [product].
- After a failure, people tend to add money to make up for the loss (escalation of commitment), especially when they must defend their earlier decision [11]. Advice from someone not responsible for the earlier losses helps, as does an evaluation aimed forward instead of defending the past [11].
- **New data** that refutes an assumption (input price, law, platform, competitor) opens the decision even without a triggered Stop-loss [product].
- **It is not opened** when the Stop-loss was not triggered and no new data came, and the result is just disappointing or someone has a different opinion. That is outcome bias [1][2] [product].

## How the Devil's advocate uses this
- Before the review, it pulls only the record from the time of the decision and the new numbers. It reads the outcome only after reading the assumptions and risks [1][4] [product].
- It fills in the table of criteria, assumptions and risks, and computes nothing in it from memory [6] [product].
- It gives two grades: outcome and decision quality by the six links. "It did not work, but the decision was good" is a valid verdict [3].
- For every "did not work" it writes at least one explanation unrelated to decision quality (chance, execution, an outside event) and weighs it [5].
- It adds a signal outside the criteria as a new criterion with a date, and never changes the old threshold [12] [product].
- With a triggered Stop-loss, it presents the owner with a new decision with three options and points out the risk of escalation [11]. It does not decide itself.

## Common mistakes
- Judging the decision by the outcome: "it didn't work, so it was a mistake" [1][2].
- The opposite: taking a good outcome as proof of a good decision, even when luck saved it [3].
- Reconstructing assumptions from memory after the outcome; "but we expected it" [4][5].
- Moving the threshold or rewriting the criterion so the verdict works out [12] [product].
- Measuring the actual with a different definition of the number than at the time of the decision and not saying so [product].
- With a triggered Stop-loss, "giving it more time" and adding budget without a new decision from the owner [11].
- Reopening a closed decision just because it disappointed, without new data [1] [product].
- Turning the review into a hunt for someone to blame or a review of the roles' work (that is Retro) [8] [product].
- Writing a long report about the past without a step forward [9].

## Sources
[1] Jonathan Baron, John C. Hershey, Outcome Bias in Decision Evaluation, Journal of Personality and Social Psychology 54(4), 569–579, 1988, https://bear.warrington.ufl.edu/brenner/mar7588/Papers/baron-hershey-jpsp1988.pdf (abstrakt, úvod a závěr o praktických důsledcích), accessed 2026-12-17
[2] Stuart Firestein, rozhovor s Annie Duke „The Resulting Fallacy Is Ruining Your Decisions“, Nautilus, 2017-11-30, https://nautil.us/the-resulting-fallacy-is-ruining-your-decisions-236901 (definice „resulting“, dovednost a štěstí; kniha Thinking in Bets, Portfolio 2018, otevřena nebyla), accessed 2026-12-17
[3] Carl Spetzler, Hannah Winter, Jennifer Meyer, Closing the Decision Quality Gap (shrnutí knihy Decision Quality, Wiley 2016), ChangeThis 139.04, 2016-03-16, https://sdg.com/wp-content/uploads/2024/03/Closing-the-Decision-Quality-Gap_gn3.pdf (dobré rozhodnutí proti dobrému výsledku, šest požadavků, nejslabší článek), accessed 2026-12-17
[4] Baruch Fischhoff, Hindsight ≠ foresight: the effect of outcome knowledge on judgment under uncertainty, Journal of Experimental Psychology: Human Perception and Performance 1(3), 288–299, 1975; přetisk Quality & Safety in Health Care 2003, https://pmc.ncbi.nlm.nih.gov/articles/PMC1743746 (abstrakt), accessed 2026-12-17
[5] Neal J. Roese, Kathleen D. Vohs, Hindsight Bias, Perspectives on Psychological Science 7(5), 411–426, 2012; tisková zpráva Association for Psychological Science 2012-09-06, https://www.psychologicalscience.org/news/releases/i-knew-it-all-along-didnt-i-understanding-hindsight-bias.html (tři úrovně, důsledky, promyslet opak; plný text nedostupný, 403), accessed 2026-12-17
[6] Ken Favaro, Manish Jhunjhunwala, Why Teams Should Record Individual Expectations, MIT Sloan Management Review, 2018-11-30, https://sloanreview.mit.edu/article/why-teams-should-record-individual-expectations (zápis očekávání a předpokladů předem, srovnání se skutečností), accessed 2026-12-17
[7] U.S. Army Research Institute for the Behavioral and Social Sciences, After Action Review: Methods and Tools, kolem 2000–2003, https://webharvest.gov/peth04/20041018161417/http://www.hqda.army.mil/ari/pdf/aa_review.pdf (citace definice z TC 25-20, nepostihová atmosféra), accessed 2026-12-17
[8] Gregory Sims, Learning in the Mud: The Case for After Action Reviews in Intelligence, Studies in Intelligence 65(1), CIA, 2021, https://cia.gov/resources/csi/static/Article_TheCaseForAfterActionReports.pdf (čtyři otázky podle A Leader's Guide to After Action Reviews, HQDA 2013; zásady), accessed 2026-12-17
[9] Charles S. Parry, Marilyn J. Darling, Emergent Learning in Action: The After Action Review, The Systems Thinker 12(8), Pegasus Communications, 2001, https://thesystemsthinker.com/wp-content/uploads/pdfs/120801pk.pdf (otázky, rozdíl post-mortem a AAR), accessed 2026-12-17
[10] Marilyn Darling, Charles Parry, Joseph Moore, Learning in the Thick of It, Harvard Business Review, 2005 (červenec–srpen), https://hbr.org/2005/07/learning-in-the-thick-of-it (jen anotace a autoři, paywall), accessed 2026-12-17
[11] Barry M. Staw, The Escalation of Commitment to a Course of Action, Academy of Management Review 6(4), 577–587, 1981, https://www.gwern.net/doc/psychology/cognitive-bias/sunk-cost/1981-staw.pdf (úvod a závěr: rada nezávislých, hodnocení dopředu), accessed 2026-12-17
[12] Alison Ledgerwood, The preregistration revolution needs to distinguish between predictions and analyses, PNAS 115(45), 2018, https://escholarship.org/uc/item/6m94342k (data použitá k sestavení předpovědi ji nemohou testovat; reakce na Nosek a kol., PNAS 2018, ten text otevřen nebyl), accessed 2026-12-17
