# How to find where a big decision cracks: assumptions and risks
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[15]
Context: The Devil's advocate gets a big decision from a small or mid-sized company (10-200 people) 1-3× a month: money over 50k CZK a month, a price or terms change, a new city, anything irreversible. It looks for what the plan rests on and where it cracks, not for a better plan. Premortem and groupthink in general are described in the shared chapter `cro/knowledge/conflicts-and-opinion-synthesis.md`, reversible and irreversible decisions and the Success target with Stop-loss in `cro/knowledge/owner-recommendations.md`, a blameless review after the deadline in `retro/knowledge/blameless-review.md`. Here is only what is extra for the Devil's advocate. Does not apply to ordinary reversible decisions, those do not go through the Devil's advocate.

## Rules and procedures
### Assumptions: pull out, rate, watch
- Unexpected disasters often originate in an assumption that leadership overlooked or forgot it was making [1]. The procedure has 5 steps: find the assumptions, pick the load-bearing and vulnerable ones, set the signals, actions to firm them up, safeguards in case one fails [1].
- A **load-bearing** assumption: if it fails, the plan must change substantially. A **vulnerable** one: it can fail during the period the plan covers. The dangerous ones are both [1] (definition based on the step names and the book description, full text not opened).
- Hidden assumptions are given away by the words "usually", "experience shows", "will have to" [12]. For each: how certain is it and what supports that, could it have held before but not now, under what circumstances does it not hold, what is the impact and what changes in the plan if it does not hold [12].
- Every assumption gets one of three labels [12]: **verified by data** (documented, not watched separately), **estimate** (there is support, but with a reservation, watch it) and **assumption without data** (re-check and adjust the plan). The Devil's advocate writes them in the owner's language exactly like this [product].
- Rating by **certainty × impact**: vulnerability = low certainty and high impact. Only assumptions with high impact and the label "estimate" or "without data" go into the position, at most 5 [product].
- Discovery-driven planning: many failures of new ventures could have been prevented or their cost limited by better planning and control [2]. In an uncertain venture the main cause of failure is the belief that the starting strategy is right [4]. The plan should be treated as wrong from the start and every important assumption written down [3].
- You count backwards: first the profit the venture must bring to be worth it, from it the needed revenue and the highest possible costs. That quickly shows an unrealistic goal [3].
- Assumptions are tested at predefined checkpoints (pilot, market test). If they hold, you continue; if not, the project is stopped or redirected. You invest little first and more only after verification [3][4]. The goal is as much useful knowledge as possible for as little money as possible [4].
### Premortem: what is extra for the Devil's advocate
- The study the premortem refers to did not find a strong effect of whether the event is in the future or the past. What worked strongly was **certainty of the outcome**: for an event taken as certain, the explanations were longer and more concrete (story-like) [5]. That is why the brief is "the decision failed, it is 30 Jun", not "what could go wrong" [5] [product].
- The figure "30% more reasons" does not appear in the abstract of study [5] and could not be verified; the Devil's advocate does not cite it.
- Procedure from the government handbook [12]: (1) the plan failed, (2) what exactly failure means, (3) 2-6 immediate causes, (4) for each a chain of causes backwards, (5) down to a point the decision maker controls, (6) repeat, (7) a measure for each root.
### Outside view versus inside view
- Decision makers treat the problem as unique and ignore the statistics of past cases. Overly optimistic estimates come from the inside view, which anchors on the plan and scenarios [6].
- Most big business initiatives, according to Lovallo and Kahneman, fail to meet expectations [7] (only the intro read, paywall).
- Reference class procedure: (1) find a class of similar past projects, broad enough yet comparable, (2) find the distribution of their outcomes, (3) place this project in it [8].
- Example from [8]: a team estimated completion at 18-30 months; similar teams ended up unfinished in **40%** of cases and the rest took 7-10 years. The team continued, ended after 8 years and the result was hardly used [8].
- Just a question about comparison with a group reduced students' overly high expectations by **20%** [8].
- Optimism markup for British transport construction: railways **+40%** to the budget at a willingness to bear a 50% risk of overrun, **+68%** at a 10% risk; roads +15% and +45% [8].
### Devil's advocate: when it helps and when it is theater
- In the lab, both the devil's advocate and dialectic (plan versus counterplan) led to better recommendations and assumptions than seeking consensus [9] (abstract incomplete) [10]. Groups with dialectic outperformed even their best member, groups with consensus did not [10].
- Played dissent is weaker than real dissent: an authentic minority was better than all three forms of devil's advocate. A played advocate more likely leads to defending the original opinion [11].
- The advocate should not be the author of the plan, should be unbiased, should not be aggressive, and the criticism should not target people. When its objections are taken only formally, the plan gains a false certainty that it was tested [12].
### Red teaming: rules
- Definition: independent use of structured and critical techniques so the decision maker decides in a more informed way [12]. Advantage: the team is not invested in the plan and does not care whether it succeeds [12].
- Risks: resistance from the plan's authors, misuse as an "execution" of the project, low credibility [12].
- The client sets the exact question and scope and must be ready to act on the conclusions [12]. Conclusions: fair, defensible, impersonal, constructive and honest, without dodging an unpleasant truth [12].
- The Devil's advocate does not write its own plan; its output is the risks, safeguards and an adjustment of the Success target and the Stop-loss [product].
### Agreement, chain, worse scenario
- **Unanimity is a warning signal.** When a common error is possible, further agreeing evidence does not raise certainty: with a failure rate of 1 in 10,000, certainty is highest at 5 agreeing witnesses and 10 identical ones give less than 3 [13]. The same for the board: roles drawing from one data package are one voice [13] [product].
- People rely on group agreement: in an experiment **75%** of people accepted the majority's obviously wrong answer at least once [12].
- **Dependency chain:** the plan succeeds only if all the steps happen. Even with a high probability of each, the whole is low and people overestimate it [14]. Four steps at 85% give **52%** [product].
- **Sensitivity:** by how many percent one input may change before the result drops to zero. The most sensitive input is the one that needs the smallest change [15]. One input changes at a time, so it does not show the links between them [15].
- **Worse scenario:** main inputs **30-50%** worse. The range matches the markups from the reference class [8], the specific band is our choice [product].

