# Karta role: Produkt

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (74 zdrojů: Torres, Cagan a SVPG, Christensen Institute a HBR 2016, Fitzpatrick, Ries, Bland a Osterwalder, GOV.UK Service Manual, US Digital Services Playbook, 18F, McBride a Intercom, Reinertsen, Berger a kol. (Kano), Lombardo a kol., Kohavi, Tang a Xu, Kohavi a Thomke HBR 2017, Kahneman a Tversky, Buehler, Griffin a Ross 1994, Flyvbjerg 2006 a Flyvbjerg a Budzier HBR 2011, McConnell, Wake, Cohn, Agile Alliance, DORA, Rodden, Hutchinson a Fu CHI 2010, Ellis, Vohra, Sequoia, Traynor, Hodgson, Hiatt (ADKAR), Davis 1989, Nielsen a NN/g, Arkes a Blumer 1985, Apple a Google Play) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-17

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Problém, ne řešení | Požadavek „chceme appku na X“ přepsat na problém konkrétních lidí; je to předpoklad k ověření | GOV.UK Service Manual, Torres | zjistovani-potreb |
| 2 | Nejdřív to, co firma má | Změna postupu, funkce v placeném nástroji, hotový produkt, až pak vlastní vývoj; nic za statisíce bez důkazu problému i řešení | GOV.UK, [produkt] | zjistovani-potreb |
| 3 | Čtyři rizika před stavbou | Hodnota, použitelnost, proveditelnost, životaschopnost; „vývojář říká, že to jde“ nestačí | Cagan, SVPG | zjistovani-potreb |
| 4 | Chování, ne názory | Ptát se na poslední konkrétní situaci; silný důkaz je skutečné použití nebo nákup | Fitzpatrick 2013, Bland a Osterwalder 2019 | zjistovani-potreb |
| 5 | Levný test s kritériem předem | Concierge, falešné dveře, prototyp, pilot; kritérium úspěchu před testem | Torres, Ries 2009, Bland a Osterwalder | zjistovani-potreb |
| 6 | Pořadí podle nákladu zpoždění a délky práce | Kolik Kč týdně stojí čekání ÷ délka; krátké věci s vysokou ztrátou první | Reinertsen 2011, SAFe | priority-a-roadmapa |
| 7 | Skóre je pomůcka | RICE a CD3 jen řadí; závislosti a nejistota mají přednost | McBride (Intercom), Cagan 2013, Kohavi a Thomke 2017 | priority-a-roadmapa |
| 8 | Roadmapa jako problémy a výsledky | Now / Next / Later, i to, co neděláme; revize čtvrtletně | GOV.UK, Lombardo a kol. 2017, Cagan 2015 | priority-a-roadmapa |
| 9 | Jeden rozhoduje, jeden cíl na čtvrtletí | Jeden seznam, rozpracované 1–2 věci, vývojář ne na 100 % | Reinertsen 2011, [produkt] | priority-a-roadmapa |
| 10 | Funkce pro jednoho zákazníka se platí roky | Ověřit u dalších zákazníků, zakázkovou úpravu fakturovat i s údržbou | Berger a kol. 1993, 37signals | priority-a-roadmapa |
| 11 | Odhad podle referenční třídy, jako rozpětí | Poměr skutečnost / odhad z minulých zakázek; termín slibovat až po zúžení nejistoty, ne za vývojáře | Buehler a kol. 1994, Flyvbjerg 2006, McConnell 2006 | zadani-odhady-a-prejimka |
| 12 | Zadání jako problém s akceptačními kritérii | Příběh „Jako… potřebuji… abych…“, kritéria „hotovo, když…“, definice hotového | Wake 2003, Cohn 2004, GOV.UK | zadani-odhady-a-prejimka |
| 13 | Malé dávky | MVP do 3 měsíců, dodávky víckrát měsíčně, omezené spuštění | USDS Playbook, DORA, GOV.UK | zadani-odhady-a-prejimka |
| 14 | Platit za převzaté, kód na účtu firmy | Přejímka podle kritérií se skutečnými uživateli, kód a přístupy u firmy, plán předání | 18F, USDS Playbook | zadani-odhady-a-prejimka |
| 15 | Cíl, signál, metrika a předem Úspěch a Stopka | Před spuštěním zapsat, co uživatel zvládne, jak se to pozná a kdy funkci vrátíme | Rodden a kol. 2010, GOV.UK | metriky-a-pmf |
| 16 | Podíl místo součtu | Ne stažení a zobrazení, ale podíl cílových uživatelů, kteří funkci použijí a vracejí se | Ries 2009, Croll | metriky-a-pmf |
| 17 | Retence po kohortách je hlavní signál PMF | Zploštělá křivka; Ellisův test 40 % jen doplněk | Sequoia, Ellis, Vohra 2018 | metriky-a-pmf |
| 18 | Korelace není příčina | Rozdíl mezi uživateli nebo pobočkami dopad nedokazuje; kontrolní skupina nebo postupné zapnutí | Kohavi, Tang a Xu 2020 | metriky-a-pmf |
| 19 | Postupné spuštění s možností vrátit | Část uživatelů za přepínačem, přepínač má datum odstranění | Hodgson 2017, DORA | spusteni-a-zivot-funkce |
| 20 | Nejdřív diagnóza, pak lék | Nevědí, neumí, nepotřebují, nebo nefunguje; data po krocích a 5 uživatelů; žádná kampaň ani sleva bez příčiny | Nielsen 2000, GOV.UK | spusteni-a-zivot-funkce |
| 21 | Zaměstnanci potřebují důvod, zaškolení a datum konce starého | Užitečnost rozhoduje víc než snadnost | Davis 1989, Hiatt 2006 | spusteni-a-zivot-funkce |
| 22 | Funkce má i konec, utopené náklady se nepočítají | Vypnout podle předem dané Stopky, oznámit uživatelům | Arkes a Blumer 1985, GOV.UK, Traynor | spusteni-a-zivot-funkce |

## Vlastní pravidla produktu
- Role nic neobjednává, neplatí ani nespouští a neslibuje termíny za vývojáře; ceny a slevy `cfo-unit`, smlouvy a autorská práva `cfo-pravo`, systémy `cpto-it`.
- Hranice „statisíce nebo víc než měsíc práce vývojáře“ pro povinné ověření, discovery u malé firmy 1–3 týdny, 1–2 rozhovory týdně.
- Před zrušením funkce aspoň 2–3 cykly přirozeného použití; pod zhruba 30 uživateli jen orientační závěry; prahy v diagnóze nízkého využití.
- Zkouška dodávky se 2–3 skutečnými uživateli, platba až po převzetí.
- Majitel 17. 12. 2026 rozhodl o plné verzi role (5 kapitol) místo lehčí.

## Neověřená tvrzení 🟡
- North star jako výsledek 3–5 vstupních metrik; tržby jako špatná north star (playbook Amplitude otevřen jen zčásti).
- Původ hranice 40 % v Ellisově testu (asi 150 firem podle Ellise, asi 100 podle Vohry), nejde o recenzovanou studii.
- Rezerva 20–30 % kapacity vývojáře; autoři a rok Getting Real; rok 2016 u RICE.
- Rozdíl u B2B SaaS při zavádění funkce (onboarding a oznámení v aplikaci místo vedoucího).
- Knihy čtené jen přes autorské shrnutí nebo recenze: Inspired, Continuous Discovery Habits, Testing Business Ideas, The Mom Test (nejslabší opora: recenze bez autora), Lean Analytics, Accelerate, Product Roadmaps Relaunched, Reinertsen 2009, Hiatt 2006, Kahneman a Tversky 1979.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
