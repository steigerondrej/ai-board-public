# Technical decisions: what to build, buy or automate, and in what order
Verified: 2026-12-17 · Valid for: 12 months (until 2027-12-17) · Sources: [1]-[15]
Context: The CPTO of a small or mid-sized company (10-200 people, often a service business, with no IT department, using SaaS tools and a freelance developer, the owner is not technical) gets the positions of `cpto-it`, `cpto-ai` and `cpto-product` and the requests of the CRO, COO and CFO, and builds one technical recommendation from them. Industry details are not here: TCO and migration are in `roles/cpto-it/knowledge/system-replacement.md`, AI cost in `roles/cpto-ai/knowledge/what-and-for-how-much.md`, the order of requests in `roles/cpto-product/knowledge/priorities-and-roadmap.md`. This chapter covers the whole: reversibility, what to build at all, dependencies and the order of decisions, the record, and checking the specialists. For a company that sells software, the part about the core works differently (see below).

## Rules and procedures
### Reversible and irreversible technical decisions
- Type 1 is an irreversible decision ("one-way door"), made slowly and with care; type 2 is reversible and should be made fast, even by one person [1]. The general rule and 70% of the information [2] are in the shared chapter `roles/cro/knowledge/owner-recommendations.md`.
- Large organizations err by using a heavy process even for reversible things [1]. A small company without IT tends to err the opposite way: it does the irreversible thing fast, because it looks like "just a tool" [product].
- Technically irreversible or expensive to undo [product]:
  - **data migration with shutting down the old system**: settings, templates and links often cannot be exported (detail in `system-replacement.md`);
  - **terminating a system or a missed deadline**: after it, you cannot go back to the old price and terms;
  - **custom development with one developer**: code that one person understands is a commitment for years, maintenance makes up most of the costs over its lifetime;
  - **dependency**: customizing a finished product blocks updates and leaving [7]; integrations that other processes rely on.
- Usually reversible: a trial license, a pilot on one team or branch, automation with the manual procedure kept, a feature behind a switch [product].
- Something irreversible can often be made reversible: a contract with termination at 2 years at the latest [7], code and access on company accounts, the old system kept read-only until the end of the return deadline [product].
### Build only what sets the company apart
- Core is the processes, projects and functions that strengthen what makes the company different; everything else is context [3]. Year after year, people and money should be taken from context and shifted to partners, software or customers [3].
- Context is often also mission critical: it cannot be brushed off, and so it crowds out the core [3]. Invoicing, wages and attendance are critical but do not differentiate: buy and run reliably, do not develop [3] [product].
- Every component evolves from genesis through custom-built and product to commodity; on the left are advantage and uncertainty, on the right the "cost of running the business" [6]. Methods depend on context, there is no universal one; the industrialized part on the right should be outsourced, and new things should be experimented with [4].
- Wardley's rule in Kaiser's summary: build genesis and custom-built in-house, buy products or take open source, consume commodity as a service [5]. Note: the stages describe market maturity, not internal decisions; a commodity component that is the core may make sense to build, and the answer is often "build and buy" [5].
- Buy when a finished product covers most needs without big changes; even small customizations of finished software wipe out most of its advantages [7].
- A service company: almost everything is a product or commodity for it, what sets it apart is the service, not software. Custom development only as a thin layer that no product has and that directly carries the differentiation (connecting finished systems, not replacing them) [product].
- A company that sells software: its product is the core and gets built; accounting, CRM or hosting remain context and get bought [3] [product]. Numbers and 3-year TCO are in `system-replacement.md`, the AI ranking in `what-and-for-how-much.md`.
### Dependencies and the order of decisions
- First write down which decisions change others. Do not buy an add-on, build an integration or commission development on top of a system we may leave; these requests wait for the system decision (the same rule for the roadmap is in `priorities-and-roadmap.md`) [product].
- The critical path is a series of dependent steps that sets the shortest possible time for the whole; steps on it have no slack and a delay in any of them moves the end [12]. For a system replacement typically: export test, selection, contract, migration, parallel run, shutdown [product].
- **The contract deadline is the real decision deadline.** Count back from the end of the notice period, not from the end of the contract. Do not schedule the switch right at the end of a contract or license, since a delay would force an extension; leave a buffer of a month or two [8].
- Example [product]: the contract ends 31 Dec, notice is 3 months, so give notice by 30 Sep. For the notice not to be a leap in the dark, the export test, selection and a trial import of a sample must be done by then; with a 1-month buffer, decide by 31 Aug. Deciding in November is no longer a decision, just an extension.
- The value of waiting: classic DCF assumes a fixed plan regardless of how things develop [11]. In Kulatilaka's example the project had an NPV of −230k USD, with the option to delay launch it turned positive, and with the option to stop after stages even higher [9]. Design the option so that an unused one costs little, and compare the cost of creating it, not of exercising it [10]. The financial side is in `roles/cfo/knowledge/money-allocation.md`.
- Waiting pays off when new information arrives (AI prices fall fast, from 12 Jan 2027 cloud providers may not charge fees for switching provider, see `system-replacement.md`) and waiting costs nothing; it does not pay off when the contract deadline passes in the meantime [product].
- In steps: pilot, then rollout, each step with a **Success target** and a **Stop-loss**; the next step only after the Success target is met (the rule is in `money-allocation.md`) [product].
### Record of a technical decision (ADR)
- A short record of 1-2 pages: title, context (the forces at play, including those in tension), decision ("We will..."), status (proposed, accepted, superseded with a link), consequences positive, negative and neutral; records are numbered and numbers are not reused [13].
- A cancelled decision is not deleted, only marked as superseded; the point is that a successor neither accepts it blindly nor cancels it blindly [13]. An accepted record is no longer changed, it is replaced by a new one [14]. The record should also include the alternatives considered, the level of confidence and what should lead to a review [14]. Our addition: reversibility, who decided, Success target, Stop-loss and review date [product].
- Template [product]:
  ```
  ADR 7: Bookings move to another SaaS · Status: accepted 2026-08-28 (owner)
  Context: the current system gets 40% more expensive from 1 Jan; notice by 30 Sep; export of customers and future bookings verified, rating history cannot be exported.
  Decision: we move to system B; we do not do the invoicing integration or new booking features until the end of the parallel run.
  Alternatives: stay with a negotiated price (the supplier refused a discount); custom development (TCO 2.8× more expensive).
  Consequences: savings of about 29k CZK over 3 years; loss of rating history; 2 weeks of training in October. Irreversible after 31 Dec.
  Success target: by 30 Nov 0 lost bookings and staff switched over. Stop-loss: more than 3 missing bookings per week, then back to the old system by 15 Dec.
  Review: 2027-06-30, or if B raises prices or cancels export.
  ```
