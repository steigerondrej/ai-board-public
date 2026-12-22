# Bottlenecks and Workflow
Verified: 2026-12-17 · Valid for: 24 months (until 2028-12-17) · Sources: [1]–[7]
Context: The role needs to find where work piles up and why it waits. It needs three tools for this: Little's Law (how much work is in progress and how long it waits), queueing theory (why a fully loaded person means long waits), and finding the bottleneck.

## Rules and procedures
### Little's Law
- L = λW: average number of items in the system = average arrival rate per unit of time × average time in the system; first proved by Little in 1961 (Operations Research 9(3)) [1].
- In operations management it is written as TH = WIP / CT (throughput = work in progress / cycle time) [1].
- It holds even with uneven arrivals (few in the morning, a peak at noon) and regardless of the order of service (first come first served, priorities) [1].
- Higher throughput can only be gained with more work in progress, or a shorter cycle time, if the process itself does not change [1].
- The law is for measuring from past data, not for prediction; for a forecast you need to collect data over more days [1].
- Example: the office has on average 30 open complaints and resolves 10 per day, so a complaint waits 3 days on average (W = L/λ) [1].
### Utilization and waiting (queueing theory)
- Average wait in the queue ≈ service time × ρ/(1 − ρ) × (C²(A) + C²(S))/2, where ρ is utilization and C² is the variability of arrivals and service (Allen-Cunneen approximation) [2].
- With typical variability (C² = 1), the wait is in multiples of the service time: at 50% utilization 1×, 80% 4×, 90% 10×, 95% 19× [2].
- The approximation is exact for M/G/1, otherwise an upper bound, and it gets more accurate as utilization approaches 100% [2].
- Kingman (1961): at high utilization the waiting time has an exponential distribution, meaning occasional extremely long waits [2].
- The same formula is commonly called the Kingman or VUT equation in operations management 🟡 from general knowledge, unverified.
- The second lever besides utilization is variability: uneven arrivals and work of different lengths extend waiting just as utilization does [2].
### Bottleneck (theory of constraints, Goldratt)
- Every system has at least one constraint that determines its output [4].
- Five steps: 1) identify the constraint, 2) exploit it fully, 3) subordinate everything else to it, 4) elevate it, 5) don't let inertia become the constraint, and go back to step 1 [3].
- After elevating, the constraint moves elsewhere; that is why it is a continuous cycle [3].
### Waste in Lean
- Muda is any activity that consumes resources and adds no value for the customer [6].
- Seven types (Ohno): overproduction, waiting, unnecessary transport, unnecessary processing, inventory, unnecessary motion, defects (inspection, rework, scrap) [5].
- Overproduction is the worst because it feeds the other six [5].
- Mura is unevenness (a schedule driven by the system, not by demand), muri is overburdening people beyond their capacity [6].
### Value stream mapping (briefly)
- A diagram of all steps of the flow of work and information from order to delivery; both the current and the target state are drawn [7].
### Rescheduling and last-minute changes
- Every change of date is a new item in the dispatch queue and increases variability, so it extends the waiting of everything else (derived from [2]) [product].
- A change less than 24 h in advance should have a fixed procedure: who accepts it, who confirms it to the cleaner, who to the client [product].
- The share of jobs changed less than 24 h in advance is worth tracking as a separate number [product].
### Measuring cycle time
- Measure from the moment the request arises to its closing, not just the time of the work itself; the difference is waiting [product].
- Three numbers a week are enough: number of open items (L), number of closed items (λ) and average time (W); they must add up via L = λW [1].

## How Processes and tasks uses this
- Once a week it calculates L, λ and W for the office for complaints, new jobs and hiring from ClickUp (time in statuses) and from the booking system.
- It looks for the bottleneck: where the most items are in the "waiting" status and who is loaded above 80%. Typically one dispatcher, through whom all rescheduling in Prague and Brno goes.
- At the bottleneck it first proposes steps 2 and 3 (protect the dispatcher's time, others send them complete materials), and only then hiring another person (step 4).
- It does not plan cleaners at 100%: a 10-20% capacity reserve for sick days and client changes [product].
- It tracks last-minute rescheduling as a separate number and proposes who should own it; it changes nothing in the booking system on its own.
- It draws a flow map for only one process at a time (e.g. from a client inquiry to the first cleaning).

## Common mistakes
- Evaluating people by utilization and pushing it toward 100%; waiting then grows in jumps [2].
- Speeding up a step that is not the bottleneck; the system does not get faster [3].
- Measuring only the time of the work itself and not the waiting between steps [1].
- Treating rescheduling as normal operation and not counting it [product].
- Starting more things at once "so that something is happening"; more work in progress at the same throughput means longer waiting [1].
- Drawing a big map of the whole company that ends up in a drawer [product].

## Sources
[1] Little J. D. C., Little's Law as Viewed on Its 50th Anniversary, Operations Research 59(3):536–549, 2011, https://doi.org/10.1287/opre.1110.0940 (plný text čten z kopie https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf), accessed 2026-12-17
[2] Technion, Service Engineering, Class 11: GI/GI/1, GI/GI/n, Exact & Approximate Analysis (přednáškové slajdy), nedatováno, https://serveng.technion.ac.il/files/Lectures/Lecture_GGQ's_FULL_Marked.pdf, accessed 2026-12-17
[3] TOC Institute, The Five Focusing Steps, 2021, https://www.tocinstitute.org/five-focusing-steps.html, accessed 2026-12-17
[4] TOC Institute, Theory of Constraints, 2021, https://www.tocinstitute.org/theory-of-constraints.html, accessed 2026-12-17
[5] Lean Enterprise Institute, Lexicon: Seven Wastes, nedatováno, https://www.lean.org/lexicon-terms/seven-wastes/, accessed 2026-12-17
[6] Lean Enterprise Institute, Lexicon: Muda, Mura, Muri, nedatováno, https://www.lean.org/lexicon-terms/muda/, accessed 2026-12-17
[7] Lean Enterprise Institute, Lexicon: Value-Stream Mapping, nedatováno, https://www.lean.org/lexicon-terms/value-stream-mapping/, accessed 2026-12-17
