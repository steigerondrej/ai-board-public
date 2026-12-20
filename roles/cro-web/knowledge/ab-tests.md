# A/B testy
Ověřeno: 2026-12-16 · Platnost: 12 měsíců (do 2027-12-16) · Zdroje: [1]–[9]
Kontext: S 8–10 tis. návštěvami a ~140 rezervacemi týdně je většina A/B testů na hraně proveditelnosti. Role musí umět spočítat, jestli test vůbec dá výsledek, a poznat, kdy je „vítěz“ jen šum nebo chyba měření.

## Pravidla a postupy
### Kdy test dává smysl
- Doporučený počet uživatelů pro test je aspoň v tisících; i malé weby mohou testovat, ale odhalí jen střední až velké změny [1].
- Velikost testu se plánuje tak, aby měl **80% šanci** být významný, když je rozdíl skutečný (síla 80 %) [1]. Test se silou pod **50 %** je podsílený a přeceňuje efekty („prokletí vítěze“) [6]. Z 115 testů na GoodUI.org byla většina podsílená [1].
- Hrubé pravidlo pro velikost vzorku na variantu: n = 16σ²/δ², kde σ² je rozptyl metriky (u konverze p(1−p)) a δ absolutní rozdíl, který chcete odhalit (síla 80 %, hladina 5 %) [3].
### Ilustrativní výpočet (ne data firmy)
Standardní vzorec pro dva podíly, oboustranně, hladina 5 % (z = 1,96), síla 80 % (z = 0,84), rozdělení 50/50, výchozí konverze **3 %**, provoz **10 000 návštěv týdně** (5 000 na variantu):

| Minimální detekovatelný efekt (relativně) | Konverze B | Na variantu | Celkem | Týdnů |
|---|---|---|---|---|
| +5 % | 3,15 % | 207 938 | 415 876 | 41,6 |
| +10 % | 3,3 % | 53 211 | 106 421 | 10,6 → 11 |
| +20 % | 3,6 % | 13 914 | 27 828 | 2,8 → 3 |
| +30 % | 3,9 % | 6 455 | 12 909 | 1,3 → 2 |

- Pravidlo 16σ²/δ² [3] dá pro +20 % podobně 12 934 na variantu. Při skutečné konverzi firmy ~1,5 % (140 z ~9 000) potřebuje +20 % už **28 304 na variantu, cca 6,3 týdne** [produkt, výpočet stejným vzorcem]. Návštěvy nejsou unikátní uživatelé, náhodně se dělí podle uživatele, takže reálně spíš déle [produkt].
### Délka a průběh
- Běžet aspoň **1 celý týden** (celý týdenní cyklus) a pak několik dalších; raději celé týdny než jen pracovní dny [1]. Kohavi a spol. doporučují **2 týdny** a sledovat, jestli efekt neslábne [2].
- Novelty a primacy efekty (první reakce jiná než dlouhodobá) jsou v praxi vzácné, typicky u doporučovacích systémů [2]; když hrozí, test prodloužit [1].
- Nekoukat průběžně a nezastavit při první významnosti: průběžné sledování vyžaduje korekce [1], bez nich se chyba prvního druhu snadno zvýší **pětkrát** i při ~10 000 vzorcích [5]. Velikost a délku určit předem.
### Kontrola důvěryhodnosti
- SRM (nesoulad poměru rozdělení): poměr uživatelů ve variantách se významně liší od plánu (např. 50/50) [4]. Má ho asi **6 %** testů v Microsoftu a ~**10 %** „zúžených“ testů v LinkedInu [4]. Test chí-kvadrát, Microsoft bere p < **0,0005** [4]; při SRM výsledkům nevěřit, dokud se nenajde příčina [4]. Častá příčina: přesměrování jen v jedné variantě [4].
- Twymanův zákon: číslo, které vypadá zajímavě nebo jinak, je obvykle špatně [2]. Při úspěšnosti nápadů 1/3 je významný výsledek pravdivý s pravděpodobností **89 %**, u „průlomů“ 1 z 500 jen **3,1 %** [2]. Bing má úspěšnost nápadů **10–20 %** [2].
- Příklad: studie tvrdila, že zakulacená tlačítka zvedla proklik o **55 %**; tři silné testy s víc než **2 000×** víc uživateli našly efekt zhruba **100× menší**, interval spolehlivosti zahrnoval nulu [6].
- Pravidelné A/A testy (obě skupiny stejná verze) ověří systém a rozptyl metrik [1].
### Alternativy při malém provozu
- Test použitelnosti s **5 uživateli** najde zhruba **85 %** problémů; lepší 3 kola po 5 než 1 po 15 [8]. Kvantitativní studie potřebují kolem 20 lidí [8].
- Nahrávky relací a heatmapy na kroku s největším propadem, pak cílené rozhovory [produkt].
- Srovnání před/po jen s výhradou: čas je zásadní rušivý faktor, proto se varianty mají spouštět souběžně [1]. Před/po porovnávat ve stejných dnech týdne a hlídat kampaně a sezónu [produkt].
### Nástroje
- Google Optimize a Optimize 360 skončily **30. 9. 2023**, běžící testy byly ukončeny [9]. Google ohlásil integrace s AB Tasty, Optimizely a VWO a zveřejnil API pro napojení dalších nástrojů na Google Analytics [9].

