# Map: who talks to whom and what runs in the background

In detail: [orchestration.md](orchestration.md) (who calls whom), [org-chart.md](org-chart.md) (roles), [without-owner.md](without-owner.md) (running without the owner).

## Who talks to whom

![Who talks to whom](img/map-en-agents.svg)

The same as a diagram:

```mermaid
flowchart TB
  M["Majitel<br/>rozhoduje"]
  A["Průvodce<br/>napojení firmy"] -. "vede do předání" .-> M
  M -- "ptá se, podepisuje" --> CoS["Chief of Staff<br/>řídí, třídí, hlídá termíny"]
  CoS -- "souhrn, fronta, Ranní káva" --> M
  CoS --> AN["Analytik<br/>čísla, jen čtení"] & KO["Kontrolor<br/>ověří čísla a zdroje"] & OP["Oponent<br/>velké věci, jiný model"]
  CoS --> KN["Knihovník<br/>zapíše paměť po podpisu"] & RE["Retro"] & RS["Rešeršista"] & HO["Hodnotitel<br/>zkoušky rolí"]
  CoS -- "téma porady, každý píše sám" --> CRO & COO & CFO & CPTO
  CRO -- "zve až 3" --> S1["8 specialistů<br/>reklama, měření, SEO, web,<br/>kreativa, retence, obchod, zákazník"]
  COO -- "zve až 3" --> S2["4 specialisté<br/>KPI, procesy, lidé, dodavatelé"]
  CFO -- "zve až 3" --> S3["5 specialistů<br/>hotovost, daně, právo,<br/>reporting, unit economics"]
  CPTO -- "zve až 3" --> S4["4 specialisté<br/>produkt, IT, AI, datový analytik"]
  KN -- "zapisuje" --> F[("Složka firmy<br/>paměť u majitele")]
  F -. "čtou všichni" .-> CoS
```

## What runs in the background (never waits for the owner)

![Background runs](img/map-en-runs.svg)

The same as a diagram:

```mermaid
flowchart LR
  subgraph R["Ranní káva · pracovní dny 6:00 · /morning-coffee"]
    r1[Analytik] --> r2[Role u odchylky] --> r3[Kontrolor] --> r4[Triáž] --> r5[Povolená akce do limitu,<br/>zbytek do fronty] --> r6[["Ranní káva"]]
  end
  subgraph P["Porada · jednou týdně · /meeting"]
    p1[Analytik] --> p2[Board a specialisté] --> p3[Kontrolor] --> p4[Rozpory, oponent] --> p5[["Souhrn k podpisu"]] --> p6[Knihovník, retro]
  end
  subgraph U["Kolo učení · pondělí 4:00, role podle rytmu · /learning-round"]
    u1[Rešeršista] --> u2[Návrh změny] --> u3[Knihovník] --> u4[Zkouška 3×] --> u5[["Nová verze role"]]
  end
  subgraph N["Dotahování napojení · po 30 dnech, pak čtvrtletně · /connect"]
    n1[Průvodce] --> n2[Kousek backlogu] --> n3[Zkušební dotaz] --> n4[["Zapsáno v napojení"]]
  end
```

| Run | What it may do without the owner | Where the result is |
|---|---|---|
| Morning coffee | actions from the catalog the owner has allowed, up to the limit | `<firma>/morning-coffee/` |
| Board meeting | prepare the summary, executes nothing | `<firma>/meetings/<datum>/summary.md` |
| Learning round | change a handbook only after a passed exam, at most 3 roles and 1 exam per round | `learning/<datum>.md`, role changelog |
| Finishing the connection | connect another read-only source after consent | `<firma>/connect.md` |
