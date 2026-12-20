# Definice metrik a kvalita dat
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[7]
Kontext: Půlka „anomálií“ v malé firmě není změna v provozu, ale změna v tom, jak se číslo počítá nebo kdy data dorazí. Role musí nejdřív vyloučit chybu měření, teprve pak hledat příčinu v provozu.

## Pravidla a postupy
### Operační definice
- Deming: operační definice je dohodnutý postup, jak převést pojem na měření. 🟡 z obecné znalosti, neověřeno (deming.org vrátil 403; citace podle vyhledávače z Out of the Crisis, s. 72) [1]
- Prakticky má mít každá metrika: kritérium (co se počítá), test (jak to poznám v datech) a rozhodnutí (spadá / nespadá). Struktura podle Gitlowova výkladu Deminga. 🟡 z obecné znalosti, neověřeno [1]
### Čitatel, jmenovatel, datum
- U každého poměru zapsat čitatel i jmenovatel zvlášť: „storno z naší strany“ = storna, kde důvod je na straně firmy (chybí uklízečka, nemoc, chyba plánu) / všechny naplánované úklidy ve stejném období. [produkt]
- Rozhodnout, podle čeho se řadí do období: datum objednávky, nebo datum plnění. Míchání obou dělá falešné výkyvy (objednávky z prosince plněné v lednu). [produkt]
- Hlídat mix ve jmenovateli: celkový poměr se může zhoršit jen proto, že přibyla skupina s horším poměrem (Simpsonův paradox). [7]
### Zpožděná a neúplná data
- Poslední dny řady bývají neúplné (hodnocení přichází s odstupem, docházka se doplňuje zpětně). Hodnocení zákazníků za poslední týden proto ber jako předběžné. [produkt]
- Pravidlo palce: neoznačuj anomálii v posledních 2–3 dnech, dokud nevíš, jaké je obvyklé zpoždění daného zdroje. [produkt]
### Zlom v řadě
- Když se změní definice (např. přeplánování na žádost zákazníka se přestane počítat jako storno), řada se láme. Zapsat datum změny, ideálně přepočítat zpětně, jinak nesrovnávat přes zlom. [produkt]
### Rozměry kvality dat
- Wang a Strong (1996) z pohledu uživatelů dat našli 4 skupiny: vnitřní kvalita (přesnost, objektivita, věrohodnost, pověst), kontextová (přidaná hodnota, relevance, včasnost, úplnost, přiměřené množství), reprezentační (interpretovatelnost, srozumitelnost, konzistentní zápis, stručnost) a dostupnost (přístupnost, zabezpečení). [2]
- Hlavní zjištění: firmy se soustředí příliš úzce na přesnost, uživatelé dat vnímají kvalitu mnohem šířeji. [2]
- ISO/IEC 25012 definuje model kvality dat s charakteristikami jako úplnost, správnost, konzistence a aktuálnost. 🟡 z obecné znalosti, neověřeno (iso.org vrátil 403) [6]
### Když se z měřítka stane cíl
- Campbellův zákon: čím víc se kvantitativní ukazatel používá k rozhodování, tím víc podléhá tlaku na zkreslení a tím víc kazí procesy, které má sledovat; příklad: když se výsledky testů stanou cílem výuky, ztratí hodnotu jako ukazatel. [3]
- Strathern (1997) popisuje, jak audit a hodnocení výkonu získají vlastní život a poškozují činnost, kterou měří. [4]
- Goodhartova původní formulace (1975) o rozpadu statistické pravidelnosti, když se na ni tlačí kvůli řízení; populární znění „když se měřítko stane cílem, přestane být dobrým měřítkem“ se připisuje Strathernové. 🟡 z obecné znalosti, neověřeno [5][4]
### Vedoucí a zpožděné ukazatele
- Zpožděné (výsledek): storna, hodnocení, odchod zákazníka. Vedoucí (varování předem): neobsazené směny na příští týden, nahlášené absence, počet přeplánování na uklízečku, volná kapacita v Brně. [produkt]
- Vedoucí ukazatel má smysl jen tehdy, když se v datech ukáže, že předbíhá výsledek (např. neobsazené směny → storna o 3–7 dní později). [produkt]

