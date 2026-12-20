# Inkrementalita
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[14]
Kontext: Atribuce říká, komu reklama připsala zásluhu, ne kolik zákazníků by bez ní nepřišlo. Role potřebuje vědět, jakým testem se dá změřit skutečný přínos reklam (hlavně brandových kampaní) a který test je pro firmu s Prahou, Brnem a 60 tis. Kč týdně vůbec proveditelný.

## Pravidla a postupy
### Co je inkrementalita
- Inkrementální konverze = ty, které by bez reklamy nevznikly. Měří se porovnáním skupiny, která reklamu vidět mohla, s kontrolní skupinou, které byla záměrně odepřena; rozdíl je lift [12].
- Observační metody (modely nad běžnými daty z reklam) často nedají stejný výsledek jako randomizovaný experiment, ani s bohatými demografickými a behaviorálními daty. Gordon a kol. to ukázali na **15 experimentech** Facebooku v USA (**500 mil.** pozorování uživatel-experiment, **1,6 mld.** zobrazení) [13]. Základ viz příručka Výkonnostní reklamy.
### Google Conversion Lift
- Přístup přes obchodního zástupce Googlu (viz příručka Výkonnostní reklamy); po zpřístupnění se studie zakládá sama v záložce Lift studies [1].
- **Podle uživatelů:** minimální rozpočet **5 000 USD** na studii, aspoň **1 000 pozorovaných konverzí měsíčně**, aspoň jedna kompatibilní konverzní akce. Typy kampaní: Search, Display, Video, Demand Gen, App, Performance Max. Délka minimálně **7 dní**, doporučeno přes **14 dní** [1].
- Jistota se ukazuje v rozsahu 50–95 %; cíl je **90 %+**, 50–90 % je jen orientační výsledek [1].
- Google v roce 2025 začal postupně přecházet na **bayesovskou metodiku**: využívá historická data kampaní, takže stačí méně konverzí. Výsledek vyžaduje aspoň **150 konverzí v testovací a 65 v kontrolní skupině**; reportuje se od jistoty nad 50 %, s 80% intervalem věrohodnosti [2].
- **Podle geografie (beta):** jen studie holdback a go-dark, kampaně musí cílit na jednu zemi, jednotkou jsou Google Marketing Areas (GMA). Proveditelnost hodnotí High / Medium / Low a s Low Google nedoporučuje pokračovat [3].
### Geo testy
- Princip: v testovacích oblastech se změní útrata (vypnutí = go-dark, nová kampaň jen v části oblastí = holdback, navýšení = heavy-up), kontrolní běží beze změny [4].
- Google pro geo experimenty uvádí: data před testem aspoň **3× delší** než test; navýšení rozpočtu o víc než **20 %** spustí nové učení, které trvá typicky **4–5 dní** [4].
- Meridian GeoX (open-source od Googlu): minimum **10 oblastí** pro jednoduchý design, doporučeno 50 až 100+; vyžaduje **denní** data (týdenní neprojdou validací); typická délka 4 týdny, prodloužení na 6–8 týdnů snižuje minimální detekovatelný efekt; po testu 1–2 týdny dobíhání. Málo oblastí znamená slabou sílu testu nebo velký rozpočet [5].
- Starší knihovna Googlu **Matched Markets** je na GitHubu archivovaná (poslední změna 21. 8. 2025) [9].
- **GeoLift** (Meta, syntetická kontrola): repozitář facebookincubator/GeoLift k 16. 12. 2026 vrací 404 a dokumentace přesměrovává mimo veřejnou adresu [14]. Požadavky na data 🟡 z obecné znalosti, neověřeno.
- Praha a Brno jako test a kontrola jsou slabé srovnání: dvě oblasti jsou hluboko pod minimem 10 [5], liší se velikostí, cenami i sezónností, a jakákoli místní událost (konkurent, počasí, výpadek týmu) se nedá oddělit od efektu reklamy [produkt].
### Holdout
- Holdout = vypnutí kanálu nebo kampaně na čas a sledování poklesu. Lift testy Mety tvoří testovací a holdout skupinu samy a Meta doporučuje začít testem celého účtu; u některých testů ukáže minimální nebo doporučenou útratu [12]. 90% jistota viz příručka Výkonnostní reklamy.
- Rizika pro malou firmu: ztráta zakázek po dobu testu, na brand mezitím nastoupí konkurence, výsledek přebije sezóna (jaro, předvánoční úklidy), a krátký test nezachytí zpožděné objednávky [produkt].
### MMM: Meridian a Robyn
- **Meridian** (Google, zdarma, open-source): minimum **2 roky týdenních dat** pro model po oblastech a **3 roky** pro celostátní model [6]. U celostátního modelu jsou 2 roky (104 bodů) málo na spolehlivý odhad; při nedostatku dat sloučit kanály, ubrat proměnné, přidat oblasti nebo silnější priory [7].
- **Robyn** (Meta, MIT licence): minimálně **2 roky týdenních dat**, poměr **1 proměnná : 10 pozorování**; Meta silně doporučuje kalibrovat model výsledky experimentů [10][11]. Sám se popisuje jako vhodný pro inzerenty s bohatými daty [11].
- Pro firmu s 1–2 lety týdenních dat a 2 městy: 52–104 týdnů unese jen pár proměnných (Google Ads brand, Google Ads ostatní, Meta, sezóna, cena), takže MMM dá široké intervaly a malou přidanou hodnotu proti testu [6][7][10].
### Brandové kampaně ve výzkumu
- Blake, Nosko a Tadelis (eBay): reklamy na brandová klíčová slova **neměly měřitelný krátkodobý přínos**; u nebrandových slov reklama ovlivnila nové a občasné zákazníky, ale většinu útraty spotřebovali častí zákazníci, takže průměrná návratnost vyšla **záporná** [8].
- Přenos na malou firmu je omezený: eBay má obrovskou znalost značky a organiku na prvním místě. Malá úklidová firma s konkurencí přihazující na její jméno může z brandu reálně těžit, proto je to otázka k testu, ne k převzetí závěru [produkt].

