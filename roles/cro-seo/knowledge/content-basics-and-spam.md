# Základy: jak Google funguje, užitečný obsah a spam
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[14]
Kontext: Úklidová firma soutěží o lidi, kteří hledají „úklid bytu Praha“ nebo „mytí oken Brno“. Role musí vědět, co Google odměňuje, co trestá a jak číst Search Console, jinak bude radit podle mýtů.

## Pravidla a postupy
### Jak Google funguje
- Tři kroky: procházení (Googlebot stahuje stránky, najde je přes odkazy a sitemapy), indexování (rozbor obsahu, seskupení podobných stránek, výběr kanonické verze) a zobrazení výsledků (řazení podle relevance a kvality, roli hraje poloha, jazyk a zařízení hledajícího) [1].
- Google nebere peníze za častější procházení ani lepší pozici a nezaručuje, že stránku projde, zaindexuje nebo ukáže, ani když web splňuje Search Essentials [1].
- Google stránku vykreslí a spustí JavaScript, takže vidí i obsah, který se objeví až po skriptu [1].
### Užitečný obsah pro lidi
- Google odměňuje obsah psaný hlavně pro lidi: původní informace, vlastní zkušenost, jasný účel, čtenář odchází s pocitem, že ví dost [2].
- Varovné znaky obsahu „pro vyhledávač“: hodně témat naráz v naději, že něco zabere, silná automatizace, shrnování cizích textů bez přidané hodnoty, změna data jen kvůli dojmu čerstvosti [2].
- Google nemá preferovaný počet slov [2].
- E-E-A-T (zkušenost, odbornost, autorita, důvěryhodnost; nejdůležitější je důvěra) není samostatný faktor řazení. Je to rámec pro hodnotitele kvality; ti ověřují, jestli algoritmy vrací dobré výsledky, ale pozice neovlivňují a jejich data se do řazení přímo nepoužívají [2].
- Rámec „Kdo, Jak, Proč“: kdo text napsal (pravdivý podpis, žádné vymyšlené profily ani AI fotky), jak vznikl (přiznat automatizaci, kde to čtenář čeká), proč vznikl (pomoct lidem, ne manipulovat pozice) [2].
### AI obsah
- Vhodné použití AI není proti pravidlům, Google hodnotí kvalitu, ne způsob výroby. Automatizace s hlavním cílem manipulovat pozice je spam [4]. AI se nemá uvádět jako autor [4].
- AI výstupy včetně title, meta description, strukturovaných dat a alt textů je potřeba před publikací ručně ověřit; hromada stránek bez přidané hodnoty může spadnout pod scaled content abuse [3].
- Novinky: od 15. 5. 2026 Google výslovně uvádí, že spam policies platí i pro odpovědi generativní AI; 1. 10. 2026 aktualizoval návod k AI obsahu podle pokynů pro hodnotitele [14].
### Spam
- Scaled content abuse: hodně stránek s malou hodnotou kvůli pozicím, ať je vyrobí AI, scraping, nebo přeskládání a přeložení cizích textů [5].
- Doorway abuse: víc stránek nebo domén cílených na jednotlivá města či regiony, které jen posílají lidi na jedno místo [5]. Landing pages pro Prahu a Brno proto musí mít skutečně odlišný obsah.
- Site reputation abuse: cizí obsah na webu kvůli jeho reputaci (např. sponzorované recenze půjček na vzdělávacím webu); posuzuje se, jestli obsah sedí kvalitou a vzhledem ke zbytku webu [5]. V EEA (tedy i v ČR) za to Google neuděluje manuální opatření, takové stránky jen může hodnotit odděleně od domény [5][9]; úprava pro EEA je z 28. 8. 2026 [14].
- Expired domain abuse: koupě propadlé domény a její využití hlavně kvůli pozicím, s malou hodnotou pro lidi [5].
- Link spam: placení penězi, zbožím nebo službou za odkaz (i „produkt za recenzi s odkazem“), advertoriály s odkazy předávajícími hodnotu, nadměrné výměny odkazů, automatické linkbuildingové služby, nekvalitní katalogy [5]. Placený odkaz je v pořádku s rel="sponsored" (preferované) nebo rel="nofollow" [5][6]; rel="ugc" patří ke komentářům a fórům [6].
- Porušení hlídají automatické systémy, lidé (manuální opatření) a hlášení uživatelů; následkem je nižší pozice nebo vyřazení z výsledků [5].
### Core updates a propad
- Široké změny systémů řazení několikrát ročně, necílí na konkrétní weby, oznamují se na Search Status Dashboardu; vedle nich běží menší neohlášené core updates [7].
- Po propadu: počkat na konec rolloutu a pak aspoň týden, porovnat v Search Console týden po s týdnem před. Pokles z 2. na 4. místo neřešit, z 4. na 29. rozebrat; projít web podle otázek o užitečném obsahu, ideálně i nezávislýma očima [7].
- Zotavení: něco se projeví za pár dní, potvrzení dlouhodobé užitečnosti může trvat několik měsíců; když se nic nestane, často až s dalším core update. Rychlá oprava neexistuje, mazání obsahu je až poslední možnost [7].
- Core updates podle dashboardu: 13. 3. 2025 (cca 14 dní), 30. 6. 2025 (17), 11. 12. 2025 (18), 27. 3. 2026 (12), 21. 5. 2026 (12), 10. 11. 2026 (14) a „December 2026 core update“ se startem 24. 11. 2026, k 16. 12. bez uvedené délky (zřejmě běží) [8]. 🟡 Dva core updaty v rozmezí dvou týdnů jsou neobvyklé, při dalším kole učení ověřit na dashboardu. Spam updates: 26. 8. 2025, 24. 3., 24. 6., 18. 8., 24. 9. a 8. 12. 2026 [8].
### Manuální opatření
- Uděluje je člověk z Googlu za porušení spam policies; jsou v Search Console v přehledu Manuální opatření a ve zprávách. Typy: nepřirozené odkazy, tenký obsah, problém se strukturovanými daty, skrytý text a další [9].
- Opravit je třeba všechny dotčené stránky (částečná oprava nevrátí ani část pozic), pak Request Review s popisem problému, kroků a výsledku; kontrola trvá dny až týdny, u odkazů déle [9].
### Search Console: výkon
- Kliky = prokliky z výsledků na web, zobrazení = kolikrát se web ukázal, CTR = kliky / zobrazení [10]. Opakovaný klik na stejný odkaz se počítá jednou; kliky a zobrazení se připisují kanonické URL [11].
- Pozice = nejvyšší místo, kde se web pro dotaz ukázal; průměrná pozice je průměr těchto hodnot (2 a 3 dá 2,5). Karusel zabírá jednu pozici. Graf bere nejvyšší výsledek celého webu, tabulka nejvyšší výsledek dané URL nebo řádku [10][11].
- Zobrazení se počítá, i když člověk k odkazu nescrolloval; výjimkou jsou karusely, rozbalovací prvky a nekonečný scroll [11].
- Anonymizované dotazy: vzácné dotazy a dotazy s osobními údaji v tabulce chybí, proto součet řádků nesedí s celkem v grafu; tabulka ukáže max. 1 000 řádků (API víc) [12]. Data bývají za 2–3 dny, den se počítá podle kalifornského času [12]. Uchování dat 16 měsíců 🟡 z obecné znalosti, neověřeno.
- Od 16. 6. 2025 se do součtů započítává i AI Mode; 1. 12. 2026 Google přidal tipy k novému reportingu generativní AI v Search Console [14].
- Proč nesedí s GA4: chybějící tag, nesouhlas s cookies, jiné časové pásmo (SC jede v pacifickém čase), atribuce, SC hlásí jen kanonické URL, GA4 vyřazuje boty, SC počítá i PDF. Malé rozdíly jsou normální, sledují se trendy [13].

