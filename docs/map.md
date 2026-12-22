# Map: who talks to whom and what runs in the background

In detail: [orchestration.md](orchestration.md) (who calls whom), [org-chart.md](org-chart.md) (roles), [without-owner.md](without-owner.md) (running without the owner).

## Who talks to whom

![Who talks to whom](img/map-en-agents.svg)

The same as a diagram:

```mermaid
flowchart TB
  M["Owner<br/>decides"]
  A["Guide<br/>company connection"] -. "leads until handover" .-> M
  M -- "asks, signs" --> CoS["Chief of Staff<br/>manages, sorts, watches deadlines"]
  CoS -- "summary, queue, Morning coffee" --> M
  CoS --> AN["Data analyst<br/>numbers, read-only"] & KO["Reviewer<br/>checks numbers and sources"] & OP["Devil's advocate<br/>big things, different model"]
  CoS --> KN["Librarian<br/>writes memory after signature"] & RE["Retro"] & RS["Researcher"] & HO["Exam grader<br/>role exams"]
  CoS -- "board meeting topic, everyone writes on their own" --> CRO & COO & CFO & CPTO
  CRO -- "invites up to 3" --> S1["8 specialists<br/>ads, measurement, SEO, web,<br/>creative, retention, sales, customer"]
  COO -- "invites up to 3" --> S2["4 specialists<br/>KPIs, processes, people, suppliers"]
  CFO -- "invites up to 3" --> S3["5 specialists<br/>cash, taxes, legal,<br/>reporting, unit economics"]
  CPTO -- "invites up to 3" --> S4["4 specialists<br/>product, IT, AI, data analyst"]
  KN -- "writes" --> F[("Company folder<br/>memory kept by the owner")]
  F -. "everyone reads" .-> CoS
```

## What runs in the background (never waits for the owner)

![Background runs](img/map-en-runs.svg)

The same as a diagram:

```mermaid
flowchart LR
  subgraph R["Morning coffee · workdays 6:00 · /morning-coffee"]
    r1[Data analyst] --> r2[Role at the deviation] --> r3[Reviewer] --> r4[Triage] --> r5[Allowed action up to the limit,<br/>the rest to the queue] --> r6[["Morning coffee"]]
  end
  subgraph P["Meeting · once a week · /meeting"]
    p1[Data analyst] --> p2[Board and specialists] --> p3[Reviewer] --> p4[Conflicts, devil's advocate] --> p5[["Summary for signature"]] --> p6[Librarian, retro]
  end
  subgraph U["Learning round · Monday 4:00, roles by rhythm · /learning-round"]
    u1[Researcher] --> u2[Change proposal] --> u3[Librarian] --> u4[Exam 3×] --> u5[["New role version"]]
  end
  subgraph N["Finishing the connection · after 30 days, then quarterly · /connect"]
    n1[Guide] --> n2[Piece of the backlog] --> n3[Test query] --> n4[["Recorded in the connection"]]
  end
```

| Run | What it may do without the owner | Where the result is |
|---|---|---|
| Morning coffee | actions from the catalog the owner has allowed, up to the limit | `<company>/morning-coffee/` |
| Board meeting | prepare the summary, executes nothing | `<company>/meetings/<date>/summary.md` |
| Learning round | change a handbook only after a passed exam, at most 3 roles and 1 exam per round | `learning/<date>.md`, role changelog |
| Finishing the connection | connect another read-only source after consent | `<company>/connect.md` |
