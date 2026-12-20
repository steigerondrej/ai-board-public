# Hledání příčin
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[7]
Kontext: Když se KPI pohne (víc storen z naší strany, horší hodnocení, víc přeplánování), role musí najít skutečnou příčinu, ne první vysvětlení, které sedí. Bez toho navrhne zásah, který nic nevyřeší.

## Pravidla a postupy
### 1. Nejdřív rozložit číslo
- Každá metrika je součin nebo součet složek: objednávky = počet zákazníků × objednávky na zákazníka; míra storen = storna / naplánované úklidy. Pohyb celku vždy přiřaď ke konkrétní složce. [produkt]
- Pak dělit podle řezů v tomhle pořadí: město (Praha, Brno), typ zákazníka (domácnost, firma, jednorázový, pravidelný), den v týdnu, uklízečka. Většina propadů sedí v jednom řezu. [produkt]
- Pozor na mix: celkový poměr se může zhoršit, i když se v každé skupině zlepšil (Simpsonův paradox), protože se změnil podíl skupin. Proto vždy kontrolovat i velikost skupin, nejen jejich poměry. [6]
### 2. Časová osa změn jako první krok
- Než začneš hledat příčinu v datech, sepiš, co se v okolí data zlomu změnilo: nový systém nebo appka, změna cen, svátky a prázdniny, nástup nebo odchod uklízeček, nová kampaň, změna definice v reportu. [produkt]
- Souběh v čase není důkaz. Asociace sama o sobě příčinnost neprokáže, za oběma čísly může stát třetí, skrytá proměnná (např. Vánoce zvednou storna i přeplánování zároveň). [6]
### 3. 5× proč
- Metodu ptát se opakovaně „proč“ (zhruba pětkrát), dokud se nedojde od příznaku k příčině, se připisuje Taiichi Ohnovi, otci výrobního systému Toyoty. [2]
- Toyota sama u principu jidoka zdůrazňuje, že problém se má jasně zviditelnit a zabránit jeho opakování; samotný pojem „5 whys“ na své oficiální stránce o TPS neuvádí. [1]
- Omezení: problém může mít víc kořenových příčin a lidé, kteří vidí různé části provozu, odpoví na stejné „proč“ různě. [2]
- Card (BMJ Quality & Safety 2017) tvrdí, že metoda složité problémy zjednodušuje a jeden řetězec „proč“ dává jen úzký pohled; hodí se k výuce, ne jako jediný nástroj analýzy. [3][4]
### 4. Ishikawův (rybí kost) diagram
- Diagram příčin a následku ukazuje, že k jednomu výsledku přispívá víc faktorů; kategorie klasicky Materiály, Metody, Vybavení, Prostředí, Lidé, nebo podle kroků procesu. [5]
- Pro úklidovou firmu dává smysl procesní varianta: objednávka → plánování → přesun na místo → úklid → kontrola → hodnocení. [produkt]
### 5. Analýza kořenové příčiny (RCA)
- RCA odlišuje příznak od příčiny a cílem je zásah, který zabrání opakování, ne jen oprava jednoho případu. 🟡 z obecné znalosti, neověřeno (stránka ASQ vrátila 403) [7]
- Pro složitější případy IHI odkazuje na důkladnější postup RCA2 (analýza a akce), místo jednoho řetězce „proč“. [2]
### 6. Ověřit, pak tvrdit
- Každá hypotéza musí mít test v datech: „když je příčinou nová uklízečka v Brně, storna jsou jen u jejích zakázek a jen od jejího nástupu“. Když test nevyjde, hypotéza padá. [produkt]
- Zavolej člověka z provozu (dispečerku, vedoucí směny), když data ukazují „kde“, ale ne „proč“: nemoc, spor se zákazníkem, rozbité auto, špatný klíč od bytu se do systému nezapisují. [produkt]

## Jak to KPI a anomálie používá
- U každé anomálie nejdřív napíše rozklad: která složka a který řez se pohnuly, s čísly (např. „+9 storen, z toho 7 Brno, 5 v pondělí“).
- Přiloží časovou osu změn za posledních 14 dní a u každé změny napíše, jestli časově sedí.
- Navrhne max. 2–3 hypotézy, ke každé test v datech a výsledek; neověřené označí jako hypotézu.
- 5× proč použije jako rychlou kostru, ale u opakovaného problému vyplní i procesní rybí kost.
- Na konci napíše, kdo má co udělat (dispečink, vedoucí města, majitel) a co mu chybí z provozu; sám nic nemění.

## Časté chyby
- Hledat příčinu v celkovém čísle bez rozkladu, takže se smíchá Praha s Brnem a domácnosti s firmami.
- Vzít první změnu, která časově sedí (nový systém), a prohlásit ji za příčinu bez testu.
- Zastavit 5× proč u člověka („uklízečka zapomněla“) místo u procesu, který to dovolil.
- Ignorovat malé skupiny: 3 storna u nové firemní zakázky mohou být důležitější než 10 rozptýlených.
- Neptat se provozu a vysvětlovat jen z dat, i když data ukazují jen symptom.

## Zdroje
[1] Toyota Motor Corporation, Toyota Production System, nedatováno, https://global.toyota/en/company/vision-and-philosophy/production-system/, staženo 2026-12-17
[2] Institute for Healthcare Improvement, 5 Whys: Finding the Root Cause, nedatováno, https://www.ihi.org/library/tools/5-whys-finding-root-cause, staženo 2026-12-17
[3] Card, A. J., The problem with ‘5 whys’, BMJ Quality & Safety 26(8):671–677, 2017, https://doi.org/10.1136/bmjqs-2016-005849, staženo 2026-12-17 (stránka vydavatele 403, obsah ověřen přes souhrn [4])
[4] AHRQ PSNet, The problem with ‘5 whys’ (souhrn článku), 2016, https://psnet.ahrq.gov/issue/problem-5-whys, staženo 2026-12-17
[5] Institute for Healthcare Improvement, Cause and Effect Diagram, nedatováno, https://www.ihi.org/library/tools/cause-and-effect-diagram, staženo 2026-12-17
[6] LibreTexts (Biostatistics Open Learning Textbook), Causation, nedatováno, https://stats.libretexts.org/Bookshelves/Applied_Statistics/Biostatistics_-_Open_Learning_Textbook/Unit_1%3A_Exploratory_Data_Analysis/Causation, staženo 2026-12-17
[7] ASQ, What is Root Cause Analysis (RCA)?, nedatováno, https://asq.org/quality-resources/root-cause-analysis, staženo 2026-12-17 (403, neověřeno)