## Jak to SEO a obsah používá
- Každý návrh článku nebo landing page projde otázkami „Kdo, Jak, Proč“ [2]: u úklidu to znamená vlastní fotky, reálné ceny, postupy z praxe a podepsaného autora z firmy.
- Stránky Praha a Brno doporučuje jen s obsahem, který se opravdu liší (lokality, dostupnost, tým, reference z města), jinak hrozí doorway abuse [5].
- AI smí psát koncepty, ale role vždy doporučí lidskou kontrolu faktů, title a meta description [3]; nikdy nenavrhne hromadné generování stránek „úklid + každá čtvrť“.
- Při propadu nejdřív zkontroluje dashboard a manuální opatření, pak porovná týdny v Search Console podle postupu Googlu [7][8][9].
- Spolupráce s blogery a katalogy doporučí jen s rel="sponsored" u placených odkazů [6].
- U Seznamu platí vlastní pravidla; tahle kapitola stojí jen na Googlu [produkt].

## Časté chyby
- Brát E-E-A-T jako skóre, které jde „zvednout“ autorským boxem; je to rámec hodnotitelů, ne faktor řazení [2].
- Panikařit uprostřed core update a přepisovat web; Google radí počkat na konec a aspoň týden [7].
- Přepisovat datum u starých článků bez změny obsahu [2].
- Kupovat „balíčky zpětných odkazů“ nebo propadlé domény [5].
- Sčítat řádky dotazů v Search Console a čekat, že sednou s celkem, nebo chtít, aby SC a GA4 ukazovaly stejná čísla [12][13].
- Opravit manuální opatření jen na části stránek a hned žádat o kontrolu [9].

