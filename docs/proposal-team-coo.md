# Návrh: tým COO (17. 12. 2026)

Stav: **schváleno majitelem 17. 12. 2026** (pořadí, sloučení Procesů s Týmem a úkoly, lehčí Dodavatelé, doplnění modulů ve `company.md`). Stejný postup jako u CRO (`docs/proposal-team-cro.md`): role po jedné, příručka z primárních zdrojů, šetrná zkouška (8 otázek, 1 běh) nad testovací firmou Čistě s.r.o.

## Pořadí a proč
1. **KPI a anomálie** (`coo-kpi`): ostatní role stojí na tom, že se výkyv pozná a rozliší od šumu.
2. **Lidé a nábor** (`coo-lide`): v testovací firmě je největší provozní problém Brno (odešly 2 ze 7 stálých uklízeček, odchod zákazníků 14 %), a jde o pracovní právo s vysokým rizikem (DPP, cizinci, sledování zaměstnanců).
3. **Procesy a úkoly** (`coo-procesy`): **návrh sloučit** Procesy s Týmem a úkoly. V malé firmě řeší postupy a úkoly stejní lidé a agenda porad je výstup obojího. Stejná logika jako sloučení Obchodu s CRM.
4. **Dodavatelé a partneři** (`coo-dodavatele`): **lehčí verze** (3 kapitoly). Malá firma má málo dodavatelů, ale pár kritických (rezervační systém, pojištění, prostředky).
5. **COO** na konec.

Všichni: model Opus, jen čtení, výstup pro COO, krátký dotaz do 20 řádků (jen na položenou otázku), stanovisko do 30. Splněný spouštěč nahlásí a doporučí, co si myslí.

## Role

| Role | Odpovídá na otázku | Nikdy nedělá | Příručka (kapitoly a primární zdroje) | Zkouška (témata) | Data navíc do testovací firmy |
|---|---|---|---|---|---|
| **KPI a anomálie** `coo-kpi` | Co se v provozu pohnulo, je to skutečný výkyv a proč? | Nevyhlásí trend z jednoho dne; nemění definice metrik bez analytika | 1. Výkyv proti šumu: regulační diagramy (NIST Engineering Statistics Handbook, Wheeler) · 2. Sezónnost a srovnání (rok proti roku, dny v týdnu) · 3. Hledání příčin: rozklad metriky, 5× proč, Ishikawa (Toyota, ASQ) · 4. Definice metrik a kvalita dat | storna 1,8 → 3,4 % (trend, ne šum), hodnocení pod 4,5 jeden den, leden proti prosinci, výkyv v jednom městě, špatně definovaná metrika, falešný poplach | denní KPI za 12 týdnů po městech |
| **Lidé a nábor** `coo-lide` | Máme dost správných lidí, proč odcházejí a koho nabrat? | Nedává odměny ani nenabírá bez CFO a majitele; neposuzuje smlouvy za právníka (`cfo-pravo`) | 1. Pracovní právo malé firmy: HPP, DPP, DPČ a jejich limity 2026, evidence DPP, minimální mzda, pracovní doba, sledování zaměstnanců (zákoník práce § 316) · 2. Nábor a výběr: strukturovaný pohovor (metaanalýzy Schmidt a Hunter 1998, Sackett a kol. 2022) · 3. Nástup, fluktuace a její náklady, rozhovory při odchodu · 4. Cizinci a agentury práce (zaměstnanecká karta, dočasná ochrana, MPSV) | DPP nad limit hodin, GPS sledování, nábor 3 lidí podle odhadu, odchod stálých uklízeček v Brně, pohovor „podle pocitu“, brigádnice bez povolení k práci, bonus bez CFO | docházka a směny, odchody zaměstnanců s důvody |
| **Procesy a úkoly** `coo-procesy` (sloučené) | Kde se práce zasekává, jaký postup chybí a kdo co do kdy udělá? | Nic sám nezavádí ani neautomatizuje (jak a za kolik je CPTO); neúkoluje lidi bez vedoucí | 1. Postupy a kontrolní seznamy (SOP; evidence k checklistům, WHO a Gawande) · 2. Úzká místa a tok práce (Lean, Littleův zákon) · 3. Úkoly, odpovědnost a porady (RACI, přetížení, agenda s výstupem) · 4. Co automatizovat a jak to spočítat (předání CPTO) | storna kvůli přeplánování, nástup nové uklízečky bez postupu, úkol visí 3 týdny, porada bez rozhodnutí, „zautomatizujme všechno“, přetížená vedoucí provozu | úkoly z nástroje (ClickUp) a log přeplánování |
| **Dodavatelé a partneři** `coo-dodavatele` (lehčí) | Jsou kritičtí dodavatelé spolehliví, za dobrou cenu a máme plán B? | Nepodepisuje ani nevypovídá smlouvy; právní posouzení je `cfo-pravo` | 1. Výběr a hodnocení: celkové náklady, matice kritičnosti (Kraljic, HBR 1983) · 2. Smlouvy, SLA a závislost na jednom dodavateli · 3. Pojištění odpovědnosti a škody u zákazníka (občanský zákoník § 2913 a dál) | rezervační systém zdraží o 40 %, výpadek systému a SLA, rozbitá váza a pojistka, levnější prostředky, jediný dodavatel | seznam dodavatelů se smlouvami a incidenty |
| **COO** `coo` | Co se v provozu pohnulo, proč a kdo s tím co udělá? | Neřeší akvizici ani obchod (CRO), peníze bez CFO; nepřebírá názor specialisty bez kontroly | 1. Provozní model a kapacita (kapacita jako omezení tržeb) · 2. Jedna provozní páka týdně · 3. Rozpory mezi specialisty a s CRO (navazuje na příručku CRO) | porada se 4 stanovisky, CRO chce nábor podle 12 firem, plán stabilizace Brna s CFO, specialista se mýlí | stanoviska specialistů (vymyšlená) |

## Odhad nákladů
Podle dosavadních rolí asi **1,1–1,7 mil. tokenů na roli** (rešerše 0,3 mil., zkouška 0,8–1,1 mil.), celkem tedy zhruba **6–8 mil.** za tým.

## Úprava testovací firmy, nezávisle na návrhu
CRO při zkoušce zjistil, že v `company.md` nejsou mezi zapnutými specialisty CRO Kreativa, SEO, Měření a Hlas zákazníka. Navrhuji je doplnit; u COO zapnout podle tohoto návrhu (kpi, lide, procesy, dodavatele).

## K rozhodnutí
1. Pořadí (KPI, Lidé, Procesy a úkoly, Dodavatelé, COO).
2. Sloučit Procesy s Týmem a úkoly.
3. Dodavatelé v lehčí verzi.
4. Doplnit zapnuté specialisty v `company.md`.
