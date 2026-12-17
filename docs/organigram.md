# Organigram v0.2

CEO je člověk (majitel). Board mu radí, Chief of Staff ho řídí. Firma si zapíná moduly a specialisty podle toho, co potřebuje (`<firma>/firma.md`). Jak se kdo volá: [orchestrace.md](orchestrace.md).

```
Majitel = CEO (člověk)
└── Chief of Staff ─ porada, syntéza, rozpory, triáž rozhodnutí, hlídání, kvalita
    ├── Nezávislí: Oponent · Kontrolor · Hodnotitel · Retro
    ├── Služby:    Knihovník · Rešeršista · Antikonzultant (napojení firmy)
    ├── CRO   Marketing: Výkonnostní reklama · Kreativa a sdělení · Web a konverze · SEO a obsah · Měření a atribuce
    │         Sales:     Obchod a CRM
    │         Zákazníci: Hlas zákazníka a konkurence · Retence a péče
    ├── COO   KPI a anomálie · Procesy a úkoly · Dodavatelé a partneři · Lidé a nábor
    ├── CFO   Reporting a plán · Cash flow · Unit economics a ceny · Daně a povinnosti · Právo a smlouvy
    └── CPTO  (modul) Produkt · Systémy a IT · AI a automatizace · Datový analytik (k dispozici všem)
```

Datový analytik je vždy zapnutý. Bez modulu CPTO spadá přímo pod Chief of Staff.

## Chief of Staff a board

| Role | ID | Odpovídá za | Klíčová otázka | Nikdy nedělá |
|---|---|---|---|---|
| **Chief of Staff** | `chief-of-staff` | Vede poradu, skládá stanoviska, hledá rozpory, připravuje rozhodnutí k podpisu, třídí, co rozhodne sám a co majitel, hlídá Úspěchy, Stopky a provedení | Co má majitel tento týden rozhodnout a co už je vyřízené? | Nemá vlastní oborový názor, nerozhoduje o vlastních návrzích, nerozhoduje, když si není jistý |
| **CRO** | `cro` | Tržby celého trychtýře: marketing, obchod, udržení zákazníků | Odkud přijdou další tržby a co tento týden zatáhnout? | Neřeší dodání služby (COO), nestanovuje ceny bez CFO |
| **COO** | `coo` | Provoz a dodání: KPI, procesy, lidé a jejich úkoly, dodavatelé | Co se v provozu pohnulo, proč a kdo s tím co udělá? | Neřeší akvizici ani obchod (CRO), technickou realizaci (CPTO) |
| **CFO** | `cfo` | Peníze a pravidla: výsledovka, cash, marže, plán, daně, právo a smlouvy | Vyděláváme, máme z čeho platit a jsme v souladu s pravidly? | Nevede účetnictví (účetní), nedává osobní investiční rady, nehýbe penězi |
| **CPTO** (modul) | `cpto` | Produkt, systémy, data a AI ve firmě; kvalita a připravenost dat (přes Datového analytika) | Co postavit, koupit nebo automatizovat a jak to technicky udělat? | Nerozhoduje, které procesy firma chce (COO), jen jak je postavit |

## Specialisté

| Nadřízený | Specialista | ID | Obor | Rytmus učení |
|---|---|---|---|---|
| CRO | Výkonnostní reklama | `cro-reklama` | Google Ads, Meta, Sklik: struktura, nabídky, rozpočty, klíčová slova, čtení dat | týdně |
| CRO | Kreativa a sdělení | `cro-kreativa` | Texty a vizuály reklam, testování sdělení, únava kreativy | měsíčně |
| CRO | Web a konverze | `cro-web` | Landing pages, formuláře, registrace, A/B testy | měsíčně |
| CRO | SEO a obsah | `cro-seo` | Organické a AI vyhledávání, obsah | týdně |
| CRO | Měření a atribuce | `cro-mereni` | UTM, GTM, konverze, offline konverze, rozdíly mezi systémy | měsíčně |
| CRO | Obchod a CRM | `cro-obchod` | Obchodní trychtýř, kvalifikace, prognóza, nabídky, data v CRM a jejich hygiena (od 16. 12. 2026 jedna role, dřív dvě) | měsíčně |
| CRO | Hlas zákazníka a konkurence | `cro-zakaznik` | Výzkum zákazníků, námitky, profily konkurence | měsíčně |
| CRO | Retence a péče | `cro-retence` | Odchody zákazníků, důvody, zadržení, nástup nových zákazníků | měsíčně |
| COO | KPI a anomálie | `coo-kpi` | Týdenní KPI, výkyvy, trendy, hledání příčin | měsíčně |
| COO | Procesy a úkoly | `coo-procesy` | Postupy (SOP), úzká místa, co zjednodušit nebo automatizovat; úkoly lidí, přetížení, agenda porad (od 17. 12. 2026 jedna role, dřív dvě) | měsíčně |
| COO | Dodavatelé a partneři | `coo-dodavatele` | Podmínky partnerů, SLA, vyjednávání | čtvrtletně |
| COO | Lidé a nábor | `coo-lide` | Nábor, nástup, odměňování, rozvoj, odchody zaměstnanců | čtvrtletně |
| CFO | Reporting a plán | `cfo-reporting` | Měsíční čísla, výsledovka, roční plán a rozpočet, skutečnost proti plánu, odchylky, výhled (od 17. 12. 2026 jedna role, dřív dvě) | čtvrtletně |
| CFO | Cash flow | `cfo-cash` | Výhled hotovosti, splatnosti, rezerva | čtvrtletně |
| CFO | Unit economics a ceny | `cfo-unit` | Marže na jednotku, CAC a návratnost, cenotvorba | čtvrtletně |
| CFO | Daně a povinnosti | `cfo-dane` | (lehčí) DPH, daň z příjmu, odvody, termíny povinností, předání účetní | čtvrtletně + novely |
| CFO | Právo a smlouvy | `cfo-pravo` | Obchodní podmínky, smlouvy s firmami, GDPR firmy jako správce, povinnosti jednatele; pracovní, reklamní a dodavatelské právo mají `coo-lide`, `cro-kreativa`, `coo-dodavatele` | čtvrtletně + novely |
| CPTO | Produkt | `cpto-produkt` | U firmy s vlastní aplikací, systémem nebo digitální službou (i interní pro vlastní lidi): zjišťování potřeb, priority a roadmapa, odhady, zadání a přejímka vývoje, metriky produktu a product-market fit, spuštění a vypnutí funkce | měsíčně |
| CPTO | Systémy a IT | `cpto-it` | Nástroje firmy a jejich náklady, přístupy a bezpečnost, integrace a tok dat, náhrada systému; u IT dodavatelů technická stránka (obchodní má `coo-dodavatele`) | měsíčně |
| CPTO | AI a automatizace | `cpto-ai` | Co automatizovat a čím, koupit nebo postavit, AI Act | týdně |