### Checking the specialists
- Combining opinions and conflicts is handled by the shared chapter `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`; for technical positions the CPTO also looks for these mistakes [product]:
  - **savings without quality measurement**: "AI will save 20 hours" without an error rate on our own samples (`what-and-for-how-much.md`, `ai-quality-and-safety.md`);
  - **"saved" time that is not freed up**: count only fewer paid hours or a person not hired (`what-and-for-how-much.md`);
  - **optimistic estimate**: average IT project overrun 27%, one in six at an average of 200% of budget [15]; return an estimate without a range (`briefs-estimates-and-acceptance.md`);
  - **a conclusion from one comparison**: one offer, one demo, one study from a large company; ask for at least three options including "stay" (`system-replacement.md`).
- Check the numbers (users, licenses, volume, prices) against the systems inventory and the data package, not against the supplier's words. Look for what is missing: who runs it when the developer leaves; what happens to the data on exit; which other decision this blocks [product].
### Migration and transition from the management view
- The procedure (export, checksums, dark launch) is in `system-replacement.md`. Management watches four things:
  - **parallel run**: a gradual transition allows controlling the pace [8], the old system runs until the new one proves results;
  - **shutdown day** agreed in advance, otherwise people postpone the transition or extend the old contract [8];
  - **return plan** in advance: by when, who decides and by which number (Stop-loss) [product];
  - **season**: do not launch at peak or at closing, when people to train are missing and a mistake costs the most [product].

## How the CPTO uses this
- For every proposal it writes whether it is reversible; an irreversible one goes to the owner with an ADR, a premortem and a deadline, a reversible one is decided with the specialist and recorded in one line [1] [product].
- For every "we'll build it" it asks whether this sets the company apart; if not, it wants a finished product or service [3][4][7].
- Before letting a request through, it checks which open decision it depends on, and orders the decisions by critical path and contract deadlines [8][12].
- It deploys, buys and terminates nothing; the CFO and the owner approve money.

