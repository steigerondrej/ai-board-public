# Metriky produktu a product-market fit
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[14]
Kontext: Jak poznat, že funkce, aplikace nebo digitální služba funguje: používají ji ti, pro které vznikla, vracejí se k ní a dá se doložit, že něco změnila. Platí pro malou servisní firmu s vlastním systémem pro zákazníky nebo zaměstnance (desítky až stovky uživatelů) i pro firmu, která software prodává (B2B SaaS, tisíce uživatelů); kde se rada liší, je to napsané. Product-market fit (PMF) se týká hlavně produktu, který se prodává na trhu; u interního systému se ptáme jen na adopci a dopad. KPI provozu (zakázky, storna, výkyvy) má `coo-kpi`, měření reklamy a atribuci `cro-mereni`, kohorty a odchody zákazníků `roles/cro-retence/knowledge/departures-and-cohorts.md`, A/B testy `roles/cro-web/knowledge/ab-tests.md`, inkrementalitu `roles/cro-mereni/knowledge/incrementality.md`. Tady je jen to, co je produktové navíc.

## Pravidla a postupy
### Co měří Produkt a co ne
- Metrika produktu odpovídá na otázku „používají lidé tuhle věc a pomáhá jim?“: podíl cílových uživatelů, kteří funkci použili, opakované použití, retence, úspěšnost úkolu [4]. Počet zakázek, tržby a výkyvy po městech jsou KPI provozu (`coo-kpi`), proklik a cena za registraci jsou metriky reklamy (`cro-mereni`) [produkt].
- Každá funkce má před spuštěním zapsaný cíl, signál a metriku a k nim Úspěch (číslo a termín) a Stopku (číslo, při kterém ji vrátíme nebo zrušíme) [4] [produkt]. Bez toho se po spuštění hledá číslo, které „vyšlo“.
- Začít od toho, proč služba existuje, vybrat 3–4 hlavní ukazatele na otázku „funguje to?“, změřit výchozí stav (baseline) před změnou a sledovat průběžně, ne jednorázově [11].
### Marnivé a akční metriky
- Marnivá metrika (vanity metric) dobře vypadá, ale neříká, co dělat: celkové návštěvy, celkem odeslané zprávy, počet stažení [5]. Akční metrika vede k rozhodnutí, typicky rozdíl mezi skupinou s funkcí a bez ní [5].
- Lepší je číslo na zákazníka nebo segment než souhrn, protože souhrn schová trend; za metrikou mají být dohledatelní konkrétní lidé [5].
- Dobrá metrika je podíl nebo poměr, ne kumulativní součet, dá se srovnat v čase a mezi skupinami, je jednoduchá na zapamatování, a když jde o pokus, předem se ví, co se podle výsledku udělá [6].
- Hrubé počty rostou s počtem uživatelů samy; normalizovat na podíl nebo průměr na uživatele [4]. Počet týdně aktivních uživatelů může teoreticky růst, i když se každý týden vymění všichni [4].
- Nárůst zobrazení funkce může znamenat oblibu, nebo že se v ní lidé ztrácejí [4].
### HEART: cíle → signály → metriky
- HEART (Google, 2010) je pět kategorií: spokojenost (Happiness), zapojení (Engagement), adopce (Adoption), retence (Retention), úspěšnost úkolu (Task success: čas, podíl dokončených úkolů, chybovost) [4].
- Nemusí se použít všechny; rámec slouží k tomu, aby se o každé kategorii rozhodlo vědomě. Zapojení nemá smysl u nástroje, který lidé používat musí (interní systém, práce); tam spíš úspěšnost úkolu a spokojenost [4]. To je typický případ malé servisní firmy [produkt].
- Postup: cíl (co má uživatel zvládnout) → signál (jaké chování nebo postoj ukáže úspěch či selhání) → metrika (číslo do přehledu) [4]. Signál má být citlivý a specifický: hýbat se jen při lepší či horší zkušenosti, ne z jiných důvodů; selhání se často pozná snáz (opuštění úkolu, „zpět“) [4].
- Cíl funkce může být jiný než cíl celého produktu [4].
### Adopce, aktivace, opakované použití, retence
- Adopce funkce = kolik z těch, pro které je určená, ji použilo aspoň jednou za dané období; co je „použití“, se definuje předem (např. dokončený klíčový úkol, ne otevření obrazovky) [4] [produkt].
- Audit funkcí: každou funkci zanést do grafu podíl zákazníků, kteří ji používají × jak často; vpravo nahoře je jádro produktu, vlevo dole slabá místa; administrativní funkce (reset hesla) se nehodnotí [13]. Pro slabou funkci jsou čtyři cesty: zrušit, zvýšit adopci, zvýšit frekvenci, cíleně zlepšit [13].
- Aktivace = první skutečná hodnota (první dokončená objednávka v aplikaci, první naplánovaná směna); aktivní uživatel se počítá podle klíčové akce, ne podle otevření aplikace, a okno podle přirozené frekvence (denně u chatu, čtvrtletně u cestování) [8].
- Retence = kolik uživatelů z jednoho období je aktivních i v pozdějším; období se volí podle produktu (týden, měsíc, 90 dní). Adopce a retence jsou nejužitečnější u nových funkcí a přestaveb [4].
- Retence po kohortách podle data prvního použití, ne celkem: celková retence je vážený průměr kohort a velké kohorty ji přehluší [8]. Výpočet kohort a odchodů je v `departures-and-cohorts.md`.
### North star metrika
- Jedna metrika, která vyjadřuje hodnotu, kterou produkt dává zákazníkům (North Star Playbook, Amplitude, spoluautor John Cutler) [7].
- Má být výsledkem několika vstupních metrik, které tým přímo ovlivní; tržby jsou špatná north star, protože se zpožďují 🟡 z obecné znalosti, neověřeno (hlavní text playbooku se nepodařilo otevřít).
- Malá servisní firma s jedním interním systémem north star nepotřebuje, stačí 3–4 ukazatele [11] [produkt]. U SaaS pomáhá sladit tým, ale nesmí nahradit kontrolu marnivosti: „počet registrovaných účtů“ není north star [5] [produkt].
### Product-market fit
- Definice: být na dobrém trhu s produktem, který ho umí uspokojit [1]. Když PMF není: zákazníci nemají z produktu hodnotu, nešíří se doporučením, používání neroste rychle, prodej trvá dlouho a obchody se neuzavírají [1].
- Test Seana Ellise: „Jak byste se cítili, kdybyste produkt už nemohli používat?“ Velmi zklamaný / trochu / vůbec. Nad 40 % „velmi zklamaných“ Ellis považuje PMF za nalezený [2].
- Původ 40 %: Ellisova zkušenost se zhruba 150 firmami (rozhovor 2009) [2], resp. „téměř 100 startupů“ (podle Vohry 2018) [3]. Není to recenzovaná studie, sám Ellis říká, že hranice může být jinde [2]. Jde o korelaci, ne o mez, která růst zaručí [produkt].
- Koho se ptát: jen lidí, kteří zažili hlavní hodnotu a vrátili se (Ellis: aspoň jednou se vrátili; Vohra: použili produkt aspoň 2× za poslední 2 týdny); minimum zhruba 30 odpovědí [2], resp. kolem 40 pro „orientačně správný“ výsledek [3].
- Superhuman (Vohra): start 22 % (léto 2017), po zúžení na segment „velmi zklamaných“ 33 %, po třech čtvrtletích práce 58 %. Plán práce rozdělil napůl: posílit, co milují nadšení, a odstranit, co brzdí „trochu zklamané“, pro které je hlavní přínos stejný [3].
- Slabiny testu: výsledek se dá zvednout výběrem, koho se ptáte (segmentace je zároveň metoda i riziko) [3] [produkt]; měří postoj, ne chování, proto ho kontrolovat retencí [8] [produkt]; u 40 odpovědí je 40 % ve skutečnosti 26–55 % (Wilson, výpočet [10] [produkt]).
- U malé servisní firmy s interní aplikací se test PMF nepoužívá, zaměstnanci si nástroj nevybírají; ptát se na úspěšnost úkolu a spokojenost [4] [produkt].
- Hlavní signál PMF je retence: bez PMF křivka kohorty stále klesá k nule, s PMF se zploští; čím výš se zploští, tím zdravější produkt [8]. Bez ploché křivky nejdřív produkt, ne růst; růstové triky na slabé retenci jen protáčejí uživatele [8].
### Korelace není příčina
- Uživatelé funkce odcházejí o polovinu méně často: z toho nejde poznat, jestli funkce odchod snižuje, nebo zvyšuje [9]. Uživatelé Office 365, kteří vidí víc chyb a pádů, odcházejí méně, protože všechny tři jevy způsobuje intenzita používání [9].
- Totéž u srovnání měst nebo poboček, kde funkce běží a kde ne: aktivnější uživatelé a lepší pobočky si funkci vyberou sami (self-selection) [9] [produkt].
- Náhodně řízený pokus je nejlepší způsob, jak prokázat příčinu; pozorovací srovnání je slabší důkaz [9]. V praxi: postupné zapnutí po náhodných skupinách nebo pobočkách, kontrolní skupina bez funkce, nebo aspoň před a po s rozpětím a srovnávací řadou [9] [produkt]. Jak test navrhnout a kdy je proveditelný: `ab-tests.md` a `incrementality.md`.
### Malá čísla
- Podíl vždy s intervalem; Wilsonův interval nedá zápornou dolní mez [10]. Příklad: funkci použilo 6 z 20 dispečerů = 30 %, 95% interval 14,5–51,9 %; 60 z 200 = 30 %, interval 24,1–36,7 % (výpočet [produkt]).
- U desítek uživatelů nedělat závěry o malých rozdílech, rozhodovat jen o velkých (použili / nepoužili) a doplnit rozhovory (`roles/cro-zakaznik/knowledge/interviews-and-jtbd.md`) [produkt].
### Kdy funkci zrušit (sunset)
- Každá funkce má trvalý náklad: skrytou složitost, kterou odhad nezachytí, nepřehledné rozhraní a slabší definici produktu [14].
- Kandidát na zrušení: nízká adopce i frekvence po dostatečné době (aspoň 2–3 cykly přirozeného použití) a nevyšlo zvýšení adopce ani zlepšení [13] [produkt]. Rozhoduje Stopka zapsaná předem, ne dojem po spuštění [produkt].
- Postup: zjistit, co se stane s potřebou uživatelů; dát jim vědět, co se mění, co mají udělat a co bude s jejich daty; napojeným systémům (API) dát dost času; data zabezpečit podle pravidel uchovávání [12].
- B2B SaaS: zrušení funkce, za kterou platí zákazník, se řeší i smluvně (`cfo-pravo`) [produkt].

