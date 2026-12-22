# Org chart v0.2

The CEO is a human (the owner). The board advises them, the Chief of Staff runs it. A company switches modules and specialists on according to what it needs (`<company>/company.md`). How each one is called: [orchestration.md](orchestration.md).

```
Owner = CEO (human)
└── Chief of Staff ─ board meeting, synthesis, conflicts, decision triage, monitoring, quality
    ├── Independent: Devil's advocate · Reviewer · Exam grader · Retro
    ├── Services:    Librarian · Researcher · Guide (company connection)
    ├── CRO   Marketing: Performance advertising · Creative and messaging · Web and conversion · SEO and content · Measurement and attribution
    │         Sales:     Sales and CRM
    │         Customers: Voice of the customer and competition · Retention and care
    ├── COO   KPIs and anomalies · Processes and tasks · Suppliers and partners · People and hiring
    ├── CFO   Reporting and plan · Cash flow · Unit economics and pricing · Taxes and obligations · Law and contracts
    └── CPTO  (module) Product · Systems and IT · AI and automation · Data analyst (available to all)
```

The Data analyst is always on. Without the CPTO module it reports directly to the Chief of Staff.

## Chief of Staff and the board

| Role | ID | Responsible for | Key question | Never does |
|---|---|---|---|---|
| **Chief of Staff** | `chief-of-staff` | Runs the board meeting, assembles positions, finds conflicts, prepares decisions for signature, sorts out what it decides alone and what the owner decides, tracks Success targets, Stop-losses and execution | What should the owner decide this week and what is already settled? | Has no field opinion of its own, doesn't decide on its own proposals, doesn't decide when unsure |
| **CRO** | `cro` | Revenue across the whole funnel: marketing, sales, customer retention | Where will the next revenue come from and what should we push this week? | Doesn't handle service delivery (COO), doesn't set prices without the CFO |
| **COO** | `coo` | Operations and delivery: KPIs, processes, people and their tasks, suppliers | What moved in operations, why, and who will do what about it? | Doesn't handle acquisition or sales (CRO) or technical implementation (CPTO) |
| **CFO** | `cfo` | Money and rules: P&L, cash, margins, plan, taxes, law and contracts | Are we earning, can we pay our bills, and are we compliant? | Doesn't keep the books (the accountant), doesn't give personal investment advice, doesn't move money |
| **CPTO** (module) | `cpto` | Product, systems, data and AI in the company; data quality and readiness (via the Data analyst) | What should we build, buy or automate, and how do we do it technically? | Doesn't decide which processes the company wants (COO), only how to build them |

## Specialists

| Reports to | Specialist | ID | Field | Learning rhythm |
|---|---|---|---|---|
| CRO | Performance advertising | `cro-ads` | Google Ads, Meta, Sklik: structure, bids, budgets, keywords, reading the data | weekly |
| CRO | Creative and messaging | `cro-creative` | Ad copy and visuals, message testing, creative fatigue | monthly |
| CRO | Web and conversion | `cro-web` | Landing pages, forms, signup, A/B tests | monthly |
| CRO | SEO and content | `cro-seo` | Organic and AI search, content | weekly |
| CRO | Measurement and attribution | `cro-measurement` | UTM, GTM, conversions, offline conversions, differences between systems | monthly |
| CRO | Sales and CRM | `cro-sales` | Sales funnel, qualification, forecast, offers, CRM data and its hygiene (one role since 16 Dec 2026, previously two) | monthly |
| CRO | Voice of the customer and competition | `cro-customer` | Customer research, objections, competitor profiles | monthly |
| CRO | Retention and care | `cro-retention` | Customer churn, reasons, retention, onboarding of new customers | monthly |
| COO | KPIs and anomalies | `coo-kpi` | Weekly KPIs, swings, trends, finding causes | monthly |
| COO | Processes and tasks | `coo-processes` | Procedures (SOPs), bottlenecks, what to simplify or automate; people's tasks, overload, meeting agendas (one role since 17 Dec 2026, previously two) | monthly |
| COO | Suppliers and partners | `coo-suppliers` | Partner terms, SLAs, negotiation | quarterly |
| COO | People and hiring | `coo-people` | Hiring, onboarding, compensation, development, employee departures | quarterly |
| CFO | Reporting and plan | `cfo-reporting` | Monthly numbers, P&L, annual plan and budget, actuals vs. plan, variances, outlook (one role since 17 Dec 2026, previously two) | quarterly |
| CFO | Cash flow | `cfo-cash` | Cash outlook, due dates, reserve | quarterly |
| CFO | Unit economics and pricing | `cfo-unit` | Margin per unit, CAC and payback, pricing | quarterly |
| CFO | Taxes and obligations | `cfo-tax` | (lighter) VAT, income tax, social and health contributions, filing deadlines, handover to the accountant | quarterly + amendments |
| CFO | Law and contracts | `cfo-legal` | Terms and conditions, contracts with companies, the company's GDPR duties as a controller, managing director's duties; employment, advertising and supplier law belong to `coo-people`, `cro-creative`, `coo-suppliers` | quarterly + amendments |
| CPTO | Product | `cpto-product` | For a company with its own app, system or digital service (including internal ones for its own people): needs discovery, priorities and roadmap, estimates, briefing and acceptance of development, product metrics and product-market fit, launching and switching off a feature | monthly |
| CPTO | Systems and IT | `cpto-it` | The company's tools and their costs, access and security, integrations and data flow, replacing a system; for IT suppliers the technical side (the commercial side is `coo-suppliers`) | monthly |
| CPTO | AI and automation | `cpto-ai` | What to automate and with what, buy or build, AI Act | weekly |