## Jak to Měření a atribuce používá
- Jako první krok doporučí Meta Conversion Lift na úrovni účtu (randomizuje lidi, ne oblasti, takže jde i v jednom městě) [12][produkt]; Google Conversion Lift podle uživatelů nejspíš narazí na 1 000 konverzí měsíčně [1], ověřit přes obchodního zástupce [1][2].
- Pro brand v Google Ads navrhne časový test: 2 týdny brand zapnutý, 2 týdny vypnutý, 2 týdny zapnutý, a sleduje celkové nové zákazníky z rezervačního systému + kolik konkurentů se objeví na brand [produkt]. Plán jde majiteli ke schválení, sama v účtu nic nemění.
- Geo test Praha vs. Brno nedoporučí jako důkaz; nanejvýš jako orientační signál s výslovnou výhradou [5].
- MMM neodporučí, dokud firma nemá aspoň 2 roky čistých týdenních dat po městech a kanálech [6][10]; do té doby radí ukládat týdenní data už teď ve formátu pro Meridian [6].
- Každý výsledek testu zapíše jako **cenu za inkrementálního nového zákazníka** a porovná s CAC z platforem; rozdíl ukazuje, o kolik platformy přeceňují [produkt].

## Časté chyby
- Brát závěr eBay o brandu jako hotovou pravdu pro malou firmu [8].
- Vyhlásit vítěze lift testu pod 90 % jistoty [1].
- Pustit geo test se dvěma městy a výsledek prezentovat jako změřenou inkrementalitu [5].
- Holdout během sezónní špičky nebo kratší než doba, za kterou zákazníci objednávají [4].
- Stavět MMM nad rokem týdenních dat s deseti kanály a věřit jeho rozpočtovým doporučením [7][10].
- Měnit během testu rozpočty o víc než 20 %, čímž se rozjede nové učení [4].

## Zdroje
[1] Set up Conversion Lift based on users, Google Ads Help, bez data, https://support.google.com/google-ads/answer/12005564?hl=en, staženo 2026-12-16
[2] About Bayesian methodology in Conversion Lift, Google Ads Help, bez data, https://support.google.com/google-ads/answer/16627074?hl=en, staženo 2026-12-16
[3] Set up Conversion Lift based on geography, Google Ads Help, bez data, https://support.google.com/google-ads/answer/14097193?hl=en, staženo 2026-12-16
[4] Implement campaigns for geo experiments, Google Ads Help, bez data, https://support.google.com/google-ads/answer/18073432?hl=en, staženo 2026-12-16
[5] Meridian GeoX: FAQs, Google for Developers, bez data, https://developers.google.com/meridian/geox/faqs, staženo 2026-12-16
[6] Meridian: Collect and organize your data, Google for Developers, bez data, https://developers.google.com/meridian/docs/pre-modeling/collect-data, staženo 2026-12-16
[7] Meridian: Amount of data needed, Google for Developers, bez data, https://developers.google.com/meridian/docs/pre-modeling/amount-data-needed, staženo 2026-12-16
[8] Blake, Nosko, Tadelis: Consumer Heterogeneity and Paid Search Effectiveness: A Large-Scale Field Experiment, NBER Working Paper 20171 (2014), publikováno v Econometrica 83(1), 155–174, 2015, https://www.nber.org/papers/w20171, staženo 2026-12-16
[9] google/matched_markets (archivovaný repozitář), GitHub / Google, 2025-08-21, https://github.com/google/matched_markets, staženo 2026-12-16
[10] Analyst's guide to MMM, Robyn / Meta Marketing Science, bez data, https://facebookexperimental.github.io/Robyn/docs/analysts-guide-to-MMM/, staženo 2026-12-16
[11] facebookexperimental/Robyn, GitHub / Meta, bez data, https://github.com/facebookexperimental/Robyn, staženo 2026-12-16
[12] Best practices to get started with Experiments, Meta Business Help Center, bez data, https://www.facebook.com/business/help/2420136524735942?locale=en_US, staženo 2026-12-16
[13] Gordon, Zettelmeyer, Bhargava, Chapsky: A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook, Marketing Science 38(2), 193–225, 2019-03, https://pubsonline.informs.org/doi/10.1287/mksc.2018.1135, staženo 2026-12-16
[14] facebookincubator/GeoLift (repozitář nedostupný, HTTP 404), GitHub / Meta, bez data, https://github.com/facebookincubator/GeoLift, staženo 2026-12-16
