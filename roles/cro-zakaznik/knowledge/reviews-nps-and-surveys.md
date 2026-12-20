# Recenze, NPS a dotazníky
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[12]
Kontext: Malá úklidová firma má málo odpovědí a hodně hlasitých recenzí. Hlas zákazníka musí umět spočítat NPS i jeho nejistotu, postavit dotazník, který nezkresluje, a z recenzí oddělit opravdový trend od jedné naštvané historky.

## Pravidla a postupy
### NPS: původ a výpočet
- Zavedl ho Fred Reichheld (Bain) v HBR v prosinci 2003 článkem The One Number You Need to Grow [1][2]. Plný text je za paywallem, ověřen jen úvod článku [1].
- Otázka: „Jak pravděpodobně byste nás doporučil(a) příteli nebo kolegovi?“, škála 0–10 [3]. Podle Bainu vysoké skóre úzce souvisí s opakovanými nákupy a doporučeními a otázka funguje nejlépe ve vyspělých konkurenčních odvětvích [2].
- Promotéři 9–10, pasivní 7–8, kritici 0–6. NPS = % promotérů − % kritiků; pasivní se počítají do celku, ale ne do vzorce [3][4].
- Rozsah −100 (samí kritici) až +100 (samí promotéři) [4].

### Omezení NPS a nejistota u malého vzorku
- Malé vzorky (třeba 5 lidí) platné NPS skoro nedají [4]. Seskupení do tří košů zahazuje informaci: posun z dvojek na pětky je velké zlepšení, ale všichni jsou dál kritici [4].
- NPS měří vnímání, ne to, co se reálně stalo; ovlivňuje ho i cena a značka. Jde ho „vyrobit“, např. obesláním jen spokojených [4]. Doporučení: počítat standardně, uvádět i průměr s chybou, sledovat vývoj v čase a doplnit dalšími měřítky [4].
- Rozptyl NPS na jednoho respondenta: σ² = p_pro + p_kri − (p_pro − p_kri)²; směrodatná chyba SE = √(σ²/n); 95% interval (Wald) = NPS ± 1,96 × SE [5]. Zdroj je preprint (arXiv), ne recenzovaný časopis.
- Příklad: 12 odpovědí = 6 promotérů, 4 pasivní, 2 kritici. NPS = 50 % − 17 % = **+33**. σ² = 0,50 + 0,17 − 0,33² ≈ 0,56; SE = √(0,56/12) ≈ 0,215 (21,5 bodu); 95% interval je ±1,96 × SE, tedy **±42 bodů**, zhruba **−9 až +75** (výpočet podle [5]).
- U malých vzorků je i ten interval příliš optimistický: Waldův interval pokrývá méně než slibovaných 95 % a nedosáhne toho ani při n = 300; lépe vychází upravený Wald (Adjusted Wald) [5].
- Pro odhad ±10 bodů při podobném složení je potřeba zhruba **200 odpovědí** (n = 1,96² × 0,56 / 0,1², výpočet podle [5]).
- Rozdíl dvou období: SE rozdílu = √(SE₁² + SE₂²); dvě čtvrtletí po 12 odpovědích tak mají SE rozdílu kolem 30 bodů (95% interval asi ±60), tedy ani změnu o 40 bodů nelze odlišit od náhody 🟡 z obecné znalosti (pravidla statistiky pro nezávislé vzorky), neověřeno.

### CSAT a CES stručně
- CSAT: jedna otázka na celkovou spokojenost po dokončené službě, skóre = % odpovědí 4 nebo 5 na škále 1–5 [6].
- CES: snadnost konkrétního kroku (objednávka, reklamace), skóre = % odpovědí v horních 3 stupních škály 1–7 [6]. Jako původ CES se uvádí HBR článek Dixona, Freemana a Tomana z roku 2010 [7] 🟡 obsah za paywallem, neověřeno.