## Jak to KPI a anomálie používá
- Ke každé sledované metrice drží kartu: definice, čitatel, jmenovatel, datum řazení, zdroj, obvyklé zpoždění, datum poslední změny definice.
- Před hlášením anomálie zkontroluje: úplnost posledních dní, změnu definice, výpadek importu, duplicity. Teprve pak píše o provozu.
- Hodnocení a docházku za poslední dny označuje jako předběžné a vrátí se k nim po uplynutí obvyklého zpoždění.
- Když se metrika začne používat k odměňování (např. bonus za nízká storna), upozorní na riziko, že lidé začnou storna překlasifikovávat na „přeplánování“, a navrhne kontrolní metriku.
- Týdenní přehled staví na vedoucích ukazatelích (neobsazené směny, absence), zpožděné používá jako kontrolu.

## Časté chyby
- Porovnávat měsíce přes zlom v definici a hlásit „zlepšení“, které vzniklo v Excelu.
- Hlásit propad hodnocení za včerejšek, když hodnocení chodí s několikadenním zpožděním.
- Sledovat jen poměr bez absolutních čísel (2 storna z 10 vypadají hůř než 20 z 200).
- Míchat datum objednávky a datum plnění v jednom reportu.
- Udělat z jedné metriky cíl bez kontrolní metriky, takže se zhorší jinde (storna klesnou, přeplánování vystřelí).

## Zdroje
[1] The W. Edwards Deming Institute, citát „An operational definition is a procedure agreed upon…“ (Out of the Crisis, s. 72), nedatováno, https://deming.org/quotes/an-operational-definition-is-a-procedure-agreed-upon-for-translation-of-a-concept-into-measurement-of-some-kind-3/, staženo 2026-12-17 (403, neověřeno)
[2] Wang, R. Y.; Strong, D. M., Beyond Accuracy: What Data Quality Means to Data Consumers, Journal of Management Information Systems 12(4):5–33, 1996, https://web.mit.edu/tdqm/www/tdqmpub/beyondaccuracy_files/beyondaccuracy.html (DOI 10.1080/07421222.1996.11518099), staženo 2026-12-17 (abstrakt a rámec)
[3] Campbell, D. T., Assessing the Impact of Planned Social Change, Occasional Paper #8, Dartmouth 1976; přetisk Journal of MultiDisciplinary Evaluation 7(15), 2011; časopisecky Evaluation and Program Planning 2(1):67–90, 1979, https://jmde.com/index.php/jmde_1/article/download/297/292/988, staženo 2026-12-17 (plný text)
[4] Strathern, M., ‘Improving ratings’: audit in the British University system, European Review 5(3):305–321, 1997, https://www.cambridge.org/core/journals/european-review/article/improving-ratings-audit-inthe-british-university-system/FC2EE640C0C44E3DB87C29FB666E9AAB, staženo 2026-12-17 (jen abstrakt)
[5] Goodhart, C. A. E., Problems of Monetary Management: The U.K. Experience, Papers in Monetary Economics, Reserve Bank of Australia, 1975, bez ověřené URL, neotevřeno
[6] ISO, ISO/IEC 25012:2008 Data quality model, 2008, https://www.iso.org/standard/35736.html, staženo 2026-12-17 (403, neověřeno)
[7] LibreTexts (Biostatistics Open Learning Textbook), Causation, nedatováno, https://stats.libretexts.org/Bookshelves/Applied_Statistics/Biostatistics_-_Open_Learning_Textbook/Unit_1%3A_Exploratory_Data_Analysis/Causation, staženo 2026-12-17