## How the Devil's advocate uses this
- Procedure: lists up to 10 assumptions of the decision, for each a certainty label and the impact in CZK, and puts at most 5 vulnerable ones into the position [1][12].
- For each it finds a reference class (past cities, past price increases in the company); when missing, it writes that as an assumption without data [8].
- Calculates sensitivity: "New city: revenue 600k CZK a month, contribution 18%, fixed costs 80k CZK. A revenue drop of **26%** is enough to reach zero, the worse scenario of -30% gives a loss of 4k CZK a month. The decision flips inside the worse scenario, revenue is a vulnerable assumption" [15] [product].
- Every risk concretely: what, the number, when it shows, the safeguard. Not "risk of low demand", but "under 25 jobs in 6 weeks does not cover fixed costs; safeguard: a lease for the space with 1 month's notice instead of 12" [1][3] [product].
- It ties the Stop-loss to the signal of the most vulnerable assumption and the deadline to the first checkpoint, not to the end of the year [1][3] [product].
- It never writes "no risk". When it finds nothing major, it writes what it checked and which assumption is the weakest [product].
- It does not reopen closed decisions without new data and does not evaluate the roles' work (Retro does that) [product].

## Common mistakes
- A list of 20 general risks without a number and a safeguard, instead of 3-5 vulnerable assumptions [1][12].
- Taking agreement of all roles as proof when they draw from the same data [13].
- Setting the premortem as "what could go wrong", not as a finished failure [5].
- Estimating only from inside the plan and not looking at how similar cases turned out [6][8].
- Playing the devil's advocate formally; the plan then looks tested even when it is not [11][12].
- Evaluating the plan's steps separately and missing that the whole is their product [14].
- Writing your own strategy instead of safeguards for the one being decided [12] [product].
- Criticizing the plan's authors, not its content [12].
- Citing "premortem improves the estimate by 30%" as a verified number [5].
- Showing only one worse scenario and not saying by how much an assumption may be wrong before the decision flips [15].