### Návrh dotazníku
- Otevřená a uzavřená verze téže otázky dávají jiné výsledky: „ekonomiku“ zvolilo 58 % z nabídky, ale samo ji zmínilo jen 35 % [8]. Možnosti odpovědí stavět z předchozích otevřených odpovědí [8].
- Pořadí otázek mění odpovědi o 8–15 bodů (např. 66 % vs. 81 % podle předchozí otázky) [8]. Otevřené otázky dávat na začátek, obecné před konkrétní [8][9].
- Jedna otázka = jedna věc; dvojité otázky („rychlost a kvalita úklidu“) rozdělit [8][9].
- Lidé mají sklon souhlasit s výroky typu souhlasím/nesouhlasím; lepší je volba mezi dvěma tvrzeními [8]. Formulace vyvážené, škály se stejným počtem stupňů na obě strany [9].
- Nesouvisející možnosti náhodně střídat (v psaném dotazníku vyhrává první možnost), seřazené škály nechat v pořadí [8]. Uzavřený seznam kolem 4–5 možností [8].
- Před spuštěním pretest (kognitivní rozhovory) na lidech podobných cílové skupině [8][9]. Chcete-li měřit změnu, neměňte otázku [9].
- Nízká návratnost může vynechat celé skupiny zákazníků a zkreslit výsledek [9].

### Recenze nejsou reprezentativní
- Hu, Pavlou, Zhang (CACM 2009): hodnocení mají tvar písmene J, protože je píšou hlavně lidé, kteří si produkt koupili (nákupní zkreslení), a z nich hlavně velmi spokojení nebo velmi nespokojení (podhlášení středu). Prostý průměr proto kvalitu neukazuje, je třeba sledovat i rozptyl a oba vrcholy [10] (ověřen abstrakt).
- Schoenmueller, Netzer, Stahl (JMR 2020): přes **280 mil. recenzí z 25 platforem**, na většině platforem je většina recenzí extrémních; hlavní příčinou je, že lidé s vyhraněným názorem recenzi píšou častěji, a to snižuje vypovídací hodnotu recenzí [11] (ověřen abstrakt).

### Rozbor recenzí
- Kódovat stejně jako rozhovory: štítek na každý úsek textu, z kódů témata; téma vzniká, když se zjištění opakuje u více lidí nebo zdrojů [12].
- Ke každému tématu počet zmínek a podíl z kódovaných recenzí, zvlášť pro Prahu a Brno a domácnosti a firmy [produkt].
- Četnost a závažnost oddělit: závažnost 1 = drobnost (zapomenutý kout), 2 = důvod reklamace, 3 = škoda, krádež, bezpečnost nebo odchod zákazníka. Jedna zmínka se závažností 3 jde k řešení hned, ale do trendu se nepočítá [produkt].
- Signál vs. historka: 1–2 zmínky = hypotéza k ověření v rozhovorech; signál až při alespoň 3 nezávislých zmínkách za 3 měsíce nebo 10 % kódovaných recenzí [produkt].

## Jak to Hlas zákazníka používá
- U každého NPS píše i n a interval: „NPS +33 (n = 12, ±42 bodů)“, ne holé číslo [5].
- Pod 30 odpovědí NPS nesrovnává mezi měsíci ani městy, hlásí jen surové počty promotérů a kritiků a jejich komentáře [4][5]; hranice 30 [produkt].
- Navrhne krátký dotazník po úklidu: NPS, otevřené „Co bylo hlavním důvodem vašeho hodnocení?“, CES k objednávce; předá ho týmu, sám neodesílá [6][8].
- Před rozesláním zkontroluje, že dotazník jde všem zákazníkům, ne jen spokojeným [4][9].
- Recenze z Googlu a Firmy.cz kóduje čtvrtletně do tabulky témat (počet, podíl, závažnost, ukázková citace) a průměrné hvězdičky komentuje jen spolu s rozložením [10][11].
- Témata z recenzí s výsledkem „hypotéza“ předá do dalšího kola rozhovorů (viz kapitola 01) [12].

