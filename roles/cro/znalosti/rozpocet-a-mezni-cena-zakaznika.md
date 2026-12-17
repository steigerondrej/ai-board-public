# Rozpočet a mezní cena zákazníka
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[7]
Kontext: CRO navrhuje majiteli, kam dát další korunu (Google, Meta, obchodník, retence). Průměrná cena zákazníka přitom klame: o přesunu rozpočtu rozhoduje cena dalšího zákazníka, ne průměr.

## Pravidla a postupy
### Klesající výnosy z reklamy
- Meridian (Google) modeluje nasycení Hillovou funkcí: Hill(x) = 1 / (1 + (x/ec)^(-slope)). Parametr ec je bod polovičního nasycení (při výdaji ec je účinek 50 % maxima) [1].
- slope ≤ 1 dává konkávní křivku (každá další koruna přinese méně), slope > 1 křivku tvaru S. Výchozí předpoklad Meridianu je konkávní tvar [1].
- Křivka je odhadnutá z výdajů, které firma skutečně měla. Výsledky mimo tento rozsah (extrapolace) brát s opatrností [1].
- Meridian počítá i zpožděný účinek (adstock): dnešní výsledek je vážený průměr reklamy za posledních L období [1].
- Robyn (Meta): nasycení znamená, že každá další jednotka investice zvyšuje odezvu klesajícím tempem. Také používá Hillovu funkci, alfa řídí tvar křivky, gama bod zlomu [3].
- Robyn označuje mezní ROAS (návratnost další koruny) za nejdůležitější metriku pro rozdělení rozpočtu [3].
- Metaanalýza Sethuraman, Tellis, Briesch (JMR 2011): 751 krátkodobých a 402 dlouhodobých elasticit značkové reklamy z 56 studií (1960–2008). Průměrná krátkodobá elasticita 0,12, dlouhodobá 0,24, a elasticita v čase klesá [4]. 🟡 Ověřeno jen z abstraktu ve výpisu vyhledávače, stránku vydavatele jsem neotevřel (403).
- Výklad: elasticita 0,12 znamená, že +10 % výdajů na reklamu přinese v průměru zhruba +1,2 % prodejů. Jde o B2C značkovou reklamu, ne o výkonnostní search, a B2B studie zahrnuté nejsou [4][produkt].
### Průměrná proti mezní ceně zákazníka
- ROI je historický průměr kanálu, mROI je návratnost další koruny. Když je mROI výrazně nižší než ROI, kanál se nasycuje. Další peníze patří do kanálu s nejvyšším mROI [2].
- Totéž pro CAC: průměrný CAC = výdaje / zákazníci; mezní CAC = přírůstek výdajů / přírůstek zákazníků [produkt].
- Příklad: 20 000 Kč → 40 nových zákazníků (průměr 500 Kč). 30 000 Kč → 50 zákazníků: průměr 600 Kč, ale posledních 10 zákazníků stálo 1 000 Kč kus. Rozhoduje 1 000 Kč, ne 600 Kč [produkt].
- Performance Planner (Google Ads) předpovídá výsledky kampaní při změně rozpočtů a nastavení, umí navrhnout „lepší výkon za stejný výdaj“ a kampaním mimo nejefektivnější rozdělení navrhne i rozpočet 0 [5].
- Planner se obnovuje denně z posledních 7–10 dnů upravených o sezónnost. Kampaň potřebuje mimo jiné aspoň 1 konverzi a žádnou změnu strategie nabídek za posledních 7 dní [5].
- Simulátory nabídek ukazují, jaké kliky, náklady a konverze by kampaň měla za posledních 7 dní při jiných nabídkách, cílech nebo rozpočtech [6]. Mezní CAC si z nich CRO dopočítá sám: rozdíl nákladů / rozdíl konverzí mezi dvěma body [produkt]. Pojem „mezní náklad“ nápověda Google Ads nepoužívá [5][6].
### CAC payback, marže a LTV
- Payback v měsících = CAC / měsíční hrubá marže z jednoho zákazníka. LTV = marže na úklid × počet úklidů za dobu, kdy zákazník zůstane [produkt].
- Strop: mezní CAC nemá přesáhnout ~1/3 LTV a payback u domácností ~3 měsíce, u firem ~6 měsíců [produkt].
- Udržet zákazníka bývá 5–25× levnější než získat nového, rozpětí závisí na odvětví a studii [7]. Proto se rozpočet porovnává i s retencí, ne jen mezi reklamními kanály [produkt].
### Odkazy na jiné příručky
- Rozdělení mezi značku a výkon (IPA, Binet a Field): příručka Kreativy.
- Ověření skutečného přírůstku (test inkrementality, geo test, vypnutí kanálu): příručka Měření. Mezní čísla z platforem jsou odhad, ne důkaz [1][produkt].
- Rozpočet nad 50 000 Kč měsíčně nebo jeho změna o víc než 30 % je velké rozhodnutí majitele: CRO předloží úspěch (číslo, termín) a stopku [produkt].

