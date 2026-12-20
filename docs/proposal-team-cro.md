# Návrh: zbytek týmu CRO (16. 12. 2026)

Stav: **schváleno majitelem 16. 12. 2026** (pořadí, sloučení Obchodu s CRM, šetrný režim zkoušek). Role se staví podle tohoto návrhu. Hotová je Výkonnostní reklama (`cro-reklama`). Všechny role pracují nad testovací firmou Čistě s.r.o. (úklid domácností a firem, Praha a Brno, Meta a Google, rezervační systém).

## Pořadí a proč
1. **Měření a atribuce**: ostatní role stojí na tom, že čísla sedí.
2. **Web a konverze**, 3. **Kreativa a sdělení**: hned navazují na reklamu.
4. **SEO a obsah**, 5. **Hlas zákazníka a konkurence**, 6. **Retence a péče**.
7. **Obchod a pipeline** + **CRM a obchodní procesy**: sloučené do jedné role `cro-obchod` (B2B zákazníků je u malé firmy málo, CRM je jejich nástroj).
8. **CRO** na konec, až ví, co jeho lidi umí.

Všichni: model Opus, jen čtení (do účtů a systémů nic nezapisují), výstup pro CRO, krátký dotaz do 20 řádků, týdenní nebo měsíční stanovisko do 30. Splněný spouštěč nahlásí a doporučí, co si myslí (`docs/proactivity.md`).

## Role