## Časté chyby
- Slavit posun NPS z +20 na +40 při 12 odpovědích; je to v rámci chyby [5].
- Brát průměr 4,8 hvězdičky jako „zákazníci jsou spokojení“; recenze píšou hlavně extrémy [10][11].
- Z jedné dramatické recenze udělat trend, nebo naopak přehlédnout jednu vážnou škodu, protože je „jen jedna“ [produkt].
- Dvojitá nebo navádějící otázka v dotazníku („Jak jste byli spokojeni s rychlostí a pečlivostí?“) [8][9].
- Měnit znění otázky mezi vlnami a pak srovnávat výsledky [9].
- Obesílat NPS jen věrné zákazníky nebo po povedené zakázce [4].

## Zdroje
[1] Frederick F. Reichheld, The One Number You Need to Grow, Harvard Business Review, 2003, https://hbr.org/2003/12/the-one-number-you-need-to-grow, staženo 2026-12-17 (za paywallem, ověřen jen úvod)
[2] Bain & Company, History of Net Promoter, Bain & Company, nedatováno, https://nps.bain.com/about/history-of-net-promoter/, staženo 2026-12-17
[3] Bain & Company, Measuring Your Net Promoter Score, Net Promoter System (Bain & Company), nedatováno, https://www.netpromotersystem.com/about/measuring-your-net-promoter-score/, staženo 2026-12-17
[4] Therese Fessenden, Net Promoter Score: What a Customer-Relations Metric Can Tell You About Your User Experience, Nielsen Norman Group, 2024, https://www.nngroup.com/articles/nps-ux/, staženo 2026-12-17
[5] Brendan Rocks, Interval Estimation for the 'Net Promoter Score', arXiv:1601.07235 (preprint, nerecenzováno), 2016, https://arxiv.org/abs/1601.07235 (vzorce z https://ar5iv.labs.arxiv.org/html/1601.07235), staženo 2026-12-17
[6] Maddie Brown, How to Run Surveys at Every Stage of the Design Cycle, Nielsen Norman Group, 2023, https://www.nngroup.com/articles/surveys-design-cycle/, staženo 2026-12-17
[7] Matthew Dixon, Karen Freeman, Nick Toman, Stop Trying to Delight Your Customers, Harvard Business Review, 2010, https://hbr.org/2010/07/stop-trying-to-delight-your-customers, staženo 2026-12-17 (za paywallem, ověřeni jen autoři a úvod)
[8] Pew Research Center, Writing Survey Questions, Pew Research Center, nedatováno, https://www.pewresearch.org/our-methods/u-s-surveys/writing-survey-questions/, staženo 2026-12-17
[9] AAPOR, Best Practices for Survey Research, American Association for Public Opinion Research, nedatováno, https://www.aapor.org/Standards-Ethics/Best-Practices/, staženo 2026-12-17
[10] Nan Hu, Paul A. Pavlou, Jie Zhang, Overcoming the J-shaped Distribution of Product Reviews, Communications of the ACM 52(10), 144–147, 2009, doi:10.1145/1562764.1562800, abstrakt přes https://scholar.xjtu.edu.cn/en/publications/overcoming-the-j-shaped-distribution-of-product-reviews/, staženo 2026-12-17
[11] Verena Schoenmueller, Oded Netzer, Florian Stahl, The Polarity of Online Reviews: Prevalence, Drivers and Implications, Journal of Marketing Research 57(5), 853–877, 2020, doi:10.1177/0022243720941832, abstrakt přes https://marketing.unibocconi.eu/publications/polarity-online-reviews-prevalence-drivers-and-implications a https://madoc.bib.uni-mannheim.de/57780/, staženo 2026-12-17
[12] Maria Rosala, Analyze Qualitative Data: Thematic Analysis, Nielsen Norman Group, 2022, https://www.nngroup.com/articles/thematic-analysis/, staženo 2026-12-17