## Jak to Produkt používá
- U každé funkce zapíše cíl → signál → metriku, výchozí stav, Úspěch a Stopku a datum kontroly [4][11] [produkt].
- Podíly uvádí s Wilsonovým intervalem a počtem uživatelů; pod zhruba 30 uživateli píše „jen orientačně“ [10] [produkt].
- Tvrzení „funkce zlepšila X“ přijme jen s kontrolní skupinou nebo postupným zapnutím; jinak píše „souvislost, dopad neprokázán“ [9].

## Časté chyby
- Hlásit úspěch počtem stažení, registrací nebo zobrazení místo podílu cílových uživatelů, kteří se vracejí [4][5].
- Brát rozdíl mezi uživateli funkce a ostatními (nebo mezi pobočkami) jako důkaz dopadu [9].
- Spustit funkci bez předem zapsané Stopky a pak hledat metriku, která vyšla [4] [produkt].
- Dělat Ellisův průzkum mezi všemi registrovanými nebo vybrat segment až podle výsledku [2][3].
- Brát 40 % jako vědeckou mez a nepočítat s nejistotou u desítek odpovědí [2][10].
- Číst celkovou retenci místo křivek po kohortách [8].
- Měřit zapojení u interního nástroje, který lidé používat musí [4].
- Zvolit north star, kterou tým posune přímo, nebo tržby 🟡.
- Udržovat funkci s nízkou adopcí, protože už stála peníze (utopený náklad) [13][14].

