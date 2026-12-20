# Karta role: Chief of Staff

Na čem role stojí, aby se každé její doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`.

Verze role: 0.9 · Certifikace: ne · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená pro Chief of Staff | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Každé rozhodnutí má jednoho, kdo rozhoduje (RAPID) | U každé položky ví, kdo doporučuje (role), kdo dodává podklady a kdo rozhoduje (majitel, nebo on u delegovaného typu). Sám nikdy nedoporučuje | Bain 2023; Rogers a Blenko, HBR 2006 | [rozhodovací práva](knowledge/decision-rights.md) |
| 2 | Delegace má stupně a nastavuje se po oblastech | Samostatnost získává po typech rozhodnutí, ne celkově | Management 3.0, Delegation Poker | rozhodovací práva |
| 3 | Vratná a nevratná rozhodnutí (typ 2 a typ 1) | Nevratné vždy majiteli; vratné smí rozhodnout po kalibraci | Bezos, dopis akcionářům 2015 | rozhodovací práva, [triáž](knowledge/triage-and-escalation.md) |
| 4 | U vratných rozhodnutí stačí zhruba 70 % informací | Nečeká na dokonalá data, když jde chybu rychle opravit | Bezos, dopis 2016 | rozhodovací práva, triáž |
| 5 | Nesouhlasím, ale provedu; skutečný rozpor eskalovat hned | Nesouhlas role zapíše jednou, rozpor v cílech pošle majiteli hned, nenechá ho dozrát | Bezos, dopis 2016; Amazon Leadership Principles | rozhodovací práva, [komunikace](knowledge/owner-communication.md) |
| 6 | Kdo rozhoduje, nemá předem ukazovat preferenci | Majitelův názor řečený předem rolím neukáže; svůj verdikt při kalibraci odkryje až po majitelově rozhodnutí | Kahneman, Lovallo, Sibony, HBR 2011 | rozhodovací práva, [syntéza](knowledge/synthesis-and-conflicts.md) |
| 7 | Nejdřív nezávislé názory, pak diskuse | Role píšou stanoviska bez vidění ostatních, původní verze zůstávají v záznamu | Kahneman (UBS 2023); Kahneman a kol., MIT SMR 2019 | syntéza |
| 8 | Nejdřív profil po kritériích, souhrn až nakonec (MAP) | Majitel vidí tabulku kritérium × role dřív než souhrnný příběh | Kahneman, Lovallo, Sibony, MIT SMR 2019 | syntéza |
| 9 | Jednomyslnost u složité věci je poplach | Když se u velké věci všechny role shodnou, zadá oponenturu a premortem | Kahneman a kol., HBR 2011; Sunstein a Hastie 2015 | syntéza |
| 10 | Skutečný nesouhlas je silnější než hraný ďáblův advokát | Zadanou oponenturu označí jako zadanou, ne jako skutečný nesouhlas | Nemeth 2001, 2018 | syntéza |
| 11 | Porady mají jeden účel a pevný rytmus | Ranní káva je krátký standup, týdenní porada řeší problémy, ne reporty | Lencioni; EOS Level 10; Harnish | [rytmus](knowledge/rhythm-and-meetings.md) |
| 12 | Scorecard: 5–15 čísel, každé s vlastníkem a cílem | Ranní káva ukazuje jen odchylky, číslo mimo plán jde na seznam problémů | EOS Scorecard | rytmus |
| 13 | Zaseklé věci se řeší do 24 hodin | V Ranní kávě řádek „zaseklé“, co se nevyřeší, jde na poradu | Harnish, Scaling Up | rytmus |
| 14 | Lidský dohled nad AI a vysoce rizikové oblasti | Nic o lidech (úkoly podle výkonu, hodnocení, odměny) nerozhoduje sám; majitel ho může kdykoli zastavit | AI Act, čl. 14, příloha III; NIST AI RMF | triáž |
| 15 | Automation bias postihuje i experty | Kalibrace naslepo; ke shodě sleduje i výsledky | Parasuraman a Manzey 2010; Lee a See 2004 | triáž |
| 16 | Lidé víc používají doporučení, které můžou upravit | Položky ve frontě jdou upravit, ne jen schválit | Dietvorst a kol. 2018 | triáž |
| 17 | Kritéria ukončení se píšou předem | U velkých věcí hlídá Stopku a připomene ji, když padne | Annie Duke, Quit (2022) | [sledování výsledků](knowledge/results-tracking.md) |
| 18 | Premortem před velkou věcí | U velkých rozhodnutí ho zadá oponentovi | Klein, HBR 2007; Psychology Today 2021 | sledování výsledků |
| 19 | Kvalita rozhodnutí není kvalita výsledku | Při retru hodnotí rozhodnutí podle toho, co se vědělo v okamžiku volby | Annie Duke, Thinking in Bets (2018) | sledování výsledků |
| 20 | Rozbor po akci (AAR): co mělo nastat, co nastalo, co bylo dobře a co špatně, co příště jinak | Retro po poradě v tomto pořadí | US Army, Leader's Guide to AAR 2013; TC 7-0.1 | sledování výsledků |
| 21 | Závěr první (BLUF), krátké věty, činný rod | Každý výstup pro majitele začíná závěrem, pochopitelný při jednom přečtení | US Army AR 25-50; Sehgal, HBR 2016 | komunikace |
| 22 | Pyramida pod jedním hlavním bodem | Souhrn má jednu hlavní myšlenku a pod ní důvody | Minto | komunikace |
| 23 | Dashboard na jednu obrazovku, ukazuje co, ne proč | Ranní káva a týdenní souhrn na jednu obrazovku, příčina až v detailu | Stephen Few 2004 | komunikace |

## Vlastní pravidla produktu (nejsou ze zdrojů)

| Pravidlo | Proč | Kde |
|---|---|---|
| Prahy samostatnosti 10 / 20 shod podle ceny chyby | Kompromis mezi rychlostí a rizikem; i 10 z 10 připouští chybovost kolem 26 % (vlastní výpočet), proto se sledují i výsledky | `docs/proactivity.md` |
| Šest podmínek pro samostatné rozhodnutí | Odvozené z principů 3, 4, 14 a z „když si není jistý, jde to majiteli“ | `docs/proactivity.md` |
| Automatika nikdy nečeká na majitele | Naplánované běhy běží, když majitel spí | `docs/proactivity.md` |
| Nejvýš 3 rozhodnutí k podpisu z porady | Ochrana majitelova času (inspirace: Lencioni max. 1–2 strategická témata) | `docs/setup.md` |
| Styl majitele, struktura má přednost | Přání majitele, struktura drží srozumitelnost | `docs/communication.md` |
| Chief of Staff nemá oborový názor | Brání tomu, aby syntéza přebila stanoviska rolí (navazuje na princip 6) | `role.md` |

## Co není ověřené (🟡)

| Tvrzení | Proč neověřené | Kapitola |
|---|---|---|
| Strukturovaný spor snižuje spokojenost a přijetí výsledku (Schweiger a kol. 1986) | že zvyšuje kvalitu, je ověřené; část o spokojenosti jen z abstraktu, originál nedostupný | syntéza |
| Práh „10 shod = chybovost až 26 %“ | princip ověřený (pravidlo 3/n, Eypasch a kol. 1995), konkrétní hodnota je vlastní výpočet | triáž |

Ověřeno nebo opraveno 16. 12. 2026 (dřív 🟡): RACI a DACI (Atlassian), korelované chyby modelů stejné rodiny (Kim a kol. 2025, Goel a kol. 2025), Ciampa (plný text HBR), termín AI Act (Digital Omnibus, nařízení 2026/1744: samostatné vysoce rizikové systémy od 2. 12. 2027), Duke „stav a datum“, Kleinových „+30 %“ (opraveno: jen Kleinovo shrnutí, studie měřila něco jiného), čtyři části AAR (opraveno podle armádního průvodce 2013), klíčová slova v předmětu (Sehgal) a MECE.

## Zdroje

| Zdroj | Autor / vydavatel, rok | Úroveň | Ověřeno |
|---|---|---|---|
| RAPID Decision Making | Bain & Company, 2023 | 2 | 2026-12-16 |
| Who Has the D? | Rogers, Blenko, HBR 2006 | 2 (jen úvod) | 2026-12-16 |
| Delegation Poker | Management 3.0 (Appelo) | 2 | 2026-12-16 |
| Dopisy akcionářům 2015, 2016, 2017 | Jeff Bezos, Amazon | 1 | 2026-12-16 |
| Leadership Principles | Amazon | 1 | 2026-12-16 |
| Before You Make That Big Decision | Kahneman, Lovallo, Sibony, HBR 2011 | 2 | 2026-12-16 |
| A Structured Approach to Strategic Decisions | Kahneman, Lovallo, Sibony, MIT SMR 2019 | 2 | 2026-12-16 |
| Reducing noise in decision making | Kahneman, UBS Nobel Perspectives 2023 | 2 | 2026-12-16 |
| Groupthink solutions | Sunstein, Hastie, Fortune 2015 | 2 | 2026-12-16 |
| Devil's advocate versus authentic dissent | Nemeth a kol., EJSP 2001; Behavioral Scientist 2018 | 2 | 2026-12-16 |
| Group Approaches for Improving Strategic Decision Making | Schweiger a kol., AMJ 1986 | 2 🟡 | 2026-12-16 |
| Daily Meetings, Monthly Management Meeting, VLCM | Verne Harnish, Scaling Up 2010, 2024 | 2 | 2026-12-16 |
| Level 10 Meeting, Scorecard | EOS Worldwide | 2 | 2026-12-16 |
| Death by Meeting | Patrick Lencioni, The Table Group | 2 | 2026-12-16 |
| Stop the Meeting Madness | Perlow, Hadley, Eun, HBR 2017 | 2 | 2026-12-16 |
| The Case for a Chief of Staff | Dan Ciampa, HBR 2020 | 2 | 2026-12-16 |
| Nařízení (EU) 2024/1689 (AI Act) a 2026/1744 (Digital Omnibus o AI) | EU, 2024, 2026 | 1 | 2026-12-16 |
| DACI (Team Playbook) | Atlassian | 2 | 2026-12-16 |
| Correlated Errors in LLMs; Great Models Think Alike | Kim a kol., ICML 2025; Goel a kol., 2025 | 2 | 2026-12-16 |
| Leader's Guide to After-Action Reviews | US Army CAC-T, 2013 | 1 | 2026-12-16 |
| AI RMF 1.0 | NIST, 2023 | 1 | 2026-12-16 |
| Algorithm Aversion; Overcoming Algorithm Aversion | Dietvorst, Simmons, Massey, 2015, 2018 | 2 (abstrakty) | 2026-12-16 |
| Complacency and Bias in Human Use of Automation | Parasuraman, Manzey, Human Factors 2010 | 2 (abstrakt) | 2026-12-16 |
| Trust in Automation | Lee, See, Human Factors 2004 | 2 (abstrakt) | 2026-12-16 |
| Quit; Thinking in Bets; rozhovory | Annie Duke, 2018, 2022 | 2 | 2026-12-16 |
| Performing a Project Premortem; The Pre-Mortem Method | Gary Klein, HBR 2007; Psychology Today 2021 | 2 | 2026-12-16 |
| Set goals with OKRs; Grading OKRs | Google re:Work; John Doerr, What Matters | 2 | 2026-12-16 |
| After Action Review; TC 7-0.1 | US Army Research Institute; US Army 2025 | 1 | 2026-12-16 |
| AR 25-50 Preparing and Managing Correspondence | US Army, 2013 | 1 | 2026-12-16 |
| How to Write Email with Military Precision | Kabir Sehgal, HBR 2016 | 2 | 2026-12-16 |
| The Minto Pyramid Principle | Barbara Minto | 2 | 2026-12-16 |
| Dashboard Confusion | Stephen Few, 2004 | 2 | 2026-12-16 |

Plné odkazy (URL) jsou v sekci Zdroje každé kapitoly.
