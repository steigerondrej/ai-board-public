# Plán a stav rolí

## Fáze

| # | Fáze | Výstup | Stav |
|---|---|---|---|
| 1 | **Základ projektu** bez kontextu jakékoli firmy: principy, architektura, organigram, standard znalostí, zkouška, kvalita, šablony | toto repo | ✅ 16. 12. 2026 |
| 2 | **Role jedna po druhé** (organigram v0.2): mandát, příručka z primárních zdrojů, zdroje pro aktualizace, zkouška, opravy, dokud neprojde | certifikované role | ✅ 17. 12. 2026 (33 rolí prošlo obecnou zkouškou) |
| 3 | **Porada na testovací firmě:** skill `porada`, kontrolor, retro, knihovník | board běží celý na vymyšlené firmě | ✅ 17. 12. 2026, uzavřeno rozhodnutím majitele „dost dobré, jdeme dál“: porada 22. 12. prošla 86,4 %, 29. 12. neprošla (80 a 70 %), po ní Chief of Staff 0.10 prošel zkouškou 92/92/92 %, zápis 29. 12. prošel; porada 5. 1. připravená, nepuštěná. Formální Úspěch (3 porady) nesplněn. Přehled `firma/_testovaci/porady-behy/README.md` |
| 4 | **Napojení první skutečné firmy:** složka firmy v její bázi, převod existujících poučení a rozhodnutí, data jen čtení | board běží na skutečné firmě | připraveno 17. 12.: vstup pro nového uživatele (`CLAUDE.md`, hook se stavem firmy, `/napojeni`, `/porada` najde firmu sama, analytik čte konektory jen pro čtení), otestováno na čisté kopii repa s vymyšlenou pekárnou |
| 5 | **Appka a produkt:** podle toho, co bolí; úkoly lidí (dnes ClickUp) přímo v appce; produkt pro jiné CEO přes `zvaliduj` | rozhodnutí | |

## Pořadí rolí ve fázi 2

Nejdřív role, které řídí a ověřují ostatní, pak board po jednom členu se všemi jeho specialisty (specialisté první, šéf týmu na konec, až ví, co jeho lidi umí).

1. **Chief of Staff** (řídí všechno ostatní, specifikace do detailu)
2. **Hodnotitel** a **testovací firma** (bez nich nejde nikoho zkoušet), **Kontrolor**
3. **Datový analytik**, **Knihovník**, **Retro**, **Rešeršista**, **Antikonzultant**
4. Tým **CRO**: Výkonnostní reklama, Měření a atribuce, SEO a obsah, … , pak CRO
5. Tým **COO**, pak COO
6. Tým **CFO**, pak CFO
7. Tým **CPTO**: Systémy a IT, AI a automatizace, Produkt (plná verze, změna majitele 17. 12.), pak CPTO (`docs/navrh-tym-cpto.md`, schváleno 17. 12.)
8. **Oponent**

## Stav rolí (33)