## Zdroje
[1] Marc Andreessen, 2007, The only thing that matters (Guide to Startups, part 4), pmarchive.com, https://pmarchive.com/guide_to_startups_part4.html, staženo 2026-12-17 (definice PMF a jeho znaky)
[2] Nivi (Venture Hacks), rozhovor se Seanem Ellisem, 14. 12. 2009, Sean Ellis interview, Venture Hacks, https://venturehacks.com/sean-ellis-interview, staženo 2026-12-17 (otázka, hranice 40 %, ~150 firem, koho se ptát, ~30 odpovědí)
[3] Rahul Vohra, 2018, How Superhuman Built an Engine to Find Product Market Fit, First Round Review, https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/, staženo 2026-12-17 (22 → 33 → 58 %, 4 otázky, segmentace, ~40 odpovědí, plán 50/50)
[4] Kerry Rodden, Hilary Hutchinson, Xin Fu, 2010, Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications, Proceedings of CHI 2010, ACM (Google), https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/, plný text https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36299.pdf, staženo 2026-12-17 (HEART, cíle → signály → metriky, PULSE, normalizace)
[5] Eric Ries, 2009, Vanity Metrics vs. Actionable Metrics, host na blogu Tima Ferrisse, https://tim.blog/2009/05/19/vanity-metrics-vs-actionable-metrics/, staženo 2026-12-17 (marnivé a akční metriky, metriky na zákazníka; myšlenku rozvádí kniha The Lean Startup, Crown 2011, ta otevřena nebyla)
[6] Alistair Croll, One Metric That Matters, leananalyticsbook.com (web knihy A. Croll, B. Yoskovitz, Lean Analytics, O'Reilly 2013), https://leananalyticsbook.com/one-metric-that-matters/, staženo 2026-12-17 (co dělá dobrou metriku; text knihy na O'Reilly nepřístupný)
[7] Archana Madhavan (Amplitude), 2019, Introducing The North Star Playbook, Amplitude blog (playbook spoluautor John Cutler), https://amplitude.com/blog/introducing-north-star-playbook, staženo 2026-12-17 (definice north star metriky); playbook https://amplitude.com/books/north-star otevřen jen úvod
[8] Sequoia Capital Data Science (J. Cuffe, A. Narayan, C. Narayanan, H. Wadhar, J. Wang), bez data, Retention, https://articles.sequoiacap.com/retention, staženo 2026-12-17 (klesající a plochá křivka, kohorty, aktivní podle klíčové akce)
[9] Ron Kohavi, Diane Tang, Ya Xu, 2020, Trustworthy Online Controlled Experiments, Cambridge University Press, kap. 1 (ukázka), https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf, staženo 2026-12-17 (příklad s odchodem uživatelů funkce, Office 365, hierarchie důkazů)
[10] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (Wilsonův interval pro podíl), https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, staženo 2026-12-17
[11] GOV.UK Service Manual (Government Digital Service), 2017, How to set performance metrics for your service, https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service, staženo 2026-12-17 (účel, 3–4 KPI, baseline, průběžné měření)
[12] GOV.UK Service Manual (Government Digital Service), 2016, aktualizace 2025, Retiring your service, https://www.gov.uk/service-manual/phases/retirement, staženo 2026-12-17 (kdy a jak službu ukončit, uživatelé, API, data)
[13] Des Traynor, 2014, Before you plan your product roadmap (feature audit), Intercom blog, https://www.intercom.com/blog/before-you-plan-your-product-roadmap/, staženo 2026-12-17 (adopce × frekvence, čtyři cesty pro slabou funkci)
[14] Des Traynor, 2013, Product strategy means saying no, Intercom blog, https://www.intercom.com/blog/product-strategy-means-saying-no/, staženo 2026-12-17 (skryté náklady každé funkce)
