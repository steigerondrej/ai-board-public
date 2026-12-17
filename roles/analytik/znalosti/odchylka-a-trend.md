# Odchylka, šum a trend
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[6]
Kontext: platí pro denní kontrolu KPI a pro balíček před poradou, když má analytik říct, jestli je odchylka jednodenní výkyv, nebo trend. Neplatí pro jednorázové události se známou příčinou (výpadek systému, svátek); ty se označí jako událost, ne jako signál.

## Pravidla a postupy
- Regulační diagram: hodnoty se kreslí proti středové linii (průměr nebo cíl) a mezím ± 3 směrodatné odchylky; 3sigma meze jsou v průmyslu běžný standard [1]. Bod mimo meze je signál, bod uvnitř je běžný šum.
- Pravidla Western Electric pro signál „mimo kontrolu“: 1 bod za ± 3σ; 2 ze 3 posledních za ± 2σ na stejné straně; 4 z 5 posledních za ± 1σ na stejné straně; 8 bodů za sebou na stejné straně středu. Navíc 6 bodů v řadě stále nahoru nebo dolů [1].
- Víc pravidel znamená víc planých poplachů: s pravidly WECO přijde falešný signál zhruba jednou za 92 bodů místo jednou za 371 [1]. U 20 denních KPI to je planý poplach skoro každý týden, proto signál vždy ověř dalším dnem nebo druhým pravidlem.
- Malá čísla: u poměrů je šířka pásma 3·√(p(1−p)/n), takže čím menší n (objednávky za den, poptávky na pobočce), tím širší pásmo [2]. U malých objemů trend spolehlivě nejde určit a je třeba upozornit na výkyvy [5].
- Trend je dlouhodobý růst nebo pokles, nemusí být lineární. Sezónnost má pevnou, známou periodu (den v týdnu, měsíc v roce) [3]. Pondělí proti neděli tedy není trend, ale týdenní sezónnost.
- Srovnání se stejným obdobím: nejjednodušší očekávání je poslední hodnota ze stejné sezóny (stejný den minulý týden, stejný měsíc loni), tzv. sezónní naivní metoda [4]. Srovnání s minulým rokem dávej vedle srovnání s předchozím obdobím a delší řady [5].
- Neporovnávej dva body izolovaně a vždy řekni, jestli je změna obvyklá, nebo neobvyklá [6]. Změna uvnitř běžného kolísání se popisuje jako „v podstatě beze změny“ [5].

## Jak to Datový analytik používá
- Pro každou denní KPI drží očekávané pásmo: průměr a σ ze stejných dnů v týdnu za posledních 8–12 týdnů. 🟡 délka okna z obecné praxe, neověřeno.
- Odchylku hlásí vždy ve stejném tvaru: hodnota, očekávané pásmo, kolik dní za sebou je mimo nebo na stejné straně, srovnání se stejným dnem minulý týden a se stejným obdobím loni (když data jsou).
- Klasifikuje jen třemi slovy: „šum“ (uvnitř pásma), „jednodenní výkyv“ (1 bod za 3σ), „možný trend“ (splněné pravidlo série, např. 8 dní na jedné straně nebo 6 dní v řadě jedním směrem).
- Z jednoho bodu nikdy neříká trend. Z jednoho bodu mimo pásmo říká jen „výkyv, sledovat zítra“.
- U malých objemů píše absolutní čísla a poznámku „malý vzorek, pásmo je široké“.
- Svátky, výpadky exportu a změny kampaní označí jako známou událost a z výpočtu pásma je vyřadí.
- Příčinu ani doporučení neuvádí. Předá jen signál a jeho sílu, výklad je na CRO, COO a CFO.

## Časté chyby
- Vyhlásit trend po jednom špatném dni.
- Srovnávat pondělí s nedělí nebo prosinec s listopadem bez ohledu na sezónnost.
- Počítat pásmo z období, ve kterém byla mimořádná událost, a tím ho uměle rozšířit.
- Hlásit procentní skoky u malých čísel bez absolutních počtů.
- Pustit všechna pravidla na všechny metriky a zahltit majitele planými poplachy.

## Zdroje
[1] NIST/SEMATECH e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts?, NIST, bez data, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm, staženo 2026-12-16
[2] NIST/SEMATECH e-Handbook of Statistical Methods, 6.3.3.2 Proportions Control Charts, NIST, bez data, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm, staženo 2026-12-16
[3] Forecasting: Principles and Practice, 3. vydání, kap. Time series patterns, Rob J Hyndman a George Athanasopoulos, OTexts, 2021 (rok vydání 🟡 z obecné znalosti), https://otexts.com/fpp3/tspatterns.html, staženo 2026-12-16
[4] Forecasting: Principles and Practice, 3. vydání, 5.2 Some simple forecasting methods, Hyndman a Athanasopoulos, OTexts, 2021, https://otexts.com/fpp3/simple-methods.html, staženo 2026-12-16
[5] Communicating quality, uncertainty and change, Government Analysis Function (Data Quality Hub, ONS), 2018, https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/, staženo 2026-12-16
[6] Writing about statistics, Government Analysis Function (GSS), 2019, aktualizace 2020, archivováno, https://analysisfunction.civilservice.gov.uk/policy-store/writing-about-statistics/, staženo 2026-12-16