## Common mistakes
- Treating termination, migration or custom development as a reversible step because "it's just a tool" [1] [product].
- Building your own invoicing or attendance because they are critical; critical does not mean differentiating [3].
- Customizing a finished product instead of configuring it, and so closing off updates and leaving [7].
- Buying an add-on or building an integration for a system whose replacement is being decided right now [product].
- Deciding on a system only after the notice period ends, switching right before the end of the contract or in season without a return plan [8] [product].
- Postponing without a reason: waiting has value only when it brings information and the deadline does not pass [9][10] [product].
- Recording only the decision without context, alternatives and a review date; a year later someone cancels it blindly [13][14].
- Accepting a specialist's savings or estimate without quality, a range and a comparison with the "stay" option [15] [product].

## Sources
[1] Jeffrey P. Bezos, 2015 Letter to Shareholders (Exhibit 99.1), Amazon.com, Inc., U.S. Securities and Exchange Commission, 2016, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm, rozhodnutí typu 1 a 2 a chyba velkých organizací, accessed 2026-12-17
[2] Jeffrey P. Bezos, 2016 Letter to Shareholders, Amazon (aboutamazon.com), 2017, https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders, 70 % informací a rychlá oprava, accessed 2026-12-17
[3] Geoffrey Moore, When in doubt, look different (přednáška a přepis, Business of Software 2009), Business of Software, https://businessofsoftware.org/2011/09/when-in-doubt-look-different-geoffrey-moore-at-business-of-software-video-transcript/, definice core a context, mission critical, brát zdroje z kontextu (kniha Dealing with Darwin, 2005, neotevřena), accessed 2026-12-17
[4] Simon Wardley, vlákno o metodách a outsourcingu podle mapy, 2018-07-17, https://threadreaderapp.com/thread/1019264174332043266.html, metody závisí na kontextu, outsourcovat průmyslovou část, accessed 2026-12-17
[5] Susanne Kaiser, Architecture for Flow, kapitola Build-or-Buy Decisions with Subdomain Types and Evolution Stages, InformIT (Pearson), 2026-02-25, https://www.informit.com/articles/article.aspx?p=3222355&seqNum=4, Wardleyho pravidlo stavět, koupit, odebírat a jeho meze, accessed 2026-12-17
[6] Ben Mosior, Learn Wardley Mapping: Landscape (tabulka stádií vývoje podle knihy S. Wardleyho Wardley Maps, CC BY-SA 4.0), no date, https://learnwardleymapping.com/landscape/, čtyři stádia a jejich vlastnosti (kapitoly knihy na Medium nešly stáhnout), accessed 2026-12-17
[7] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Define your purchasing strategy, aktualizováno 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy, kdy koupit, nastavovat místo upravovat, výpověď do 2 let, accessed 2026-12-17
[8] GOV.UK Service Manual (Government Digital Service), Moving away from legacy systems, 2016-08-04, https://www.gov.uk/service-manual/technology/moving-away-from-legacy-systems, postupný přechod, den vypnutí, nepřepínat u konce smlouvy, rezerva, accessed 2026-12-17
[9] Nalin Kulatilaka, Valuing a New Venture with Real Options Analysis, CFO Magazine, listopad 1999 (na webu autora, Boston University; podle kap. 10 knihy M. Amram, N. Kulatilaka, Real Options, HBS Press 1999), https://people.bu.edu/nalink/papers/CFO_nalin.htm, hodnota odložení a etap, accessed 2026-12-17
[10] Peter J. Williamson, Strategy as Options on the Future, MIT Sloan Management Review, jaro 1999, https://sloanreview.mit.edu/?p=3143, levné opce, cena vytvoření proti uplatnění, accessed 2026-12-17
[11] Timothy A. Luehrman, Strategy as a Portfolio of Real Options, Harvard Business Review, září–říjen 1998, https://hbr.org/1998/09/strategy-as-a-portfolio-of-real-options, DCF předpokládá pevný plán (jen úvod, paywall), accessed 2026-12-17
[12] Pete Croswell, GEOG 871 Geospatial Technology Project Management, Lesson 5: Task Sequencing and Network Diagrams, Penn State College of Earth and Mineral Sciences, no date, https://courses.ems.psu.edu/geog871/node/1745, definice kritické cesty a rezervy, accessed 2026-12-17
[13] Michael Nygard, Documenting Architecture Decisions, Cognitect blog, 2011-11-15, https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions, formát ADR, stav, nahrazení, accessed 2026-12-17
[14] Martin Fowler, Architecture Decision Record, martinfowler.com, 2026-03-24, https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html, alternativy, míra jistoty, kdy přezkoumat, neměnnost, accessed 2026-12-17
[15] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (otevřená verze arXiv:1304.0265), https://arxiv.org/abs/1304.0265, přeběh 27 % a 1 ze 6 projektů 200 %, accessed 2026-12-17
