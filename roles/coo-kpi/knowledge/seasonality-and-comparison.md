# Sezónnost a srovnání
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[9]
Kontext: Úklidy mají silný týdenní a roční rytmus (pondělí jinak než sobota, prosinec jinak než srpen). Bez očištění o kalendář role zaměňuje běžný rytmus za výkyv a srovnává nesrovnatelné.

## Pravidla a postupy
### Sezónnost a den v týdnu
- Sezónnost jsou periodické výkyvy; když v datech je, musí být součástí modelu [1].
- Sezónní vzor má pevnou, známou periodu, třeba den v týdnu; cyklus je kolísání bez pevné periody [2].
- Denní data mohou mít zároveň týdenní (perioda 7) i roční (365,25) sezónnost [3].
- První krok u každé řady je run sequence plot (hodnoty v čase); sezónnost ale lépe ukáže seasonal subseries plot (např. všechna pondělí vedle sebe) [1].
- V regresi se den v týdnu zachytí 6 umělými proměnnými (sedmý den nese konstanta) [6].
### Kalendářní efekty
- Měsíce se liší už jen počtem obchodních (pracovních) dnů; řešením je průměr na pracovní den místo měsíčního součtu [4].
- Počet pracovních dnů nebo počty jednotlivých dnů v týdnu v měsíci lze zahrnout jako vysvětlující proměnnou [6].
- Velikonoce nejsou každý rok ve stejné datum; jejich období se značí zvlášť, u měsíčních dat se dělí mezi březen a duben [6].
- České státní svátky (1. 1., Velký pátek, Velikonoční pondělí, 1. 5., 8. 5., 5. 7., 6. 7., 28. 9., 28. 10., 17. 11., 24.–26. 12.) 🟡 z obecné znalosti, neověřeno. Vánoce a týden do Silvestra mají u úklidů vlastní režim (předvánoční úklidy, pak útlum) [produkt].
- Velikost základny: u dat ovlivněných růstem je lepší přepočet na jednotku (na obyvatele) než součty [4]; u nás třeba storna na zakázku, odchody na aktivní pracovníky [produkt].
### Klouzavé průměry a jejich zpoždění
- m-MA průměruje hodnoty do k období na obě strany bodu t (m = 2k + 1) a na každém konci řady chybí k hodnot [5].
- 7denní MA pokrývá celý týdenní cyklus, takže den v týdnu se vyprůměruje [5].
- Důsledek: centrovaný 7denní průměr pro dnešek neexistuje, poslední hodnota je 3 dny stará [5]. „Klouzavý“ průměr počítaný jen dozadu je k dispozici hned, ale změnu ukáže zhruba se 3denním zpožděním a rozředěnou na 1/7 [produkt].
### Týden proti týdnu, rok proti roku
- Týden proti týdnu (stejný den v týdnu, nebo celý týden proti celému týdnu) respektuje týdenní periodu [2] [produkt].
- Rok proti roku po datu porovnává jiné dny v týdnu a jinak položené Velikonoce [2][6]; srovnávat se má posun o 364 dní (stejný den v týdnu) a svátky zvlášť [produkt].
- U malé, rostoucí firmy rok proti roku míchá sezónnost s růstem a změnami za celý rok (ceník, nábor, nové město) [produkt].
### Malá čísla a procenta
- Počty řídkých událostí mají Poissonovo kolísání: rozptyl = průměr, meze c̄ ± 3√c̄ [9].
- Z 10 na 15 je +50 %, ale při průměru 10 je horní mez 10 + 3√10 ≈ 19,5, takže 15 je běžný šum [9] (výpočet [produkt]).
- Procento u malého základu proto vždy uvádět s absolutním číslem („+5 storen, z 10 na 15“) [produkt].
### Regrese k průměru
- Neobvykle vysoké nebo nízké hodnoty bývají následovány hodnotami blíž průměru; přirozené kolísání pak vypadá jako skutečná změna [7].
- Efekt je silnější, čím víc je v datech šumu, a když se sleduje jen podskupina vybraná podle extrémní výchozí hodnoty [7].
- Regrese k průměru se má vždy zvážit jako možná příčina pozorované změny [7].
### Simpsonův paradox při sčítání měst a segmentů
- Vztah, který platí v každé podskupině, se v součtu může oslabit, zmizet nebo obrátit [8]. Příklad Berkeley 1975: v součtu byli muži přijímáni častěji, v žádné katedře to neplatilo, protože ženy se hlásily na katedry s nižší úspěšností [8].
- Příklad u nás: Praha storna 2 % → 2,5 %, Brno 6 % → 7,5 %; když se ale mix posune k Praze (předtím 100 a 100 zakázek, potom 200 a 40), celek klesne ze 4 % na 3,3 % [8] (čísla [produkt]).

## Jak to KPI a anomálie používá
- Den nikdy nesrovnává s průměrem všech dní, ale s průměrem stejného dne v týdnu za posledních 4–8 týdnů [2][3] [produkt].
- Kalendář svátků a Vánoc vede jako tabulku a dny se svátkem vyřazuje z výpočtu mezí; hodnotí je jen proti stejnému svátku loni [6] [produkt].
- Měsíce srovnává na pracovní den, ne v součtech [4].
- Každý výkyv rozpadá na Prahu a Brno a na segmenty (domácnosti, firmy) dřív, než ho hlásí jako trend celku [8].
- Po extrémním dni nečeká „opatření, které zabralo“: návrat k normálu druhý den je nejdřív regrese k průměru [7].
- U metrik pod ~20 událostí denně hlásí absolutní čísla a týdenní součty místo denních procent [9] [produkt].

## Časté chyby
- Hlásit „pondělí +40 % proti neděli“ jako výkyv, když jde o běžný týdenní rytmus [2].
- Brát 7denní klouzavý průměr jako dnešní stav a divit se, že změnu „neviděl“ [5].
- Srovnávat prosinec s listopadem bez ohledu na Vánoce a počet pracovních dnů [4][6].
- Psát procenta z malých čísel bez absolutní hodnoty [9].
- Připisovat zlepšení po špatném dni zásahu týmu, i když jde o regresi k průměru [7].
- Hodnotit celek za obě města a přehlédnout, že se změnil jen poměr Prahy a Brna [8].

## Zdroje
[1] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.4.4.3 Seasonality, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc443.htm, staženo 2026-12-17
[2] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 2.3 Time series patterns, 2021, https://otexts.com/fpp3/tspatterns.html, staženo 2026-12-17
[3] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 2.4 Seasonal plots, 2021, https://otexts.com/fpp3/seasonal-plots.html, staženo 2026-12-17
[4] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 3.1 Transformations and adjustments, 2021, https://otexts.com/fpp3/transformations.html, staženo 2026-12-17
[5] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 3.3 Moving averages, 2021, https://otexts.com/fpp3/moving-averages.html, staženo 2026-12-17
[6] R. J. Hyndman, G. Athanasopoulos, Forecasting: Principles and Practice (3. vyd.), 7.4 Some useful predictors, 2021, https://otexts.com/fpp3/useful-predictors.html, staženo 2026-12-17
[7] A. G. Barnett, J. C. van der Pols, A. J. Dobson, Regression to the mean: what it is and how to deal with it, International Journal of Epidemiology 34(1):215–220, 2005, https://academic.oup.com/ije/article/34/1/215/638499, staženo 2026-12-17
[8] Stanford Encyclopedia of Philosophy, Simpson's Paradox, 2021 (revize 2026), https://plato.stanford.edu/entries/paradox-simpson/, staženo 2026-12-17
[9] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.1 Counts Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm, staženo 2026-12-17