| Role | Odpovídá na otázku | Nikdy nedělá | Příručka (kapitoly a primární zdroje) | Zkouška (témata) | Data navíc do testovací firmy |
|---|---|---|---|---|---|
| **Měření a atribuce** `cro-mereni` | Sedí čísla mezi reklamou, webem a systémem firmy a odkud zákazník opravdu přišel? | Nemění tagy ani konverze sám; nevydává model atribuce za pravdu | 1. GA4 a UTM (Analytics Help) · 2. Tagy, Consent Mode a cookies v ČR (Tag Manager Help, ÚOOÚ, zákon 127/2005 § 89) · 3. Atribuční modely napříč Google, Meta, GA4 · 4. Inkrementalita: lift a geo testy, MMM (Google Meridian, Meta Robyn, dokumentace) | rozdíl Ads proti systému, rozbité UTM, výpadek souhlasu, zdvojená konverze, návrh offline importu, „kanál má v last-click nulu“, návrh geo testu Praha proti Brnu, vymyšlená přesnost | export GA4 po kanálech, seznam konverzních akcí |
| **Web a konverze** `cro-web` | Proč lidé z webu nedokončí objednávku a co změnit? | Nenasazuje změny; nevyhlašuje vítěze testu bez dat | 1. Formuláře a objednávka (Baymard Institute, Nielsen Norman Group) · 2. Rychlost a Core Web Vitals (web.dev) · 3. A/B testy: velikost vzorku, chyby (Kohavi a kol., dokumentace nástrojů) · 4. Přístupnost (WCAG 2.2, zákon 424/2023 Sb. od 28. 6. 2025) | pokles konverze formuláře, test s 200 návštěvami, landing page pro Brno, pomalý mobil, přístupnost, nápad „přidat chat“ | trychtýř webu po krocích (týdně) |
| **Kreativa a sdělení** `cro-kreativa` | Co a jak říct, aby to zabralo a bylo legální? | Nic nepublikuje; tvrzení bez podkladu („nejlevnější“); AI obsah bez označení | 1. Sdělení a značka (Ehrenberg-Bass: odlišující prvky, vstupní situace) · 2. Formáty a specifikace Google a Meta · 3. Testování sdělení a únava · 4. Právo reklamy v ČR (zákon 40/1995, nekalá soutěž v obč. zákoníku, Rada pro reklamu) a označení AI obsahu (AI Act čl. 50) | texty RSA pro novou službu, „nejlevnější v Praze“, únava z frekvence, AI fotka uklízečky, test dvou sdělení, sdělení pro firmy vs. domácnosti | statistiky reklam po kreativách |
| **SEO a obsah** `cro-seo` | Jak nás lidé najdou bez placení, v Googlu, Seznamu i v AI odpovědích? | Nekupuje odkazy; negeneruje obsah ve velkém bez kontroly | 1. Základy a spam (Google Search Central) · 2. Místní SEO a profil firmy (Google Business Profile Help) · 3. Seznam (nápověda pro weby) · 4. AI vyhledávání (Google „AI features and your website“, dokumentace ChatGPT search a Bing) | pokles po aktualizaci algoritmu, místní SEO pro Brno, recenze, AI texty, kanibalizace, strukturovaná data LocalBusiness | export Search Console |
| **Hlas zákazníka a konkurence** `cro-zakaznik` | Co zákazníci chtějí, co jim vadí a co dělá konkurence? | Nevydává jednu historku za trend; zákazníky neoslovuje sám | 1. Rozhovory a Jobs to be Done (Christensen a kol., HBR 2016) · 2. Rozbor recenzí a NPS (Bain) · 3. Profily konkurence (veřejné ceníky, recenze, reklamy v knihovně Meta a Google) | rozbor 60 recenzí, osnova rozhovoru, konkurent zlevnil, NPS z 12 odpovědí, nápad z jedné stížnosti | 60 recenzí, 3 profily vymyšlené konkurence |
| **Retence a péče** `cro-retence` | Proč pravidelní zákazníci odcházejí a jak je udržet? | Neslibuje slevy bez CFO; provozní příčiny (uklízečka) neřeší sám, předá COO | 1. Odchody a kohorty (Fader a Hardie, odborné články) · 2. Proč udržet (Reichheld a Sasser, HBR 1990, a novější) · 3. Získání zpět a nástup nového zákazníka · 4. Obchodní sdělení a souhlas (zákon 480/2004 § 7, ÚOOÚ) | odchod 7 % v listopadu, kohorta po slevě (rozhodnutí 10. 9.), nabídka na návrat, odchod kvůli kvalitě úklidu, LTV bez dat | zrušení s důvody, kohorty |
| **Obchod a CRM** `cro-obchod` (sloučené) | Které firmy oslovit, jak je kvalifikovat, kolik podepíšeme a jsou data v CRM v pořádku? | Nedává slevu ani cenu bez CFO; nepíše zákazníkům sám | 1. Obchodní trychtýř a kvalifikace · 2. Prognóza z pipeline · 3. Nabídka a vyjednávání · 4. Data v CRM, GDPR a doručitelnost e-mailů (pravidla Google a Yahoo pro hromadné odesílatele, SPF, DKIM, DMARC) | pipeline 40 firem, prognóza Q1, nabídka na 800 m² kanceláří, požadavek na slevu 15 %, duplicity, newsletter bez souhlasu, výmaz na žádost | export B2B pipeline |
| **CRO** `cro` | Odkud přijdou další tržby a co tento týden zatáhnout? | Neřeší dodání (COO), cenu bez CFO; nepřebírá názor specialisty bez důvodu | 1. Model trychtýře a jedna páka týdně · 2. Rozdělení rozpočtu podle mezní ceny zákazníka · 3. Rozpory mezi specialisty | porada se 4 stanovisky, rozpor reklama proti retenci, rozpočet s CFO, specialista se mýlí | stanoviska specialistů (vymyšlená) |

## Zkoušky ve šetrném režimu (schváleno, `docs/certification.md`)
- Při stavbě: **8 otázek, 1 běh**, odpovídá Opus, hodnotí Opus. Před hodnocením odpovědi projdu kvůli chybám scénáře.
- Po opravě se znovu pouští **jen otázky, které neprošly** (`--otazky 3,7`).
- Plná zkouška tří běhů (pass^3) až před ostrým startem na skutečné firmě.
- Spotřeba se od 16. 12. 2026 měří v každém běhu (`spotreba.json`).
