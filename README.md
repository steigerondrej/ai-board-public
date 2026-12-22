# AI board

An AI leadership team for CEOs who don't want to build their own agents. A board (Chief of Staff, CRO, COO, CFO, CPTO) with specialists under each member who **provably know their field**, work with the company's own memory and data, and recommend. A human decides.

![Who talks to whom: the owner talks only to the Chief of Staff, who runs the board and the independent roles; board members bring in their specialists; everyone reads the company folder, the librarian writes to it](docs/img/map-en-agents.svg)

**What runs on its own**, without waiting for you:

![Background runs drawn as subway lines: morning coffee on weekdays at 6:00, the weekly board meeting, the learning loop on Mondays at 4:00, onboarding follow-up](docs/img/map-en-runs.svg)

## Why

Generic AI roles ("you are an experienced CMO") sound convincing, but you can't tell whether they are right. AI board is built on what is usually missing:

1. **Verified domain knowledge.** Every role has a playbook built from primary sources, with a verification date and an expiry.
2. **An entrance exam.** A role goes live only after it passes an exam graded by an independent evaluator. Every change triggers the exam again.
3. **Continuous learning.** Each role has a learning rhythm matched to how fast its field changes (paid ads and SEO weekly, tax and law quarterly and on every amendment), drawing on official sources, research (MIT and others) and open-source playbooks.
4. **Company memory and feedback.** Every major recommendation carries a success target and a stop-loss. Results are scored per role and lessons are written back.
5. **No yes-men.** Roles must push back on the owner with data. The owner has the final word.
6. **Proactive, never blocking.** Scheduled runs watch agreed metrics and run pre-approved actions. Nothing automatic ever waits for the owner: decisions go to a queue, and the Chief of Staff earns autonomy per decision type only after repeatedly agreeing with the owner.

## Take only what you need

You don't have to take the whole board. Start with one team, for example product only (CPTO and its specialists) with a minimal Chief of Staff who keeps the decision queue. Other teams can be added later the same way ([docs/onboarding.md](docs/onboarding.md)).

## Getting started

1. Clone this repo (`git clone https://github.com/steigerondrej/ai-board-public`) and open it in Claude Code (desktop app or terminal). A Claude subscription is enough.
2. Say hi. The board sees that no company is connected and offers to connect yours. The Guide reads whatever you have (a deck, a plan, notes, your second brain) and asks only about the gaps.
3. Connect data read-only: exports or the connectors you already use in Claude (database, ad accounts, CRM).
4. Let it run: a Morning coffee (`/morning-coffee`) every weekday and a board meeting (`/meeting`) every week, both as scheduled tasks. Without you it only takes actions you pre-approved, within limits; everything else waits in a queue. Details: [docs/without-owner.md](docs/without-owner.md).

Your company's memory (decisions, lessons, data) stays in a folder you choose, never in this repo.

If you already have your own notes or skills, the Guide goes through them with you during onboarding ([docs/second-brain.md](docs/second-brain.md)).

## How quality is kept

- **33 roles** (board of 5, 21 specialists, 7 independent roles), each with a playbook from verified sources.
- Each role passes its exam **3 times in a row** before it goes live, and again after every change (a shorter control exam after a small fix).
- Every meeting can be graded by an independent evaluator; the bar is **85 %**, and a made-up number or a decision taken for the owner fails it regardless of points.
- **Nothing** is written to the company's systems without the owner's explicit "yes".

Example of a real meeting output on a fictional company: [company/_test/meetings/2026-12-29/summary.md](company/_test/meetings/2026-12-29/summary.md). Start with [docs/principles.md](docs/principles.md), [docs/org-chart.md](docs/org-chart.md) and [docs/onboarding.md](docs/onboarding.md).

**Language:** everything in the repo is in English. The board talks to you in your own language. The handbooks cover running a business in the Czech Republic (Czech tax, labor and data protection law), so elsewhere the legal and tax chapters need local replacements. The exam results in the repo come from the original Czech version of the roles; the English version has not been re-examined yet.

Author: Ondřej Steiger.
