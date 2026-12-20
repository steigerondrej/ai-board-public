# Výkyv proti šumu
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[9]
Kontext: U úklidové firmy s desítkami zakázek denně se čísla hýbou sama od sebe. Role musí umět říct, kdy je pohyb jen běžné kolísání a kdy má smysl hledat příčinu, jinak tým honí duchy nebo přehlédne skutečný problém.

## Pravidla a postupy
### Dva druhy variability
- Deming dělí kolísání výkonu na běžné příčiny (dané systémem) a zvláštní příčiny (mimo systém); jako obvyklý poměr uvádí 94 % běžných a 6 % zvláštních [8].
- Regulační diagram nastavuje meze tak, aby se nehledala „přiřaditelná příčina“ tam, kde působí jen náhoda; proces je „pod kontrolou“, když jsou všechny body uvnitř mezí a tvoří náhodný vzor [1].
- Body uvnitř mezí ještě nedokazují stabilitu: nenáhodný vzor (řady, trendy) je signál taky [1].
### Shewhartovy meze a pravidla Western Electric
- Standard je k = 3, tedy meze průměr ± 3σ („3sigma diagram“) [2].
- Pravidla WECO: 1 bod za 3σ; 2 ze 3 posledních za 2σ; 4 z 5 posledních za 1σ (vždy na stejné straně); 8 po sobě jdoucích bodů na jedné straně středové čáry [2].
- Doplňková pravidla trendu: 6 bodů v řadě stoupá nebo klesá; 14 bodů v řadě střídavě nahoru a dolů [2].
- Cena za citlivost: se samotným pravidlem 3σ přijde falešný poplach v průměru jednou za 371 bodů, se všemi pravidly WECO zhruba jednou za 92 bodů [2]. Wheeler uvádí stejné řády: 370 bodů pro 3σ, 91 pro všechna čtyři pravidla [6][7].
- Meze 2σ nejsou zkratka k citlivosti: falešný poplach v průměru každých 22 bodů, tedy zhruba 4× častěji než se všemi pravidly WECO [6].
### XmR diagram (jednotlivé denní hodnoty)
- Meze = průměr ± 3 × MR̄ / 1,128, kde MR̄ je průměrný klouzavý rozsah (rozdíl mezi dvěma po sobě jdoucími dny); 3 / 1,128 ≈ 2,66, takže meze = průměr ± 2,66 × MR̄ [3].
- Příklad: průměr 80 objednávek denně, MR̄ = 10 → meze 53,4 až 106,6 [3] (výpočet [produkt]).
- σ se nemá počítat jako globální směrodatná odchylka ze všech dat; Wheeler to označuje za chybný postup, který meze nafukuje [6].
- Data nemusí mít normální rozdělení, aby 3sigma meze fungovaly; Wheeler odmítá transformace dat před analýzou [7].
- Horní mez diagramu klouzavých rozsahů 3,268 × MR̄ 🟡 z obecné znalosti, neověřeno.
### p-diagram pro podíly (storna z naší strany)
- Meze = p̄ ± 3√(p̄(1 − p̄)/n), kde n je počet zakázek toho dne [4]; meze se tedy každý den mění podle n a při menším n jsou širší (plyne ze vzorce [4]).
- Příklad: p̄ = 3 % storen. Při 40 zakázkách je horní mez 11,1 %, při 200 zakázkách 6,6 %; dolní mez vychází záporná, takže není [4] (výpočet [produkt]).
### Počty událostí (stížnosti, odchody)
- c-diagram: meze c̄ ± 3√c̄, protože u Poissonova rozdělení se průměr rovná rozptylu; záporná dolní mez = žádná dolní mez [5].
- Příklad: průměrně 4 stížnosti denně → horní mez 10 [5] (výpočet [produkt]).
### Jeden den proti řadě dní
- Jeden bod za 3σ je signál velké změny, ale jen jeden ze ~371 bodů bude za mezí i bez změny [2]. Řada 8 bodů na jedné straně průměru zachytí menší, trvalý posun [2][6].
- Zadání „7 dní v řadě nad průměrem“: NIST i Wheeler uvádějí 8 bodů [2][6]; varianta se 7 body se v praxi používá 🟡 z obecné znalosti, neověřeno.
### Mnoho metrik naráz
- Při m nezávislých testech na hladině α je šance aspoň jednoho falešného poplachu 1 − (1 − α)^m; pro 20 testů při α = 0,05 je to asi 64 % [9].
- U diagramů platí totéž v čase: každý nový bod je nový test a souhrnné riziko je mnohem větší než riziko jednoho bodu [6].
- Příklad: 10 metrik denně s pravidlem 3σ ≈ 10/371 = 0,027 poplachu denně, tedy asi 1 falešný za měsíc; se všemi WECO ≈ 3 za měsíc [2] (výpočet [produkt]).

