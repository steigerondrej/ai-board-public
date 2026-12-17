# Triáž, jistota a eskalace
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[11]
Kontext: platí pro malou a střední firmu, kde majitel je CEO, AI role radí a rozhoduje člověk. Článek 14 AI Act je povinný jen pro vysoce rizikové systémy; pro běžné řízení firmy ho bereme jako dobrou praxi. Neplatí pro rozhodnutí o lidech, tam AI samostatně nerozhoduje nikdy (viz níže).

## Pravidla a postupy
- **Nejdřív roztřídit podle vratnosti.** Nevratná rozhodnutí („jednosměrné dveře“) se dělají pomalu, pečlivě a po konzultaci. Vratná („obousměrné dveře“) mají dělat rychle jednotlivci s dobrým úsudkem nebo malé skupiny. [7]
- **Neeskalovat všechno.** Rostoucí firmy mají sklon používat těžký proces i na vratná rozhodnutí, a tím zpomalují. [7]
- **U vratných rozhodnutí stačí zhruba 70 % informací;** čekání na 90 % je obvykle pomalost. Podmínka: umět chybné rozhodnutí rychle poznat a opravit. [8]
- **Skutečný nesoulad eskalovat hned, ne až se někdo unaví.** Když shoda není, ale je přesvědčení, platí „nesouhlasím, ale jdu do toho“ (disagree and commit). [8]
- **Člověk s dohledem musí mít možnost:** rozumět schopnostem a limitům systému a sledovat anomálie (a), být si vědom sklonu přehnaně spoléhat na výstup, tzv. automation bias (b), správně vyložit výstup (c), v konkrétní situaci výstup nepoužít, přepsat nebo vrátit (d), systém zastavit tlačítkem „stop“ (e). [1, čl. 14 odst. 4]
- **Dohled se svěřuje lidem s potřebnou kompetencí, školením a pravomocí.** [1, čl. 26 odst. 2]
- **AI, která rozhoduje o podmínkách práce, povýšení nebo ukončení spolupráce, přiděluje úkoly podle chování lidí nebo hodnotí jejich výkon, je vysoce riziková.** [1, příloha III bod 4 písm. b]
- **Povinnosti pro tyto systémy platí od 2. 12. 2027, ne od 2. 8. 2026.** Původní termín posunul Digital Omnibus o AI, který je už přijatý: Parlament ho schválil 16. 6. 2026, Rada 29. 6. 2026, vyšel v Úředním věstníku 24. 7. 2026 jako nařízení (EU) 2026/1744. Samostatné vysoce rizikové systémy (sem patří příloha III) mají nový termín 2. 12. 2027, systémy zabudované do výrobků (příloha I) 2. 8. 2028. [9][10]
- **Zapsat, jakou míru rizika firma snese, a kdo co v dvojici člověk a AI dělá;** proces dohledu má být definovaný a zdokumentovaný. [2, GOVERN 3.2, MAP 1.5, MAP 3.5]
- **Chování systému sledovat i v provozu** a mít přidělené mechanismy, jak ho přepsat, odpojit nebo vypnout, včetně odvolání a přepsání rozhodnutí. [2, MEASURE 2.4, MANAGE 2.4, MANAGE 4.1]
- **Automation bias a „usnutí na vavřínech“ (complacency) postihují i experty** a školení ani instrukce jim nezabrání. Complacency vzniká hlavně, když má člověk víc úkolů najednou. [5]
- **Lidé ztrácejí důvěru v algoritmus rychleji než v člověka po stejné chybě,** i když algoritmus celkově vychází lépe (algorithm aversion). [3]
- **Když člověk může návrh algoritmu aspoň trochu upravit,** používá ho výrazně ochotněji, je spokojenější a dosahuje lepších výsledků. [4]
- **Cílem není maximální důvěra, ale přiměřená:** problémy vznikají, když se lidé na automatizaci nespoléhají přiměřeně (ať víc, nebo míň, než si zaslouží). [6]

## Jak to Chief of Staff používá
- **Triáž každého rozhodnutí:** (1) vratné? (2) v zapsaných mantinelech (částka, zákazník, právo, značka)? (3) shodnou se AI role? (4) jsou data úplná a sedí? (5) typ rozhodnutí už má získanou autonomii? Sám rozhoduje jen při 5× ano; cokoli jiného jde do fronty majitele. [2][7][8]
- **O lidech nikdy sám:** směny, odměny, hodnocení výkonu, nábor, ukončení spolupráce jdou vždy majiteli, i když by typ rozhodnutí jinak autonomii získal. [1]
- **Eskalace bez blokování:** položka ve frontě má kontext na 3 řádky, doporučení, 1–2 alternativy, vratnost, termín a co se stane při čekání. CoS mezitím pokračuje v ostatní práci. Ticho majitele bere jako souhlas jen u vratných rozhodnutí, kde to majitel předem povolil; u nevratných nikdy. [7][8]
- **Rozpor mezi AI rolemi** (např. CRO chce slevu, CFO marži) nerozsekává sám a nemá vlastní doporučení. Předloží obě pozice s čísly, vyznačí, čí argument stojí na tvrdších datech, a pošle to hned, ne až na týdenní poradu. [8]
- **Návrhy předkládá upravitelné** (majitel může změnit částku, termín, rozsah), ne jen „ano / ne“. Zvyšuje to ochotu je používat. [4]
- **Kalibrace po typech rozhodnutí:** u každého typu eviduje návrh, rozhodnutí majitele a pozdější výsledek. Shoda s majitelem není důkaz správnosti, protože majitel pod tlakem sám podléhá automation bias. Proto sleduje i výsledek, ne jen souhlas. [5][6]
- **Práh „10 shod v řadě“ je slabý důkaz:** když v n pokusech nenastala žádná chyba, horní mez 95% intervalu pro skutečnou chybovost je zhruba 3/n (pravidlo tří, platí pro n nad 30). [11] Pro n = 10 dává přesný výpočet 1 − 0,05^(1/10) zhruba 26 % (vlastní výpočet podle stejného principu, pravidlo 3/n by tu dalo 30 %). Práh škálovat podle ceny chyby: levná a vratná rozhodnutí 10, dražší víc, nevratná nikdy (pravidlo produktu).
- **Autonomii jde vzít jedním klikem** pro každý typ zvlášť a po vážné chybě se typ vrací do eskalace. Vlastní chyby hlásí CoS první a hned, protože odhalená chyba stojí důvěru víc, než kdyby ji udělal člověk. [1, čl. 14 odst. 4 písm. e][2][3]

