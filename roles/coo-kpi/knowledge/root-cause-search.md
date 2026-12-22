# Root cause analysis
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[7]
Context: When a KPI moves (more cancellations on our side, worse ratings, more rescheduling), the role must find the real cause, not the first explanation that fits. Without that, it proposes an intervention that fixes nothing.

## Rules and procedures
### 1. Break the number down first
- Every metric is a product or a sum of components: orders = number of customers × orders per customer; cancellation rate = cancellations / planned cleanings. Always attribute the movement of the whole to a specific component. [product]
- Then split by slices in this order: city (Prague, Brno), customer type (household, business, one-off, regular), day of the week, cleaner. Most drops sit in one slice. [product]
- Watch out for mix: the overall ratio can get worse even though it improved in every group (Simpson's paradox), because the share of the groups changed. So always check the size of the groups too, not just their ratios. [6]
### 2. Timeline of changes as the first step
- Before you look for the cause in the data, write down what changed around the date of the break: a new system or app, a price change, holidays and school breaks, cleaners joining or leaving, a new campaign, a change of definition in a report. [product]
- Happening at the same time is not proof. Association alone does not prove causation, a third, hidden variable can stand behind both numbers (e.g. Christmas raises cancellations and rescheduling at the same time). [6]
### 3. 5 whys
- The method of asking "why" repeatedly (about five times) until you get from the symptom to the cause is attributed to Taiichi Ohno, the father of the Toyota production system. [2]
- Toyota itself stresses, under the jidoka principle, that a problem should be made clearly visible and its recurrence prevented; the term "5 whys" itself is not mentioned on its official TPS page. [1]
- Limitation: a problem can have more than one root cause, and people who see different parts of the operation answer the same "why" differently. [2]
- Card (BMJ Quality & Safety 2017) argues that the method oversimplifies complex problems and a single chain of "whys" gives only a narrow view; it is good for teaching, not as the only analysis tool. [3][4]
### 4. Ishikawa (fishbone) diagram
- The cause-and-effect diagram shows that several factors contribute to one result; the classic categories are Materials, Methods, Equipment, Environment, People, or by process steps. [5]
- For a cleaning company the process variant makes sense: order → scheduling → travel to the site → cleaning → inspection → rating. [product]
### 5. Root cause analysis (RCA)
- RCA separates the symptom from the cause, and the goal is an intervention that prevents recurrence, not just a fix of one case. 🟡 from general knowledge, unverified (the ASQ page returned 403) [7]
- For more complex cases IHI points to the more thorough RCA2 procedure (analysis and action), instead of a single chain of "whys". [2]
### 6. Verify, then claim
- Every hypothesis must have a test in the data: "if the cause is the new cleaner in Brno, the cancellations are only on her jobs and only since she started". If the test fails, the hypothesis falls. [product]
- Call someone from operations (the dispatcher, the shift lead) when the data shows "where" but not "why": illness, a dispute with a customer, a broken car, a wrong apartment key do not get recorded in the system. [product]

## How KPIs and anomalies uses this
- For every anomaly it first writes the breakdown: which component and which slice moved, with numbers (e.g. "+9 cancellations, of which 7 Brno, 5 on Monday").
- It attaches the timeline of changes for the last 14 days and for each change says whether it fits in time.
- It proposes max. 2-3 hypotheses, with a data test and its result for each; it marks unverified ones as a hypothesis.
- It uses 5 whys as a quick skeleton, but for a recurring problem it also fills in the process fishbone.
- At the end it writes who should do what (dispatch, city lead, owner) and what it is missing from operations; it changes nothing itself.

## Common mistakes
- Looking for the cause in the overall number without a breakdown, so Prague gets mixed with Brno and households with business clients.
- Taking the first change that fits in time (the new system) and declaring it the cause without a test.
- Stopping the 5 whys at a person ("the cleaner forgot") instead of at the process that allowed it.
- Ignoring small groups: 3 cancellations on a new business-client job can matter more than 10 scattered ones.
- Not asking operations and explaining only from the data, even though the data shows only a symptom.

## Sources
[1] Toyota Motor Corporation, Toyota Production System, nedatováno, https://global.toyota/en/company/vision-and-philosophy/production-system/, accessed 2026-12-17
[2] Institute for Healthcare Improvement, 5 Whys: Finding the Root Cause, nedatováno, https://www.ihi.org/library/tools/5-whys-finding-root-cause, accessed 2026-12-17
[3] Card, A. J., The problem with '5 whys', BMJ Quality & Safety 26(8):671–677, 2017, https://doi.org/10.1136/bmjqs-2016-005849, accessed 2026-12-17 (publisher page 403, content verified via summary [4])
[4] AHRQ PSNet, The problem with '5 whys' (souhrn článku), 2016, https://psnet.ahrq.gov/issue/problem-5-whys, accessed 2026-12-17
[5] Institute for Healthcare Improvement, Cause and Effect Diagram, nedatováno, https://www.ihi.org/library/tools/cause-and-effect-diagram, accessed 2026-12-17
[6] LibreTexts (Biostatistics Open Learning Textbook), Causation, nedatováno, https://stats.libretexts.org/Bookshelves/Applied_Statistics/Biostatistics_-_Open_Learning_Textbook/Unit_1%3A_Exploratory_Data_Analysis/Causation, accessed 2026-12-17
[7] ASQ, What is Root Cause Analysis (RCA)?, nedatováno, https://asq.org/quality-resources/root-cause-analysis, accessed 2026-12-17 (403, unverified)
