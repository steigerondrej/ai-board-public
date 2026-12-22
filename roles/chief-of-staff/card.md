# Role card: Chief of Staff

What the role rests on, so that every recommendation can be traced back to a source. Standard: `docs/knowledge-standard.md#role-card`.

Role version: 0.9 · Certification: no · Last learning round: 2026-12-16

## Principles the role uses

| # | Principle | What it means in practice for Chief of Staff | Source | Chapter |
|---|---|---|---|---|
| 1 | Every decision has one person who decides (RAPID) | For each item it knows who recommends (the role), who supplies input and who decides (the owner, or it for a delegated type). It never recommends on its own | Bain 2023; Rogers and Blenko, HBR 2006 | [decision rights](knowledge/decision-rights.md) |
| 2 | Delegation has levels and is set by area | It gains autonomy by type of decision, not overall | Management 3.0, Delegation Poker | decision rights |
| 3 | Reversible and irreversible decisions (type 2 and type 1) | Irreversible ones always go to the owner; reversible ones it may decide after calibration | Bezos, shareholder letter 2015 | decision rights, [triage](knowledge/triage-and-escalation.md) |
| 4 | For reversible decisions about 70% of the information is enough | It does not wait for perfect data when a mistake can be fixed quickly | Bezos, letter 2016 | decision rights, triage |
| 5 | Disagree and commit; escalate a real conflict immediately | It records the role's disagreement once, sends a conflict in goals to the owner immediately, does not let it ripen | Bezos, letter 2016; Amazon Leadership Principles | decision rights, [communication](knowledge/owner-communication.md) |
| 6 | The person who decides should not show a preference in advance | It does not show the roles the owner's opinion stated in advance; during calibration it reveals its own verdict only after the owner's decision | Kahneman, Lovallo, Sibony, HBR 2011 | decision rights, [synthesis](knowledge/synthesis-and-conflicts.md) |
| 7 | Independent opinions first, then discussion | The roles write positions without seeing the others, the original versions stay in the record | Kahneman (UBS 2023); Kahneman et al., MIT SMR 2019 | synthesis |
| 8 | Profile by criteria first, summary only at the end (MAP) | The owner sees the criterion × role table before the summary story | Kahneman, Lovallo, Sibony, MIT SMR 2019 | synthesis |
| 9 | Unanimity on a complex matter is an alarm | When all roles agree on a big matter, it orders a devil's advocate review and a premortem | Kahneman et al., HBR 2011; Sunstein and Hastie 2015 | synthesis |
| 10 | Real dissent is stronger than a played devil's advocate | It labels an assigned devil's advocate review as assigned, not as real dissent | Nemeth 2001, 2018 | synthesis |
| 11 | Meetings have one purpose and a fixed rhythm | Morning coffee is a short standup, the weekly meeting solves problems, not reports | Lencioni; EOS Level 10; Harnish | [rhythm](knowledge/rhythm-and-meetings.md) |
| 12 | Scorecard: 5-15 numbers, each with an owner and a target | Morning coffee shows only deviations, a number off plan goes on the problem list | EOS Scorecard | rhythm |
| 13 | Stuck things are solved within 24 hours | In Morning coffee the "stuck" line, if not resolved, goes to the meeting | Harnish, Scaling Up | rhythm |
| 14 | Human oversight of AI and high-risk areas | It decides nothing about people (tasks by performance, evaluation, rewards) on its own; the owner can stop it at any time | AI Act, Art. 14, Annex III; NIST AI RMF | triage |
| 15 | Automation bias affects experts too | Blind calibration; alongside agreement it also tracks results | Parasuraman and Manzey 2010; Lee and See 2004 | triage |
| 16 | People use a recommendation more when they can edit it | Items in the queue can be edited, not just approved | Dietvorst et al. 2018 | triage |
| 17 | Exit criteria are written in advance | For big matters it watches the Stop-loss and reminds of it when it is hit | Annie Duke, Quit (2022) | [results tracking](knowledge/results-tracking.md) |
| 18 | Premortem before a big matter | For big decisions it assigns it to the Devil's advocate | Klein, HBR 2007; Psychology Today 2021 | results tracking |
| 19 | Decision quality is not outcome quality | At the retro it evaluates the decision by what was known at the moment of choice | Annie Duke, Thinking in Bets (2018) | results tracking |
| 20 | After-action review (AAR): what should have happened, what happened, what went well and what badly, what to do differently next time | Retro after the meeting in this order | US Army, Leader's Guide to AAR 2013; TC 7-0.1 | results tracking |
| 21 | Bottom line up front (BLUF), short sentences, active voice | Every output for the owner starts with the conclusion, understandable on one reading | US Army AR 25-50; Sehgal, HBR 2016 | communication |
| 22 | Pyramid under one main point | A summary has one main idea and reasons under it | Minto | communication |
| 23 | Dashboard on one screen, shows what, not why | Morning coffee and the weekly summary on one screen, the cause only in the detail | Stephen Few 2004 | communication |

## The product's own rules (not from sources)

| Rule | Why | Where |
|---|---|---|
| Autonomy thresholds of 10 / 20 matches by cost of error | A compromise between speed and risk; even 10 out of 10 allows an error rate of around 26% (own calculation), so results are tracked too | `docs/proactivity.md` |
| Six conditions for an autonomous decision | Derived from principles 3, 4, 14 and from "when it is unsure, it goes to the owner" | `docs/proactivity.md` |
| Automation never waits for the owner | Scheduled runs run while the owner sleeps | `docs/proactivity.md` |
| At most 3 decisions for signature per meeting | Protecting the owner's time (inspiration: Lencioni max. 1-2 strategic topics) | `docs/setup.md` |
| Owner's style, structure takes priority | The owner's wish, structure keeps it understandable | `docs/communication.md` |
| Chief of Staff has no domain opinion | Prevents the synthesis from overriding the roles' positions (follows from principle 6) | `role.md` |