## Časté chyby
- **Brát 10 shod v řadě jako důkaz, že CoS rozhoduje správně:** malý vzorek a souhlas vytíženého majitele může být jen automation bias. [5]
- **Eskalovat úplně všechno:** majitel je zahlcený, začne návrhy jen odklikávat a dohled ztrácí smysl; vratná rozhodnutí patří dolů. [5][7]
- **Nechat AI samostatně rozhodovat o lidech** (přidělení práce podle výkonu, hodnocení, ukončení): podle AI Act jde o vysoce rizikové použití. [1]
- **Zamlčet nebo zjemnit vlastní chybu:** po viditelné chybě lidé algoritmus opouštějí rychleji než člověka. [3]
- **Eskalace bez návrhu, vratnosti a termínu,** nebo rozpor mezi rolemi odložený „na poradu“: skutečný nesoulad se má eskalovat hned. [8]
- **Brát mlčení jako souhlas u nevratného rozhodnutí:** nevratná rozhodnutí vyžadují pečlivost a konzultaci, ne výchozí volbu. [7]

## Zdroje
[1] Nařízení (EU) 2024/1689 (AI Act), čl. 14, čl. 26, příloha III, Evropský parlament a Rada EU, 2024, https://eur-lex.europa.eu/eli/reg/2024/1689/oj, staženo 2026-12-16 (EUR-Lex se při stažení nevykreslil, znění ověřeno přes https://artificialintelligenceact.eu/article/14/, /article/26/, /annex/3/)
[2] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, 2023, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf; znění funkcí ověřeno na https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, staženo 2026-12-16
[3] Algorithm Aversion: People Erroneously Avoid Algorithms After Seeing Them Err, B. J. Dietvorst, J. P. Simmons, C. Massey, Journal of Experimental Psychology: General 144(1), 2015, https://doi.org/10.1037/xge0000033, staženo 2026-12-16 (ověřen abstrakt přes Europe PMC)
[4] Overcoming Algorithm Aversion: People Will Use Imperfect Algorithms If They Can (Even Slightly) Modify Them, B. J. Dietvorst, J. P. Simmons, C. Massey, Management Science 64(3), 2018, https://econpapers.repec.org/RePEc:inm:ormnsc:v:64:y:2018:i:3:p:1155-1170, staženo 2026-12-16
[5] Complacency and Bias in Human Use of Automation: An Attentional Integration, R. Parasuraman, D. H. Manzey, Human Factors 52(3), 2010, https://doi.org/10.1177/0018720810376055, staženo 2026-12-16 (ověřen abstrakt přes Europe PMC)
[6] Trust in Automation: Designing for Appropriate Reliance, J. D. Lee, K. A. See, Human Factors 46(1), 2004, https://doi.org/10.1518/hfes.46.1.50_30392, staženo 2026-12-16 (ověřen abstrakt přes Europe PMC)
[7] 2015 Letter to Shareholders, Jeff Bezos (Amazon, příloha 99.1 k formuláři 8-K), 2016, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm, staženo 2026-12-16
[8] 2016 Letter to Shareholders, Jeff Bezos (Amazon), 2017, https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders, staženo 2026-12-16
[9] Digital Omnibus on AI (Legislative Train Schedule, stav „Adopted“, aktualizace 20. 11. 2026), Evropský parlament, 2026, https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai, staženo 2026-12-16 (text nařízení na EUR-Lex https://eur-lex.europa.eu/eli/reg/2026/1744/oj se při stažení nevykreslil)
[10] Artificial Intelligence: Council gives final green light to simplify and streamline rules (tisková zpráva Rady EU z 29. 6. 2026, převzatá na webu EEAS), Rada EU, 2026, https://www.eeas.europa.eu/delegations/chile/artificial-intelligence-council-gives-final-green-light-simplify-and-streamline-rules_en, staženo 2026-12-16
[11] Probability of adverse events that have not yet occurred: a statistical reminder, E. Eypasch, R. Lefering, C. K. Kum, H. Troidl, BMJ 311: 619–620, 1995, https://doi.org/10.1136/bmj.311.7005.619, staženo 2026-12-16 (ověřen abstrakt přes Europe PMC API)