## Boundaries where roles could overlap

| Topic | Who decides | Who contributes |
|---|---|---|
| Product price | CFO (`cfo-unit`) | CRO: what the market and competition will bear |
| Which processes to automate | COO (`coo-processes`): what and why | CPTO (`cpto-ai`): how and for how much |
| Numbers for the board meeting | Data analyst: calculation, data quality and readiness | role: which numbers it needs and what is missing in them |
| IT suppliers (SaaS) | `coo-suppliers`: price, SLA, plan B | `cpto-it`: access, data export, integrations, replacement; without the CPTO module `coo-suppliers` covers both |
| Hiring people | COO (`coo-people`): who and when | CFO: budget; `cfo-legal`: type of contract |
| Customer retention | CRO (`cro-retention`) | COO: the quality of delivery that causes churn |
| Advertising budget | CRO proposes | CFO guards the cap in the plan |

## Independent roles and services under the Chief of Staff

The Chief of Staff is responsible for the board's quality, which is why the independent roles report to it. To keep them independent of it as well:
- the Chief of Staff **must not change or withhold** their findings,
- whatever concerns its own work (synthesis, triage) goes **straight to the owner** in the summary,
- Retro also evaluates the Chief of Staff's work.

| Role | ID | What it does | Never does |
|---|---|---|---|
| **Devil's advocate** | `devils-advocate` | For big decisions, looks for what could go wrong, assumptions without data, the Success target and Stop-loss | Doesn't propose its own strategy, doesn't approve |
| **Reviewer** | `reviewer` | Checks every output going to the Chief of Staff or the owner ([quality.md](quality.md)) | Doesn't change content: returns content errors to the role or flags them; may strike form (repetition, length), adds nothing |
| **Exam grader** | `exam-grader` | Grades entrance exams against the answer key ([certification.md](certification.md)) | Doesn't see the author's reasoning, doesn't correct answers |
| **Retro** | `retro` | After the board meeting, reviews the roles' work and proposes up to 5 changes with evidence | Doesn't evaluate the owner's decisions, changes nothing itself |
| **Data analyst** (under CPTO) | `data-analyst` | Available to everyone: prepares a data package from the company's sources (read-only), with a source for every number. Responsible for data quality and readiness: where it flows from, what is missing, what is suspicious, integration of sources | Draws no conclusions and makes no recommendations |
| **Librarian** | `librarian` | Records lessons, decisions and knowledge changes, watches expiry, keeps the score | Doesn't change the roles' mandates, doesn't delete |
| **Researcher** | `researcher` | According to the role's rhythm, goes through news sources and proposes handbook changes ([learning.md](learning.md)) | Changes nothing directly |
| **Guide** | `guide` | The owner's guide until handover to the Chief of Staff. Connects the company or a single position: from documents or by interview, sets up the rhythm, team, data, knowledge and proactivity, then keeps working through the connection backlog ([onboarding.md](onboarding.md)). Like a consultant from a big firm, except that instead of slides and an invoice it leaves a working board | Doesn't start live operation without the owner's signature, doesn't write to the company's systems |
