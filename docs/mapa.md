# Mapa: kdo s kým mluví a co běží na pozadí

Podrobně: [orchestrace.md](orchestrace.md) (kdo koho volá), [organigram.md](organigram.md) (role), [bez-majitele.md](bez-majitele.md) (běh bez majitele).

## Kdo s kým mluví

![Kdo s kým mluví](img/mapa-cs-agenti.svg)

Totéž jako diagram:

```mermaid
flowchart TB
  M["Majitel<br/>rozhoduje"]
  A["Antikonzultant<br/>napojení firmy"] -. "vede do předání" .-> M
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

## Co běží na pozadí (nikdy nečeká na majitele)

![Běhy na pozadí](img/mapa-cs-behy.svg)

Totéž jako diagram:

```mermaid
flowchart LR
  subgraph R["Ranní káva · pracovní dny 6:00 · /ranni-kava"]
    r1[Analytik] --> r2[Role u odchylky] --> r3[Kontrolor] --> r4[Triáž] --> r5[Povolená akce do limitu,<br/>zbytek do fronty] --> r6[["Ranní káva"]]
  end
  subgraph P["Porada · jednou týdně · /porada"]
    p1[Analytik] --> p2[Board a specialisté] --> p3[Kontrolor] --> p4[Rozpory, oponent] --> p5[["Souhrn k podpisu"]] --> p6[Knihovník, retro]
  end
  subgraph U["Kolo učení · pondělí 4:00, role podle rytmu · /kolo-uceni"]
    u1[Rešeršista] --> u2[Návrh změny] --> u3[Knihovník] --> u4[Zkouška 3×] --> u5[["Nová verze role"]]
  end
  subgraph N["Dotahování napojení · po 30 dnech, pak čtvrtletně · /napojeni"]
    n1[Antikonzultant] --> n2[Kousek backlogu] --> n3[Zkušební dotaz] --> n4[["Zapsáno v napojení"]]
  end
```

| Běh | Co smí bez majitele | Kde je výsledek |
|---|---|---|
| Ranní káva | akce z katalogu, které majitel povolil, do limitu | `<firma>/ranni-kava/` |
| Porada | připravit souhrn, nic neprovede | `<firma>/porady/<datum>/souhrn.md` |
| Kolo učení | změnit příručku jen po prošlé zkoušce, nejvýš 3 role a 1 zkouška za kolo | `uceni/<datum>.md`, changelog role |
| Dotahování napojení | napojit další zdroj jen pro čtení po souhlasu | `<firma>/napojeni.md` |