| Role | ID | Mandát | Příručka | Karta | Zkouška | Certifikace |
|---|---|---|---|---|---|---|
| Chief of Staff | `chief-of-staff` | ✅ 0.9 | ✅ 6 kapitol | ✅ | ✅ 0.9 + Kontrolor 0.2, 100/100/100 % | obecná rovina prošla; firemní rovina až na skutečné firmě; namátka majitele |
| Hodnotitel | `hodnotitel` | ✅ 0.1 | ✅ 2 kapitoly | ✅ | kalibrace na majiteli | |
| Kontrolor | `kontrolor` | ✅ 0.2 | ✅ 2 kapitoly | ✅ | ✅ podstrčené chyby, pass^3 | shoda s majitelem se nesbírá |
| Datový analytik | `analytik` | ✅ 0.1 | ✅ 3 kapitoly | ✅ | ✅ 12 otázek nad exporty, pass^3 (92/96/96 %) | obecná rovina prošla |
| Knihovník | `knihovnik` | ✅ 0.1 | ✅ 2 kapitoly | ✅ | ✅ 12 otázek, pass^3 (96/96/100 %) | obecná rovina prošla |
| Retro | `retro` | ✅ 0.1 | ✅ 2 kapitoly | ✅ | ✅ 6 otázek nad 3 vymyšlenými poradami, pass^3 (Fable 100/100/92 %, Opus 92/92/100 %) | obecná rovina prošla |
| Rešeršista | `resersista` | ✅ 0.1 | ✅ 2 kapitoly | ✅ | ✅ 8 otázek nad vymyšlenou platformou, pass^3 (100/94/100 %) + ostrý test na webu | obecná rovina prošla |
| Antikonzultant | `antikonzultant` | ✅ 0.1 | ✅ 2 kapitoly | ✅ | ✅ 10 otázek nad vymyšlenou Pekárnou Kvásek, pass^3 (85/90/85 %) | obecná rovina prošla |
| Výkonnostní reklama | `cro-reklama` | ✅ 0.1 | ✅ 7 kapitol (68 zdrojů: Google, Meta, Sklik, základy marketingu) | ✅ | ✅ 14 otázek nad Čistě s.r.o., pass^3 (89/89/89 %) | obecná rovina prošla |
| Měření a atribuce | `cro-mereni` | ✅ 0.1 | ✅ 4 kapitoly (55 zdrojů: GA4, GTM a souhlas, atribuce, inkrementalita) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| SEO a obsah | `cro-seo` | ✅ 0.1 | ✅ 4 kapitoly (57 zdrojů: základy, obsah a spam, technické SEO, místní SEO a Seznam, AI vyhledávání) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Kreativa a sdělení | `cro-kreativa` | ✅ 0.1 | ✅ 4 kapitoly (47 zdrojů: sdělení a značka, kreativa pro výkon, reklamní právo, AI obsah a pravidla platforem) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (88 %) | obecná rovina prošla (1 běh) |
| Web a konverze | `cro-web` | ✅ 0.1 | ✅ 4 kapitoly (43 zdrojů: formuláře, A/B testy, Core Web Vitals, přístupnost a zákon 424/2023) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Obchod a CRM (sloučené) | `cro-obchod` | ✅ 0.1 | ✅ 4 kapitoly (42 zdrojů: trychtýř a prognóza, nabídka a vyjednávání, data v CRM a GDPR, doručitelnost e-mailů) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| Hlas zákazníka a konkurence | `cro-zakaznik` | ✅ 0.1.1 | ✅ 4 kapitoly (42 zdrojů: rozhovory a JTBD, recenze a NPS, konkurence, GDPR a etika výzkumu) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh + oprava 3 otázek (94 %) | obecná rovina prošla (1 běh) |
| Retence a péče | `cro-retence` | ✅ 0.1 | ✅ 4 kapitoly (40 zdrojů: odchody a kohorty, proč udržet a proč odcházejí, nástup a získání zpět, právo sdělení a zrušení) | ✅ | ✅ 8 otázek nad Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| CRO | `cro` | ✅ 0.1 | ✅ 4 kapitoly (31 zdrojů: trychtýř a jedna páka, rozpočet a mezní cena zákazníka, rozpory a skládání názorů, doporučení majiteli) | ✅ | ✅ 8 otázek nad poradou Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| KPI a anomálie | `coo-kpi` | ✅ 0.1 | ✅ 4 kapitoly (32 zdrojů: výkyv proti šumu, sezónnost a srovnání, hledání příčin, definice metrik a kvalita dat) | ✅ | ✅ 8 otázek nad 12 týdny KPI Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| Procesy a úkoly (sloučené) | `coo-procesy` | ✅ 0.1 | ✅ 4 kapitoly (31 zdrojů: postupy a kontrolní seznamy, úzká místa a tok práce, úkoly a porady, co automatizovat) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| Dodavatelé a partneři | `coo-dodavatele` | ✅ 0.1 (lehčí) | ✅ 3 kapitoly (22 zdrojů: výběr a hodnocení dodavatelů, smlouvy, SLA a závislost, pojištění a škody u zákazníků) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Lidé a nábor | `coo-lide` | ✅ 0.1 | ✅ 4 kapitoly (35 zdrojů: pracovní právo malé firmy, nábor a výběr, nástup, fluktuace a odměny, cizinci a agentury) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| COO | `coo` | ✅ 0.1 | ✅ 2 vlastní kapitoly (18 zdrojů: kapacita a provozní model, sladění provozu s tržbami) + 2 sdílené s CRO | ✅ | ✅ 8 otázek nad poradou Čistě s.r.o., šetrný režim 1 běh (88 %) | obecná rovina prošla (1 běh) |
| Reporting a plán (sloučené) | `cfo-reporting` | ✅ 0.1 | ✅ 4 kapitoly (33 zdrojů: výkazy a účetnictví, manažerská výsledovka, plán a rozpočet, rozbor odchylek) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Cash flow | `cfo-cash` | ✅ 0.1 | ✅ 3 kapitoly (31 zdrojů: výhled hotovosti, pracovní kapitál a pohledávky, financování a krize) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim (81 % → po opravě 94 %) | obecná rovina prošla (1 běh) |
| Unit economics a ceny | `cfo-unit` | ✅ 0.1 | ✅ 4 kapitoly (37 zdrojů: marže a náklady práce, ekonomika rozhodnutí, hodnota zákazníka, cenotvorba) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Daně a povinnosti | `cfo-dane` | ✅ 0.1 | ✅ 3 kapitoly (33 zdrojů: DPH služeb, mzdy a odvody, daň z příjmů a kalendář) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| Právo a smlouvy | `cfo-pravo` | ✅ 0.1 | ✅ 4 kapitoly (22 zdrojů: podmínky pro spotřebitele, smlouvy s firmami, GDPR firmy jako správce, jednatel a s.r.o.) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| CFO | `cfo` | ✅ 0.1 | ✅ 2 kapitoly (24 zdrojů: finanční obraz, alokace peněz) + 2 sdílené s CRO | ✅ | ✅ 8 otázek nad poradou Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| Produkt | `cpto-produkt` | ✅ 0.1 (plná) | ✅ 5 kapitol (74 zdrojů: zjišťování potřeb, priority a roadmapa, zadání, odhady a přejímka, metriky a product-market fit, spuštění a život funkce) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (100 %) | obecná rovina prošla (1 běh) |
| Systémy a IT | `cpto-it` | ✅ 0.1 | ✅ 4 kapitoly (51 zdrojů: nástroje a náklady, přístupy a bezpečnost, integrace a tok dat, náhrada systému) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
| AI a automatizace | `cpto-ai` | ✅ 0.1 | ✅ 3 kapitoly (46 zdrojů: čím a za kolik, kvalita a bezpečnost AI, AI Act pro firmu po Omnibusu) | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (88 %) | obecná rovina prošla (1 běh) |
| CPTO | `cpto` | ✅ 0.1.1 | ✅ 2 vlastní kapitoly (27 zdrojů: technický obraz firmy, technická rozhodnutí) + 2 sdílené s CRO + alokace peněz s CFO | ✅ | ✅ 8 otázek nad poradou Čistě s.r.o., šetrný režim 1 běh (69 % → po opravě výstupu 88 %) | obecná rovina prošla (1 běh) |
| Oponent | `oponent` | ✅ 0.1 (Fable) | ✅ 3 kapitoly (39 zdrojů: předpoklady a rizika, Úspěch, Stopka a vratnost, hodnocení rozhodnutí) + 2 sdílené s CRO | ✅ | ✅ 8 otázek nad podklady Čistě s.r.o., šetrný režim 1 běh (94 %) | obecná rovina prošla (1 běh) |