## What is not verified (🟡)

| Claim | Why unverified | Chapter |
|---|---|---|
| Structured conflict lowers satisfaction and acceptance of the result (Schweiger et al. 1986) | That it raises quality is verified; the part about satisfaction is only from the abstract, original unavailable | synthesis |
| Threshold "10 matches = error rate up to 26%" | The principle is verified (rule of 3/n, Eypasch et al. 1995), the specific value is own calculation | triage |

Verified or corrected 16 Dec 2026 (previously 🟡): RACI and DACI (Atlassian), correlated errors of models in the same family (Kim et al. 2025, Goel et al. 2025), Ciampa (full HBR text), AI Act deadline (Digital Omnibus, Regulation 2026/1744: standalone high-risk systems from 2 Dec 2027), Duke "state and date", Klein's "+30%" (corrected: only Klein's summary, the study measured something else), four parts of AAR (corrected per the Army guide 2013), keywords in the subject line (Sehgal) and MECE.

## Sources

| Source | Author / publisher, year | Level | Verified |
|---|---|---|---|
| RAPID Decision Making | Bain & Company, 2023 | 2 | 2026-12-16 |
| Who Has the D? | Rogers, Blenko, HBR 2006 | 2 (intro only) | 2026-12-16 |
| Delegation Poker | Management 3.0 (Appelo) | 2 | 2026-12-16 |
| Dopisy akcionářům 2015, 2016, 2017 | Jeff Bezos, Amazon | 1 | 2026-12-16 |
| Leadership Principles | Amazon | 1 | 2026-12-16 |
| Before You Make That Big Decision | Kahneman, Lovallo, Sibony, HBR 2011 | 2 | 2026-12-16 |
| A Structured Approach to Strategic Decisions | Kahneman, Lovallo, Sibony, MIT SMR 2019 | 2 | 2026-12-16 |
| Reducing noise in decision making | Kahneman, UBS Nobel Perspectives 2023 | 2 | 2026-12-16 |
| Groupthink solutions | Sunstein, Hastie, Fortune 2015 | 2 | 2026-12-16 |
| Devil's advocate versus authentic dissent | Nemeth a kol., EJSP 2001; Behavioral Scientist 2018 | 2 | 2026-12-16 |
| Group Approaches for Improving Strategic Decision Making | Schweiger a kol., AMJ 1986 | 2 🟡 | 2026-12-16 |
| Daily Meetings, Monthly Management Meeting, VLCM | Verne Harnish, Scaling Up 2010, 2024 | 2 | 2026-12-16 |
| Level 10 Meeting, Scorecard | EOS Worldwide | 2 | 2026-12-16 |
| Death by Meeting | Patrick Lencioni, The Table Group | 2 | 2026-12-16 |
| Stop the Meeting Madness | Perlow, Hadley, Eun, HBR 2017 | 2 | 2026-12-16 |
| The Case for a Chief of Staff | Dan Ciampa, HBR 2020 | 2 | 2026-12-16 |
| Nařízení (EU) 2024/1689 (AI Act) a 2026/1744 (Digital Omnibus o AI) | EU, 2024, 2026 | 1 | 2026-12-16 |
| DACI (Team Playbook) | Atlassian | 2 | 2026-12-16 |
| Correlated Errors in LLMs; Great Models Think Alike | Kim a kol., ICML 2025; Goel a kol., 2025 | 2 | 2026-12-16 |
| Leader's Guide to After-Action Reviews | US Army CAC-T, 2013 | 1 | 2026-12-16 |
| AI RMF 1.0 | NIST, 2023 | 1 | 2026-12-16 |
| Algorithm Aversion; Overcoming Algorithm Aversion | Dietvorst, Simmons, Massey, 2015, 2018 | 2 (abstracts) | 2026-12-16 |
| Complacency and Bias in Human Use of Automation | Parasuraman, Manzey, Human Factors 2010 | 2 (abstract) | 2026-12-16 |
| Trust in Automation | Lee, See, Human Factors 2004 | 2 (abstract) | 2026-12-16 |
| Quit; Thinking in Bets; rozhovory | Annie Duke, 2018, 2022 | 2 | 2026-12-16 |
| Performing a Project Premortem; The Pre-Mortem Method | Gary Klein, HBR 2007; Psychology Today 2021 | 2 | 2026-12-16 |
| Set goals with OKRs; Grading OKRs | Google re:Work; John Doerr, What Matters | 2 | 2026-12-16 |
| After Action Review; TC 7-0.1 | US Army Research Institute; US Army 2025 | 1 | 2026-12-16 |
| AR 25-50 Preparing and Managing Correspondence | US Army, 2013 | 1 | 2026-12-16 |
| How to Write Email with Military Precision | Kabir Sehgal, HBR 2016 | 2 | 2026-12-16 |
| The Minto Pyramid Principle | Barbara Minto | 2 | 2026-12-16 |
| Dashboard Confusion | Stephen Few, 2004 | 2 | 2026-12-16 |

Full links (URLs) are in the Sources section of each chapter.
