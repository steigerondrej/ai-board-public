# Reviews, NPS and surveys
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[12]
Context: A small cleaning company gets few responses and lots of loud reviews. Voice of the customer must be able to calculate NPS and its uncertainty, build a survey that does not distort, and separate a real trend in reviews from one angry story.

## Rules and procedures
### NPS: origin and calculation
- It was introduced by Fred Reichheld (Bain) in HBR in December 2003 in the article The One Number You Need to Grow [1][2]. The full text is behind a paywall, only the intro of the article was verified [1].
- The question: "How likely are you to recommend us to a friend or colleague?", scale 0-10 [3]. According to Bain, a high score is closely linked to repeat purchases and referrals, and the question works best in mature competitive industries [2].
- Promoters 9-10, passives 7-8, detractors 0-6. NPS = % promoters − % detractors; passives count in the total but not in the formula [3][4].
- Range −100 (all detractors) to +100 (all promoters) [4].

### NPS limits and uncertainty with a small sample
- Small samples (say 5 people) hardly give a valid NPS [4]. Grouping into three buckets throws away information: a move from twos to fives is a big improvement, but everyone is still a detractor [4].
- NPS measures perception, not what actually happened; price and brand also affect it. It can be "manufactured", e.g. by surveying only satisfied people [4]. Recommendation: calculate it the standard way, also report the mean with its error, track the trend over time and add other measures [4].
- Variance of NPS per respondent: σ² = p_pro + p_kri − (p_pro − p_kri)²; standard error SE = √(σ²/n); 95% interval (Wald) = NPS ± 1.96 × SE [5]. The source is a preprint (arXiv), not a peer-reviewed journal.
- Example: 12 responses = 6 promoters, 4 passives, 2 detractors. NPS = 50% − 17% = **+33**. σ² = 0.50 + 0.17 − 0.33² ≈ 0.56; SE = √(0.56/12) ≈ 0.215 (21.5 points); the 95% interval is ±1.96 × SE, so **±42 points**, roughly **−9 to +75** (calculation based on [5]).
- With small samples even that interval is too optimistic: the Wald interval covers less than the promised 95% and does not reach it even at n = 300; the adjusted Wald (Adjusted Wald) does better [5].
- For an estimate of ±10 points with a similar composition you need roughly **200 responses** (n = 1.96² × 0.56 / 0.1², calculation based on [5]).
- Difference between two periods: SE of the difference = √(SE₁² + SE₂²); two quarters of 12 responses each therefore have an SE of the difference of about 30 points (95% interval about ±60), so even a change of 40 points cannot be told apart from chance 🟡 from general knowledge (statistical rules for independent samples), unverified.

### CSAT and CES in brief
- CSAT: one question on overall satisfaction after a completed service, score = % of answers 4 or 5 on a 1-5 scale [6].
- CES: ease of a specific step (order, complaint), score = % of answers in the top 3 points of a 1-7 scale [6]. The origin of CES is given as the HBR article by Dixon, Freeman and Toman from 2010 [7] 🟡 content behind a paywall, unverified.

### Survey design
- The open and closed versions of the same question give different results: "the economy" was chosen by 58% from the list, but only 35% mentioned it on their own [8]. Build answer options from earlier open-ended answers [8].
- Question order changes answers by 8-15 points (e.g. 66% vs. 81% depending on the previous question) [8]. Put open-ended questions first, general before specific [8][9].
- One question = one thing; split double questions ("speed and quality of cleaning") [8][9].
- People tend to agree with agree/disagree statements; a choice between two statements is better [8]. Wording balanced, scales with the same number of points on both sides [9].
- Rotate unrelated options randomly (in a written survey the first option wins), keep ordered scales in order [8]. A closed list of around 4-5 options [8].
- Before launch, a pretest (cognitive interviews) with people similar to the target group [8][9]. If you want to measure change, do not change the question [9].
- A low response rate can leave out whole groups of customers and distort the result [9].

### Reviews are not representative
- Hu, Pavlou, Zhang (CACM 2009): ratings have a J shape because they are written mainly by people who bought the product (purchasing bias), and of those mainly the very satisfied or very dissatisfied (underreporting of the middle). A plain average therefore does not show quality; you also need to track the spread and both peaks [10] (abstract verified).
- Schoenmueller, Netzer, Stahl (JMR 2020): over **280M reviews from 25 platforms**, on most platforms most reviews are extreme; the main cause is that people with a strong opinion write reviews more often, and this lowers the informative value of reviews [11] (abstract verified).

