# Sklik a čtení výsledků kampaní
Ověřeno: 2026-12-16 · Platnost: 3 měsíce (do 2027-03-16) · Zdroje: [1]–[8]
Kontext: Sklik dává smysl hlavně u firem cílících na český trh (vyhledávání Seznam a jeho obsahová síť). Pravidla čtení výsledků platí pro všechny platformy a malé rozpočty, kde je konverzí málo a náhoda hraje velkou roli.

## Pravidla a postupy
- Sklik: Maximalizace konverzí (automatické nabízení s maximální CPA) je dostupná pro všechny typy kampaní **kromě video a audio**; podmínka zapnutí: **aspoň 30 konverzí za posledních 30 dní** a kampaň aktivní **aspoň 7 dní** [1].
- Sklik doporučuje denní rozpočet **aspoň 5× vyšší než max. CPA**, max. CPA neměnit dřív než **14 dní** po poslední změně a výsledky hodnotit **nejdřív 2 týdny** po spuštění nebo změně [1]. Nedávat vedle sebe duplikát kampaně s ručním CPC, kampaně si konkurují v aukci [1].
- Smart kampaň Skliku: inzerent dodá texty a obrázky, Sklik sám řeší cílení a umístění ve vyhledávací i obsahové síti (vč. Seznam AI); na Maximalizaci konverzí přejde až po **30 konverzích ve vyhledávací a 30 v obsahové síti** za 30 dní; nejde plánovat čas ani řídit rozdělení mezi sítě [2].
- Rozpočet Skliku se optimalizuje na 7 dní: denní rozpočet se může přečerpat, týdenní útrata ale **nepřesáhne 7× denní rozpočet**; přebytek Sklik vrací do kreditu (na žádost, do 2 pracovních dnů), pokud jste mezitím výrazně neměnili rozpočet nebo CPC [3]. Doporučený poměr denní rozpočet : CPC je **100 : 1** [3].
- Rozdíly proti Google (jen ověřené): jiné prahy pro automatické nabízení (30/30 a 7 dní aktivní kampaně) [1], týdenní místo měsíčního stropu útraty [3], Smart kampaň vyžaduje 30 konverzí v každé síti zvlášť [2].
- Inkrementalita: jediný přímý důkaz, že reklama konverzi způsobila, je test s kontrolní skupinou. Google Conversion Lift porovnává skupinu, která reklamy vidí, se skupinou, která ne; je dostupný jen přes obchodního zástupce Google [4]. Meta pro lift testy bere za spolehlivý výsledek **jistotu 90 % a víc**, před testem doporučuje sílu testu **aspoň 80 %** [6].
- Výzkum: Gordon, Zettelmeyer, Bhargava a Chapsky (Marketing Science 2019) porovnali velké randomizované experimenty na Facebooku s běžnými observačními metodami měření; observační metody **často nedokázaly správně zachytit skutečný efekt** reklamy [8]. 🟡 Detaily (15 experimentů, observační metody efekt většinou nadhodnocují) jsou z obecné znalosti abstraktu, plný text nebyl dostupný.
- Experimenty Google Ads: doporučená délka **2–3 týdny**, statisticky významný výsledek označí modrá hvězdička; nevýznamný výsledek bývá kvůli krátké době, malému provozu nebo malému podílu provozu v experimentu [5].
- A/B test Meta: měnit jen jednu proměnnou, publikum nesdílet s jinými kampaněmi, běh **aspoň 7 dní** (max. 30) a déle, když zákazník konvertuje později [7]; vítěz při jistotě **65 % a víc** [6].

## Jak to Výkonnostní reklama používá
- CAC vždy počítá z konverzí ve firemním rezervačním systému; čísla platforem uvádí vedle a sleduje poměr platforma / firma po kampaních (proč se liší, viz kapitola Meta Ads).
- 🔧 Produktová volba AI board (ne pravidlo platformy): kampaň nehodnotí jako „funguje / nefunguje“, dokud nemá aspoň **30 konverzí ve firemním systému** a zároveň **2 týdny** od poslední významné změny; do té doby píše „málo dat“ a dává jen rozpětí CAC. Opírá se o prahy 30 konverzí / 30 dní (Google Smart Bidding, Sklik [1]) a 2 týdny (Sklik [1], Google viz kapitola Google Ads).
- 🔧 Produktová volba: A/B test vyhodnotí jen při splnění pravidel platformy (Meta: 7+ dní a jistota 65 %+ [6][7]; Google: hvězdička významnosti po 2–3 týdnech [5]); jinak „nerozhodnuto“, ne vítěz.
- Pokud vlastník chce vědět, jestli reklama přináší zákazníky navíc, navrhne lift test nebo jednoduchý geo či časový holdout a upozorní, že atribuce platforem to neprokáže [4][8].
- U Skliku před návrhem Maximalizace konverzí ověří 30 konverzí za 30 dní a 7 dní běhu, rozpočet aspoň 5× max. CPA, a další změnu CPA plánuje nejdřív za 14 dní [1].
- Přečerpání denního rozpočtu Skliku nehlásí jako chybu, hlídá týdenní součet proti 7× a při překročení navrhne žádost o vrácení kreditu [3].

## Časté chyby
- Brát konverze z platformy jako důkaz, že reklama zákazníka přivedla; observační měření se často mýlí [8].
- Vyhlásit vítěze A/B testu po 2–3 dnech nebo při jistotě pod 65 % [6][7].
- Sčítat konverze Google, Meta a Sklik a dělit jimi celkovou útratu místo firemních dat.
- Ladit max. CPA ve Skliku každý týden, model se učí až 14 dní [1].
- Testovat ve Skliku duplikát kampaně vedle originálu [1].

## Zdroje
[1] Conversion maximization, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/en/conversion-maximization, staženo 2026-12-16
[2] Smart campaign, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/en/display-network/smart-campaign/, staženo 2026-12-16
[3] Přečerpání rozpočtu, Sklik Nápověda (Seznam.cz), https://napoveda.sklik.cz/precerpani/, staženo 2026-12-16
[4] About Conversion Lift, Google Ads Help, https://support.google.com/google-ads/answer/12003020, staženo 2026-12-16
[5] Monitor your experiments, Google Ads Help, https://support.google.com/google-ads/answer/6318747, staženo 2026-12-16
[6] About confidence in your tests and experiments, Meta Business Help Center, https://www.facebook.com/business/help/239549606692303, staženo 2026-12-16
[7] Best practices for A/B tests in Meta Ads Manager, Meta Business Help Center, https://www.facebook.com/business/help/290009911394576, staženo 2026-12-16
[8] Gordon, B. R., Zettelmeyer, F., Bhargava, N., Chapsky, D.: A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook, Marketing Science 38(2), 193–225, 2019, https://doi.org/10.1287/mksc.2018.1135, metadata ověřena přes Crossref 2026-12-16 (plný text za paywallem)