## Zdroje
[1] In-depth guide to how Google Search works, Google Search Central, bez data, https://developers.google.com/search/docs/fundamentals/how-search-works, staženo 2026-12-16
[2] Creating helpful, reliable, people-first content, Google Search Central, bez data, https://developers.google.com/search/docs/fundamentals/creating-helpful-content, staženo 2026-12-16
[3] Google Search's guidance on using generative AI content on your website, Google Search Central, bez data, https://developers.google.com/search/docs/fundamentals/using-gen-ai-content, staženo 2026-12-16
[4] Google Search's guidance about AI-generated content, Google Search Central Blog, 2023-02-08, https://developers.google.com/search/blog/2023/02/google-search-and-ai-content, staženo 2026-12-16
[5] Spam policies for Google web search, Google Search Central, bez data, https://developers.google.com/search/docs/essentials/spam-policies, staženo 2026-12-16
[6] Qualify your outbound links to Google, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links, staženo 2026-12-16
[7] Google Search's core updates and your website, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/core-updates, staženo 2026-12-16
[8] Google Search Status Dashboard: Ranking incident history, Google, průběžně, https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history, staženo 2026-12-16
[9] Manual actions report, Search Console Help, bez data, https://support.google.com/webmasters/answer/9044175, staženo 2026-12-16
[10] Performance report (Search results), Search Console Help, bez data, https://support.google.com/webmasters/answer/7576553, staženo 2026-12-16
[11] What are impressions, position, and clicks?, Search Console Help, bez data, https://support.google.com/webmasters/answer/7042828, staženo 2026-12-16
[12] Search Console Help: data v přehledech a rozdíly oproti jiným nástrojům, Google, bez data, https://support.google.com/webmasters/answer/96568, staženo 2026-12-16
[13] Using Search Console and Google Analytics data for SEO, Google Search Central, bez data, https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console, staženo 2026-12-16
[14] Latest Google Search documentation updates, Google Search Central, průběžně (záznamy 2025–2026), https://developers.google.com/search/updates, staženo 2026-12-16