## Jak to CRO používá
- Jednou měsíčně spočítá pro každý kanál průměrný a mezní CAC (z planneru, simulátorů nebo z posledních dvou změn rozpočtu) a porovná je se stropem z LTV.
- Peníze navrhuje přesouvat z kanálu s nejvyšším mezním CAC do kanálu s nejnižším, po krocích 10–20 % a s odstupem 2 týdnů [produkt].
- Před navýšením akvizice zkontroluje kapacitu provozu (příručka 01). Plný kalendář = žádné navýšení.
- U malých rozpočtů (pod ~1 konverzi denně) nebere planner jako pravdu, ale jako směr; rozhodují vlastní data za 4+ týdny [produkt].
- Doporučení majiteli: částka, kanál, očekávaný mezní CAC, kdy a podle čeho se změna vrátí.

## Časté chyby
- Navýšit kanál, protože má nejnižší průměrný CAC, i když je nasycený a další zákazník stojí dvojnásobek [2].
- Věřit křivce daleko za hranicí výdajů, které firma kdy měla (extrapolace) [1].
- Hodnotit kanál po pár dnech a přehlédnout zpožděný účinek reklamy [1].
- Měnit strategii nabídek a hned číst planner, který pak kampaň 7 dní nepodporuje [5].
- Porovnávat jen reklamní kanály a zapomenout, že koruna do retence může mít vyšší výnos [7].
- Brát elasticitu 0,12 jako odhad pro vlastní search kampaně [4].

## Zdroje
[1] Google, Meridian: Media saturation and lagging, 2025, https://developers.google.com/meridian/docs/advanced-modeling/media-saturation-lagging, staženo 2026-12-17
[2] Google, Meridian: Incremental Outcome, ROI, mROI & Response Curves, 2025, https://developers.google.com/meridian/docs/post-modeling/roi-mroi-response-curves, staženo 2026-12-17
[3] Meta Open Source, Robyn: Features (saturation, budget allocator), 2024, https://facebookexperimental.github.io/Robyn/docs/features/, staženo 2026-12-17
[4] Sethuraman, R., Tellis, G. J., Briesch, R. A., How Well Does Advertising Work? Generalizations from Meta-Analysis of Brand Advertising Elasticities, Journal of Marketing Research 48(3), 2011, https://doi.org/10.1509/jmkr.48.3.457, staženo 2026-12-17 (jen abstrakt z výpisu, stránka vydavatele 403)
[5] Google Ads Help, About Performance Planner, 2026, https://support.google.com/google-ads/answer/9230124, staženo 2026-12-17
[6] Google Ads Help, About bid simulators, 2026, https://support.google.com/google-ads/answer/2470105, staženo 2026-12-17
[7] Gallo, A., The Value of Keeping the Right Customers, Harvard Business Review, 2014, https://hbr.org/2014/10/the-value-of-keeping-the-right-customers, staženo 2026-12-17
