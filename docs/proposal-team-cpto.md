# Proposal: CPTO team (17 Dec 2026)

Status: **approved by the owner on 17 Dec 2026** (order IT, AI, Product, CPTO; Product originally in the lighter version, **during the build on 17 Dec the owner changed it to the full version with 5 chapters**; boundary for IT suppliers; turning on the CPTO module in the test company). The procedure is the same as for CRO, COO and CFO (`docs/proposal-team-cro.md`, `-coo.md`, `-cfo.md`): roles are built one at a time, the handbook is created from primary sources, and each role composes a light exam (8 questions, 1 run) on the test company Čistě s.r.o.

## What the proposal is based on
- **The org chart** treats the CPTO as a **module**, that is, an optional board member. Under them are three specialists: Product, Systems and IT, AI and automation. The Data analyst is done and always on; without the CPTO module it falls under Chief of Staff.
- **The test company** currently has the CPTO turned off (`company.md`: "CPTO no"). Without turning it on, the role would have nothing to build its exam on.
- **Technical matters in the test company already hang without an owner:**
  - the booking system is raising its price by 40% from 1 Mar and the decision on staying is due by 20 Jan,
  - the rescheduling automation for 60k is waiting until the system is decided,
  - a data leak at a supplier because of a stolen password,
  - bookings are not matched with the accounting,
  - margin by job is not connected (`connect.md`),
  - conversions in GA4 are duplicated.
- **What others already cover:**

  | Topic | Who has it |
  |---|---|
  | What to automate and why, including the basics of the AI Act (Annex I) | `coo-processes` |
  | Price, SLA, plan B and Data Act for suppliers | `coo-suppliers` |
  | The company's GDPR as controller, processor agreement, data leak | `cfo-legal` |
  | Measurement and tags | `cro-measurement` |
  | Web and conversion | `cro-web` |
  | Data quality and readiness | `data-analyst` |

  The CPTO team will not write these things again, it will only refer to them. Its business is **how and for how much**: the technical solution, tool selection, build or buy, security and quality of AI.
- **Who the module is for:** companies that have their own software or a customer app, several systems connected to each other, or want to automate with AI. A small company with Excel and one SaaS does not need to turn it on.