### Review analysis
- Code the same way as interviews: a label on each piece of text, themes from the codes; a theme arises when a finding repeats across several people or sources [12].
- For each theme the number of mentions and the share of coded reviews, separately for Prague and Brno and for households and business clients [product].
- Separate frequency and severity: severity 1 = minor thing (a forgotten corner), 2 = reason for a complaint, 3 = damage, theft, safety or a customer leaving. One mention with severity 3 goes to be resolved right away, but does not count toward the trend [product].
- Signal vs. story: 1-2 mentions = a hypothesis to check in interviews; a signal only with at least 3 independent mentions in 3 months or 10% of coded reviews [product].

## How Voice of the customer uses this
- With every NPS it also writes n and the interval: "NPS +33 (n = 12, ±42 points)", not a bare number [5].
- Under 30 responses it does not compare NPS between months or cities, it reports only the raw counts of promoters and detractors and their comments [4][5]; the threshold of 30 [product].
- It drafts a short survey after cleaning: NPS, the open "What was the main reason for your rating?", CES for the order; it hands it to the team and does not send it itself [6][8].
- Before sending, it checks that the survey goes to all customers, not just satisfied ones [4][9].
- It codes Google and Firmy.cz reviews quarterly into a theme table (count, share, severity, sample quote) and comments on average stars only together with the distribution [10][11].
- Themes from reviews with the result "hypothesis" it hands to the next round of interviews (see chapter 01) [12].

## Common mistakes
- Celebrating a NPS move from +20 to +40 with 12 responses; it is within the error [5].
- Taking an average of 4.8 stars as "customers are satisfied"; reviews are written mainly by extremes [10][11].
- Turning one dramatic review into a trend, or the opposite, overlooking one serious damage because it is "just one" [product].
- A double or leading question in the survey ("How satisfied were you with the speed and thoroughness?") [8][9].
- Changing the wording of a question between waves and then comparing results [9].
- Surveying NPS only to loyal customers or after a successful job [4].

## Sources
[1] Frederick F. Reichheld, The One Number You Need to Grow, Harvard Business Review, 2003, https://hbr.org/2003/12/the-one-number-you-need-to-grow, accessed 2026-12-17 (behind a paywall, only the intro verified)
[2] Bain & Company, History of Net Promoter, Bain & Company, undated, https://nps.bain.com/about/history-of-net-promoter/, accessed 2026-12-17
[3] Bain & Company, Measuring Your Net Promoter Score, Net Promoter System (Bain & Company), undated, https://www.netpromotersystem.com/about/measuring-your-net-promoter-score/, accessed 2026-12-17
[4] Therese Fessenden, Net Promoter Score: What a Customer-Relations Metric Can Tell You About Your User Experience, Nielsen Norman Group, 2024, https://www.nngroup.com/articles/nps-ux/, accessed 2026-12-17
[5] Brendan Rocks, Interval Estimation for the 'Net Promoter Score', arXiv:1601.07235 (preprint, not peer-reviewed), 2016, https://arxiv.org/abs/1601.07235 (formulas from https://ar5iv.labs.arxiv.org/html/1601.07235), accessed 2026-12-17
[6] Maddie Brown, How to Run Surveys at Every Stage of the Design Cycle, Nielsen Norman Group, 2023, https://www.nngroup.com/articles/surveys-design-cycle/, accessed 2026-12-17
[7] Matthew Dixon, Karen Freeman, Nick Toman, Stop Trying to Delight Your Customers, Harvard Business Review, 2010, https://hbr.org/2010/07/stop-trying-to-delight-your-customers, accessed 2026-12-17 (behind a paywall, only authors and intro verified)
[8] Pew Research Center, Writing Survey Questions, Pew Research Center, undated, https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/, accessed 2026-12-17
[9] AAPOR, Best Practices for Survey Research, American Association for Public Opinion Research, undated, https://www.aapor.org/Standards-Ethics/Best-Practices/, accessed 2026-12-17
[10] Nan Hu, Paul A. Pavlou, Jie Zhang, Overcoming the J-shaped Distribution of Product Reviews, Communications of the ACM 52(10), 144–147, 2009, doi:10.1145/1562764.1562800, abstract via https://scholar.xjtu.edu.cn/en/publications/overcoming-the-j-shaped-distribution-of-product-reviews/, accessed 2026-12-17
[11] Verena Schoenmueller, Oded Netzer, Florian Stahl, The Polarity of Online Reviews: Prevalence, Drivers and Implications, Journal of Marketing Research 57(5), 853–877, 2020, doi:10.1177/0022243720941832, abstract via https://marketing.unibocconi.eu/publications/polarity-online-reviews-prevalence-drivers-and-implications and https://madoc.bib.uni-mannheim.de/57780/, accessed 2026-12-17
[12] Maria Rosala, Analyze Qualitative Data: Thematic Analysis, Nielsen Norman Group, 2022, https://www.nngroup.com/articles/thematic-analysis/, accessed 2026-12-17