## Jak to Web a konverze používá
- Před každým návrhem testu spočítá velikost vzorku a délku; když vyjde přes ~6 týdnů, test nedoporučí a navrhne jinou metodu [1][8].
- U malého provozu testuje jednu velkou změnu (např. celý krok s cenou), ne barvu tlačítka; cílí na efekt +20 % a víc [produkt, z výpočtu výše].
- Před čtením výsledku vždy zkontroluje SRM a počet celých týdnů [1][4].
- Výsledek nad +30 % bere jako podezřelý (Twyman) a hledá chybu v měření, než ho nahlásí [2][6].
- Změny bez testu (oprava chyb, zkrácení formuláře) doporučí rovnou a vyhodnotí před/po s výhradou [1].

## Časté chyby
- Ukončit test, jakmile nástroj ukáže „95 % jistota“, po pár dnech [1][5].
- Spustit test bez výpočtu síly a pak číst nevýznamný výsledek jako „žádný rozdíl“ [1][6].
- Přesměrovat variantu B na jinou URL a nezkontrolovat SRM [4].
- Testovat od pondělí do čtvrtka a ignorovat víkendové objednávky [1].
- Slavit obří nárůst z malého vzorku místo opakování testu [2][6].
- Přebírat „intuitivní“ poučky o testování od dodavatelů nástrojů a agentur; Kohavi a spol. je označují za často zavádějící [7].

## Zdroje
[1] Online Controlled Experiments and A/B Tests (R. Kohavi, R. Longbotham), Encyclopedia of Machine Learning and Data Mining, Springer, verze 2023-03-11, https://exp-platform.com/Documents/2023-03-11EncyclopeiaMLDSABTestingFinal.pdf, staženo 2026-12-16
[2] Seven Rules of Thumb for Web Site Experimenters (R. Kohavi, A. Deng, R. Longbotham, Y. Xu), KDD 2014, https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf, staženo 2026-12-16
[3] Statistical Challenges in Online Controlled Experiments: A Review of A/B Testing Methodology (N. Larsen, J. Stallrich, S. Sengupta, A. Deng, R. Kohavi, N. T. Stevens), arXiv, 2022-12-21, https://arxiv.org/pdf/2212.11366v1, staženo 2026-12-16
[4] Diagnosing Sample Ratio Mismatch in A/B Testing (A. Fabijan a kol.), Microsoft Research, Experimentation Platform, 2020-09-14, https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/, staženo 2026-12-16
[5] Always Valid Inference: Continuous Monitoring of A/B Tests (R. Johari, L. Pekelis, D. Walsh), arXiv 1512.04922, 2015, https://ar5iv.arxiv.org/html/1512.04922, staženo 2026-12-16
[6] Power Analysis is Essential: High-Powered Tests Suggest Minimal to No Effect of Rounded Shapes on Click-Through Rates (R. Kohavi a kol.), arXiv 2512.24521, v3 2026-04-06 (Econ Journal Watch 23(1), 2026), https://arxiv.org/abs/2512.24521, staženo 2026-12-16
[7] A/B Testing Intuition Busters (R. Kohavi, A. Deng, L. Vermeer), KDD 2022, https://exp-platform.com/abtestingintuitionbusters/, staženo 2026-12-16 (ověřen jen abstrakt)
[8] Why You Only Need to Test with 5 Users (J. Nielsen), Nielsen Norman Group, 2000-03-18, https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/, staženo 2026-12-16
[9] [Sunset September 2023] Google Optimize, Nápověda Google Optimize, bez data, https://support.google.com/optimize/answer/12979939, staženo 2026-12-16