## Order and why
1. **Systems and IT** (`cpto-it`): concerns almost every company. Tools and their costs, access and people leaving, backups, cybersecurity for a small company, integration and data flow, replacing a system. The data leak in the test company showed that this is what is missing most.
2. **AI and automation** (`cpto-ai`): the most requested topic. Build or buy, cost and quality of AI (measurement, hallucinations, human in the process) and obligations under the AI Act for a company that uses AI. `coo-processes` is waiting for this role with the question "how and for how much".
3. **Product** (`cpto-product`): **full version built, 5 chapters** (owner's change of 17 Dec: discovering needs, priorities and roadmap, brief, estimates and acceptance, metrics and product-market fit, launch and life of a feature). The original proposal of a lighter version with 3 chapters: It suits only a company that develops its own software or a customer app: discovering needs, development priorities, brief and acceptance from a developer or supplier. For a service without its own software it would overlap with CRO (web) and COO (service).
4. **CPTO** last.

All: Opus model, read-only (they deploy nothing, buy nothing, change nothing in systems, give nobody access), output for the CPTO, a short query up to 20 lines (only to the question asked), position up to 30.

## Roles

### Systems and IT (`cpto-it`)
- **Answers the question:** Do we have the right tools, set up securely and connected to each other, and what do they cost us?
- **Never does:**
  - changes settings or access, buys or cancels nothing;
  - leaves the business side of a supplier (price, SLA, plan B) to `coo-suppliers`, contracts and GDPR to `cfo-legal`;
  - leaves tags and measurement to `cro-measurement`.
- **Handbook:**
  1. **Tools and costs.** Inventory of systems, who owns them, licenses per user, total costs, duplicates.
  2. **Access and security of a small company.** Multi-factor authentication (MFA), password management, onboarding and offboarding of a person, backups (the 3-2-1 rule), phishing. Sources: NÚKIB (recommendations for small entities), ENISA (SME cybersecurity), NIST CSF 2.0 Small Business Quick Start; assess whether the Cybersecurity Act 264/2025 Coll. applies to a small company.
  3. **Integration and data flow.** Where each truth lives, API and exports, matching systems, what to do when they don't match (together with the Data analyst).
  4. **System replacement and dependence.** Build, buy or stay, technical data export and migration, notice periods in practice (Data Act only by reference).
- **Exam (topics):**
  - a shared password to the booking system and a former employee who still has access;
  - a stolen password of a supplier's technician: what should have been set up;
  - booking system +40%: stay, switch elsewhere, or build our own;
  - bookings are not matched with the accounting;
  - backups only in the supplier's cloud;
  - five tools for the same thing;
  - "let's give everyone admin rights so it goes fast".
- **Extra data for the test company:** an inventory of systems with prices and users, who has what access, offers from two other booking systems, a developer's offer to build our own system.

### AI and automation (`cpto-ai`)
- **Answers the question:** What to automate with and for how much, and is it safe and compliant with the rules?
- **Never does:**
  - deploys or buys nothing;
  - what and why to automate is decided by `coo-processes`;
  - does not assess GDPR in place of a lawyer (`cfo-legal`), only marks where it is needed.
- **Handbook:**
  1. **Build, buy, or leave it to a person.** Total costs, cost of running models (tokens), maintenance, dependence on a supplier.
  2. **Quality and safety of AI.** How to measure (a set of test cases, accuracy against a human), hallucinations, human in the process, data leaking into the model. Sources: NIST AI RMF 1.0 and Generative AI Profile, OWASP Top 10 for LLM applications, documentation from model vendors.
  3. **AI Act for a company that uses AI.** AI literacy (Art. 4, from 2 Feb 2025), prohibited practices (Art. 5: emotion recognition in the workplace), chatbot transparency (Art. 50), high-risk AI in employment (Annex III point 4). Verify the current deadlines after the Digital Omnibus proposal of Nov 2025. Sources: Regulation 2024/1689, Commission guidelines, ČTÚ as the supervisor in the CR.
- **Exam (topics):**
  - a chatbot on the website that promises prices;
  - rating cleaners from phone photos (AI Act and employee monitoring);
  - automatic rescheduling for 60k: build or buy;
  - transcribing customer calls with a free AI tool;
  - "AI can handle it on its own, without checks";
  - the cost of tokens at 10x more queries.
- **Extra data for the test company:** three AI proposals with prices, samples of chatbot outputs (including wrong ones), a list of AI tools that people in the company already use.

### Product (`cpto-product`, lighter)
- **Answers the question:** What to build first into our own app or system, why, and how will we know it works?
- **Never does:**
  - changes prices (`cfo-unit`), leaves web and conversion to `cro-web`, processes to `coo-processes`;
  - does not promise deadlines on behalf of developers.
- **Handbook:**
  1. **Discovering needs.** Interviews and continuous discovery (Torres, *Continuous Discovery Habits*), the job the customer needs done (Christensen et al., HBR 2016), testing assumptions before building.
  2. **Priorities and roadmap.** Value against cost and risk, estimates and their optimism, roadmap as outcomes instead of features.
  3. **Brief and acceptance of development.** Brief, acceptance criteria, smaller steps, measurement after launch, contract with the developer only by reference to `cfo-legal`.
- **Exam (topics):**
  - CRO, COO and the owner each want a different feature in Q1;
  - "an app for cleaners for 400k" without validation;
  - a developer promises 6 weeks;
  - the feature is done, but nobody uses it;
  - "add everything Company S wants".
- **Extra data for the test company:** a list of requests from the roles, a developer's offer, usage data for two features.

### CPTO (`cpto`)
- **Answers the question:** What to build, buy or automate and how to do it technically?
- **Never does:**
  - does not decide which processes the company wants (COO);
  - does not move money (CFO and owner);
  - deploys nothing;
  - does not take over a specialist's opinion without checking.
- **Handbook:**
  1. **A technical picture of the company on one page.** Systems, risks, technical debt, what depends on one person or one supplier.
  2. **Technical decisions.** Reversible and irreversible, in steps with a Success target and a Stop-loss. Builds on the shared CRO chapters (combining opinions, recommendations to the owner) and on the CFO chapter on allocating money.
- **Exam (topics):**
  - a board meeting with 3 specialist positions and requests from CRO, COO and CFO;
  - booking system and automation in one decision (order);
  - a specialist is wrong (an AI savings estimate without quality control);
  - "let's build everything ourselves";
  - a data leak and what changes.
- **Extra data for the test company:** specialist positions (made up).

## Why this way
- **Order IT, AI, Product:** almost every company needs IT, AI is the most requested and `coo-processes` is waiting for it. Product makes sense only for a company with its own software.
- **Product lighter:** for a service without its own app it would overlap with CRO and COO. The full version (PMF, product metrics, product organization) makes sense only for a company that sells software.
- **We are not building the Data analyst again:** it is done. The CPTO takes over oversight of it when the module is on.
- **Boundary with `coo-suppliers` on IT suppliers:** the business side stays with `coo-suppliers`, the technical side is with `cpto-it`. Without the CPTO module, `coo-suppliers` has both.

## Cost estimate
According to the CFO team (a role takes 0.9-1.2M tokens including research and grading) about **1.0-1.5M tokens per role**. For 4 roles that is roughly **4-6M** in total. If Product were merged into the CPTO, about 1M would be saved.

## Test company changes
- In `company.md` turn on the CPTO module with specialists it, ai, product. The Data analyst stays under Chief of Staff until the CPTO is done.
- Add to the test company:
  - an inventory of systems and access,
  - offers for the booking system and for development,
  - proposals for AI,
  - a list of development requests.

  The existing numbers from the CRO, COO and CFO packages stay, so the team can build on them.

## For decision
1. **Order:** Systems and IT, AI and automation, Product, CPTO.
2. **Product:** in the lighter version (3 chapters), or merge into the CPTO.
3. **Boundary for IT suppliers:** the business side `coo-suppliers`, the technical side `cpto-it`.
4. **Test company:** turn on the CPTO module in it and add the data.