## Sources
[1] James A. Dewar, Assumption-Based Planning: A Tool for Reducing Avoidable Surprises, Cambridge University Press (RAND Studies in Policy Analysis), 2002, https://www.cambridge.org/core/books/assumptionbased-planning/CEB920081B04403472F14DD77E66E2C9 (book description and contents with the names of the 5 steps; the full text and the older RAND report MR-114 from 1993 could not be read), accessed 2026-12-17
[2] Rita Gunther McGrath, Ian C. MacMillan, Discovery-Driven Planning, Harvard Business Review, July-August 1995, https://hbr.org/1995/07/discovery-driven-planning (only the intro, paywall; procedure taken from [3] and [4]), accessed 2026-12-17
[3] Knowledge at Wharton, Discovery-driven Growth: The Only Plan Is to Learn as You Go (interview with I. MacMillan and R. G. McGrath about the 2009 book), 2009-04-29, https://knowledge.wharton.upenn.edu/?p=8203, accessed 2026-12-17
[4] R. G. McGrath, I. C. MacMillan et al., Putting Discovery-Driven Planning to Work (technical note KEL355), Kellogg School of Management, 2008, https://www.kellogg.northwestern.edu/academics-research/research/detail/2008/technical-note-putting-discovery-driven-planning-to-work (abstract), accessed 2026-12-17
[5] Deborah J. Mitchell, J. Edward Russo, Nancy Pennington, Back to the future: Temporal perspective in the explanation of events, Journal of Behavioral Decision Making 2(1), 25–38, 1989, https://doi.org/10.1002/bdm.3960020103 (abstract via OpenAlex), accessed 2026-12-17
[6] Daniel Kahneman, Dan Lovallo, Timid Choices and Bold Forecasts: A Cognitive Perspective on Risk Taking, Management Science 39(1), 17–31, 1993, https://doi.org/10.1287/mnsc.39.1.17 (abstract via OpenAlex), accessed 2026-12-17
[7] Dan Lovallo, Daniel Kahneman, Delusions of Success: How Optimism Undermines Executives' Decisions, Harvard Business Review, July 2003, https://hbr.org/2003/07/delusions-of-success-how-optimism-undermines-executives-decisions (only the intro, paywall; content on the reference class taken from the citation in [8]), accessed 2026-12-17
[8] Bent Flyvbjerg, From Nobel Prize to Project Management: Getting Risks Right, Project Management Journal 37(3), 5–15, 2006, https://arxiv.org/abs/1302.3642 (full text, pp. 6–12), accessed 2026-12-17
[9] David M. Schweiger, William R. Sandberg, James W. Ragan, Group Approaches for Improving Strategic Decision Making: A Comparative Analysis of Dialectical Inquiry, Devil's Advocacy, and Consensus, Academy of Management Journal 29(1), 51–71, 1986, https://doi.org/10.2307/255859 (abstract via OpenAlex only truncated; the conclusion of higher quality than with consensus confirmed in [10]), accessed 2026-12-17
[10] David M. Schweiger, William R. Sandberg, The utilization of individual capabilities in group approaches to strategic decision-making, Strategic Management Journal 10(1), 31–43, 1989, https://ideas.repec.org/a/bla/stratm/v10y1989i1p31-43.html (abstract), accessed 2026-12-17
[11] Charlan Jeanne Nemeth, Keith Brown, John Rogers, Devil's advocate versus authentic dissent: stimulating quantity and quality, European Journal of Social Psychology 31(6), 707–720, 2001, https://doi.org/10.1002/ejsp.58 (abstract via OpenAlex), accessed 2026-12-17
[12] UK Ministry of Defence (Development, Concepts and Doctrine Centre), Red Teaming Handbook, 3rd edition, 2021, https://www.gov.uk/government/publications/a-guide-to-red-teaming (full text PDF: para. 1.9–1.10, 3.7–3.8, 6.8–6.10, 7.1–7.13, 8.7–8.8, 11.2), accessed 2026-12-17
[13] Lachlan J. Gunn et al., Too good to be true: when overwhelming evidence fails to convince, Proceedings of the Royal Society A 472(2187), 2016, https://doi.org/10.1098/rspa.2015.0748 (full text via arXiv 1601.00900), accessed 2026-12-17
[14] Amos Tversky, Daniel Kahneman, Judgment under Uncertainty: Heuristics and Biases, Science 185(4157), 1124–1131, 1974, https://doi.org/10.1126/science.185.4157.1124 (full text, section on conjunctive and disjunctive events), accessed 2026-12-17
[15] Dominic Alfred, Challenges in advanced management accounting, section 4.4 Modelling sensitivity analysis, The Open University (OpenLearn), no date, https://www.open.edu/openlearn/money-business/challenges-advanced-management-accounting/content-section-4.4, accessed 2026-12-17
