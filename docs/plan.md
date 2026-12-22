# Plan and status of roles

## Phases

| # | Phase | Output | Status |
|---|---|---|---|
| 1 | **Project foundation** without the context of any company: principles, architecture, org chart, knowledge standard, exam, quality, templates | this repo | ✅ 16 Dec 2026 |
| 2 | **Roles one by one** (org chart v0.2): mandate, handbook from primary sources, sources for updates, exam, fixes until it passes | certified roles | ✅ 17 Dec 2026 (33 roles passed the general exam) |
| 3 | **Board meeting on the test company:** skill `meeting`, Reviewer, Retro, Librarian | the whole board runs on a fictional company | ✅ 17 Dec 2026, closed by the owner's decision "good enough, let's move on": the 22 Dec meeting passed with 86.4%, the 29 Dec one failed (80 and 70%), after it Chief of Staff 0.10 passed the exam 92/92/92%, the 29 Dec record passed; the 5 Jan meeting is prepared, not run. The formal Success target (3 meetings) not met. Overview `company/_test/meeting-runs/README.md` |
| 4 | **Connecting the first real company:** company folder in its base, transfer of existing lessons and decisions, data read-only | the board runs on a real company | prepared 17 Dec: entry for a new user (`CLAUDE.md`, hook with company status, `/connect`, `/meeting` finds the company by itself, the Data analyst reads connectors read-only), tested on a clean copy of the repo with a fictional bakery |
| 5 | **App and product:** based on what hurts; people's tasks (today ClickUp) directly in the app; product for other CEOs via `zvaliduj` | decision | |

## Order of roles in phase 2

First the roles that manage and verify the others, then the board one member at a time with all its specialists (specialists first, team lead last, once they know what their people can do).