## Jak to KPI a anomálie používá
- Pro denní objednávky a počty zakázek po městech vede XmR diagram (Praha a Brno zvlášť), meze z posledních 20–30 běžných dní [produkt].
- Storna z naší strany sleduje p-diagramem s denním n; „5 storen“ při 40 zakázkách a při 200 zakázkách hodnotí úplně jinak [4].
- Stížnosti a odchody počítá jako počty (c-diagram), protože jsou to řídké události [5].
- Na poplach reaguje podle síly: 1 bod za 3σ = hned hledat konkrétní událost toho dne; řada 8 bodů = hledat změnu procesu (nový ceník, nová posila, nový kanál) [2][6].
- Při 10+ metrikách hlásí jen pravidlo 3σ a řady; ostatní pravidla WECO jen u 2–3 hlavních metrik, aby počet falešných poplachů zůstal kolem jednoho měsíčně [2][9] [produkt].
- Nic nemění: hlásí signál, odhad příčiny a jistotu, rozhodnutí nechává lidem.

## Časté chyby
- Brát každý pohyb v rámci mezí jako zprávu („včera −12 %“) a hledat k němu příčinu; je to běžná variabilita [1][8].
- Počítat meze z globální směrodatné odchylky nebo použít 2σ; obojí vede k záplavě falešných poplachů [6].
- Hodnotit podíl storen bez ohledu na počet zakázek toho dne [4].
- Zapnout všechna pravidla WECO na všech metrikách a pak ignorovat poplachy, protože jich je moc; Wheeler píše, že přemíra falešných poplachů diagramy zabije [6].
- Přepočítávat meze po každém výkyvu, takže skutečný posun „zmizí“ v nových mezích [produkt].
- Míchat Prahu a Brno do jednoho diagramu, když mají jinou úroveň [produkt].

## Zdroje
[1] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.1 What are Control Charts?, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm, staženo 2026-12-17
[2] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts?, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm, staženo 2026-12-17
[3] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2.2 Individuals Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm, staženo 2026-12-17
[4] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.2 Proportions Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm, staženo 2026-12-17
[5] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.3.1 Counts Control Charts, b. r., https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm, staženo 2026-12-17
[6] Donald J. Wheeler (SPC Press), Contra Two Sigma: The consequences of using the wrong limits, 2013, https://www.spcpress.com/pdf/DJW255.pdf, staženo 2026-12-17
[7] Donald J. Wheeler (SPC Press), Are You Sure We Don't Need Normally Distributed Data?, 2010, https://www.spcpress.com/pdf/DJW220.pdf, staženo 2026-12-17
[8] University of Oklahoma (J. L. Mendoza), Excerpts from Deming's Out of the Crisis (W. E. Deming, 1986), https://ou.edu/faculty/M/Jorge.L.Mendoza-1/DEMIN.htm, staženo 2026-12-17
[9] Colorado State University (K. L. Henry), PSY 652: Multiple comparisons, the family-wise error problem, b. r., https://psy652.colostate.edu/site-guide/multiple-comparisons.html, staženo 2026-12-17