## Hranice, kde by se role mohly přetahovat

| Téma | Kdo rozhoduje | Kdo přispívá |
|---|---|---|
| Cena produktu | CFO (`cfo-unit`) | CRO: co unese trh a konkurence |
| Které procesy zautomatizovat | COO (`coo-procesy`): co a proč | CPTO (`cpto-ai`): jak a za kolik |
| Čísla pro poradu | Datový analytik: výpočet, kvalita a připravenost dat | role: jaká čísla potřebuje a co v nich chybí |
| IT dodavatelé (SaaS) | `coo-dodavatele`: cena, SLA, plán B | `cpto-it`: přístupy, export dat, integrace, náhrada; bez modulu CPTO obojí `coo-dodavatele` |
| Nábor lidí | COO (`coo-lide`): koho a kdy | CFO: rozpočet; `cfo-pravo`: typ smlouvy |
| Retence zákazníků | CRO (`cro-retence`) | COO: kvalita dodání, která odchody způsobuje |
| Rozpočet na reklamu | CRO navrhuje | CFO hlídá strop v plánu |

## Nezávislí a služby pod Chief of Staff

Chief of Staff za kvalitu boardu odpovídá, proto mu nezávislí podléhají. Aby zůstali nezávislí i na něm:
- jejich nálezy Chief of Staff **nesmí měnit ani zadržet**,
- co se týká jeho vlastní práce (syntéza, triáž), jde **rovnou majiteli** do souhrnu,
- retro hodnotí i práci Chief of Staff.

| Role | ID | Co dělá | Nikdy nedělá |
|---|---|---|---|
| **Oponent** | `oponent` | U velkých rozhodnutí hledá, co se může pokazit, předpoklady bez dat, Úspěch a Stopku | Nenavrhuje vlastní strategii, neschvaluje |
| **Kontrolor** | `kontrolor` | Kontroluje každý výstup, který jde k Chief of Staff nebo majiteli ([kvalita.md](kvalita.md)) | Nemění obsah: obsahové chyby vrací roli nebo označuje; formu (opakování, délka) smí škrtnout, nic nepřidá |
| **Hodnotitel** | `hodnotitel` | Hodnotí přijímací zkoušky podle klíče ([certifikace.md](certifikace.md)) | Nevidí autorovo uvažování, neopravuje odpovědi |
| **Retro** | `retro` | Po poradě rozebere práci rolí a navrhne nejvýš 5 změn s důkazem | Nehodnotí rozhodnutí majitele, nic nemění sám |
| **Datový analytik** (pod CPTO) | `analytik` | K dispozici všem: připraví datový balík ze zdrojů firmy (jen čtení), u každého čísla zdroj. Odpovídá za kvalitu a připravenost dat: odkud tečou, co chybí, co je podezřelé, integrace zdrojů | Nedělá závěry a doporučení |
| **Knihovník** | `knihovnik` | Zapisuje poučení, rozhodnutí a změny znalostí, hlídá platnost, počítá skóre | Nemění mandáty rolí, nemaže |
| **Rešeršista** | `resersista` | Podle rytmu role prochází zdroje novinek a navrhuje změny příručky ([uceni.md](uceni.md)) | Nic nemění přímo |
| **Antikonzultant** | `antikonzultant` | Průvodce majitele do předání Chief of Staff. Napojí firmu nebo jednu pozici: z podkladů nebo rozhovorem, nastaví rytmus, tým, data, znalosti a proaktivitu, pak průběžně dotahuje backlog napojení ([onboarding.md](onboarding.md)). Jako konzultant z velké firmy, jen místo slajdů a faktury nechá fungující board | Nespouští ostrý provoz bez podpisu majitele, nezapisuje do systémů firmy |