1. **Chief of Staff** (manages everything else, specification in detail)
2. **Exam grader** and **test company** (without them nobody can be examined), **Reviewer**
3. **Data analyst**, **Librarian**, **Retro**, **Researcher**, **Guide**
4. **CRO** team: Performance advertising, Measurement and attribution, SEO and content, … , then CRO
5. **COO** team, then COO
6. **CFO** team, then CFO
7. **CPTO** team: Systems and IT, AI and automation, Product (full version, owner's change 17 Dec), then CPTO (`docs/proposal-team-cpto.md`, approved 17 Dec)
8. **Devil's advocate**

## Status of roles (33)

| Role | ID | Mandate | Handbook | Card | Exam | Certification |
|---|---|---|---|---|---|---|
| Chief of Staff | `chief-of-staff` | ✅ 0.9 | ✅ 6 chapters | ✅ | ✅ 0.9 + Reviewer 0.2, 100/100/100% | general level passed; company level only on a real company; owner's spot check |
| Exam grader | `exam-grader` | ✅ 0.1 | ✅ 2 chapters | ✅ | calibration on the owner | |
| Reviewer | `reviewer` | ✅ 0.2 | ✅ 2 chapters | ✅ | ✅ planted errors, pass^3 | agreement with the owner is not collected |
| Data analyst | `data-analyst` | ✅ 0.1 | ✅ 3 chapters | ✅ | ✅ 12 questions over exports, pass^3 (92/96/96%) | general level passed |
| Librarian | `librarian` | ✅ 0.1 | ✅ 2 chapters | ✅ | ✅ 12 questions, pass^3 (96/96/100%) | general level passed |
| Retro | `retro` | ✅ 0.1 | ✅ 2 chapters | ✅ | ✅ 6 questions over 3 fictional board meetings, pass^3 (Fable 100/100/92%, Opus 92/92/100%) | general level passed |
| Researcher | `researcher` | ✅ 0.1 | ✅ 2 chapters | ✅ | ✅ 8 questions over a fictional platform, pass^3 (100/94/100%) + live test on the web | general level passed |
| Guide | `guide` | ✅ 0.1 | ✅ 2 chapters | ✅ | ✅ 10 questions over the fictional Pekárna Kvásek, pass^3 (85/90/85%) | general level passed |
| Performance advertising | `cro-ads` | ✅ 0.1 | ✅ 7 chapters (68 sources: Google, Meta, Sklik, marketing basics) | ✅ | ✅ 14 questions over Čistě s.r.o., pass^3 (89/89/89%) | general level passed |
| Measurement and attribution | `cro-measurement` | ✅ 0.1 | ✅ 4 chapters (55 sources: GA4, GTM and consent, attribution, incrementality) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (100%) | general level passed (1 run) |
| SEO and content | `cro-seo` | ✅ 0.1 | ✅ 4 chapters (57 sources: basics, content and spam, technical SEO, local SEO and Seznam, AI search) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (94%) | general level passed (1 run) |
| Creative and messaging | `cro-creative` | ✅ 0.1 | ✅ 4 chapters (47 sources: messaging and brand, creative for performance, advertising law, AI content and platform rules) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (88%) | general level passed (1 run) |
| Web and conversion | `cro-web` | ✅ 0.1 | ✅ 4 chapters (43 sources: forms, A/B tests, Core Web Vitals, accessibility and Act 424/2023) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (94%) | general level passed (1 run) |
| Sales and CRM (merged) | `cro-sales` | ✅ 0.1 | ✅ 4 chapters (42 sources: funnel and forecast, offer and negotiation, CRM data and GDPR, email deliverability) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (100%) | general level passed (1 run) |
| Voice of the customer and competition | `cro-customer` | ✅ 0.1.1 | ✅ 4 chapters (42 sources: interviews and JTBD, reviews and NPS, competition, GDPR and research ethics) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run + fix of 3 questions (94%) | general level passed (1 run) |
| Retention and care | `cro-retention` | ✅ 0.1 | ✅ 4 chapters (40 sources: churn and cohorts, why to retain and why they leave, onboarding and win-back, messaging law and cancellation) | ✅ | ✅ 8 questions over Čistě s.r.o., light mode 1 run (100%) | general level passed (1 run) |
| CRO | `cro` | ✅ 0.1 | ✅ 4 chapters (31 sources: funnel and one lever, budget and marginal customer price, conflicts and combining opinions, recommendations to the owner) | ✅ | ✅ 8 questions over a Čistě s.r.o. board meeting, light mode 1 run (100%) | general level passed (1 run) |
| KPIs and anomalies | `coo-kpi` | ✅ 0.1 | ✅ 4 chapters (32 sources: fluctuation vs. noise, seasonality and comparison, finding causes, metric definitions and data quality) | ✅ | ✅ 8 questions over 12 weeks of Čistě s.r.o. KPIs, light mode 1 run (100%) | general level passed (1 run) |
| Processes and tasks (merged) | `coo-processes` | ✅ 0.1 | ✅ 4 chapters (31 sources: procedures and checklists, bottlenecks and workflow, tasks and meetings, what to automate) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (100%) | general level passed (1 run) |
| Suppliers and partners | `coo-suppliers` | ✅ 0.1 (lighter) | ✅ 3 chapters (22 sources: selecting and evaluating suppliers, contracts, SLA and dependence, insurance and damages at customers) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
| People and hiring | `coo-people` | ✅ 0.1 | ✅ 4 chapters (35 sources: labour law for a small company, hiring and selection, onboarding, turnover and pay, foreigners and agencies) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (100%) | general level passed (1 run) |
| COO | `coo` | ✅ 0.1 | ✅ 2 own chapters (18 sources: capacity and operating model, aligning operations with revenue) + 2 shared with CRO | ✅ | ✅ 8 questions over a Čistě s.r.o. board meeting, light mode 1 run (88%) | general level passed (1 run) |
| Reporting and plan (merged) | `cfo-reporting` | ✅ 0.1 | ✅ 4 chapters (33 sources: statements and accounting, management P&L, plan and budget, variance analysis) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
| Cash flow | `cfo-cash` | ✅ 0.1 | ✅ 3 chapters (31 sources: cash outlook, working capital and receivables, financing and crisis) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode (81% → after fix 94%) | general level passed (1 run) |
| Unit economics and pricing | `cfo-unit` | ✅ 0.1 | ✅ 4 chapters (37 sources: margin and labor costs, economics of a decision, customer value, pricing) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
| Taxes and obligations | `cfo-tax` | ✅ 0.1 | ✅ 3 chapters (33 sources: VAT on services, wages and contributions, income tax and calendar) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (100%) | general level passed (1 run) |
| Law and contracts | `cfo-legal` | ✅ 0.1 | ✅ 4 chapters (22 sources: terms for consumers, contracts with businesses, GDPR of the company as controller, managing director (jednatel) and s.r.o.) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
| CFO | `cfo` | ✅ 0.1 | ✅ 2 chapters (24 sources: financial picture, allocation of money) + 2 shared with CRO | ✅ | ✅ 8 questions over a Čistě s.r.o. board meeting, light mode 1 run (94%) | general level passed (1 run) |
| Product | `cpto-product` | ✅ 0.1 (full) | ✅ 5 chapters (74 sources: discovering needs, priorities and roadmap, briefs, estimates and acceptance, metrics and product-market fit, launch and life of a feature) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (100%) | general level passed (1 run) |
| Systems and IT | `cpto-it` | ✅ 0.1 | ✅ 4 chapters (51 sources: tools and costs, access and security, integrations and data flow, replacing a system) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
| AI and automation | `cpto-ai` | ✅ 0.1 | ✅ 3 chapters (46 sources: with what and for how much, AI quality and safety, AI Act for a company after the Omnibus) | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (88%) | general level passed (1 run) |
| CPTO | `cpto` | ✅ 0.1.1 | ✅ 2 own chapters (27 sources: technical picture of the company, technical decisions) + 2 shared with CRO + allocation of money with CFO | ✅ | ✅ 8 questions over a Čistě s.r.o. board meeting, light mode 1 run (69% → after output fix 88%) | general level passed (1 run) |
| Devil's advocate | `devils-advocate` | ✅ 0.1 (Fable) | ✅ 3 chapters (39 sources: assumptions and risks, Success target, Stop-loss and reversibility, evaluating decisions) + 2 shared with CRO | ✅ | ✅ 8 questions over Čistě s.r.o. materials, light mode 1 run (94%) | general level passed (1 run) |
