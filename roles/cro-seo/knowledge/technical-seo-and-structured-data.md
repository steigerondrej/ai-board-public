# Technické SEO a strukturovaná data
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[15]
Kontext: Nejlepší článek o úklidu nepomůže, když ho Google nezaindexuje, vybere jinou verzi stránky nebo ukáže nevhodný titulek. Role musí umět poznat technickou chybu a říct vývojáři, co přesně opravit.

## Pravidla a postupy
### Indexování
- robots.txt řídí procházení, ne indexování: zablokovaná stránka se může do výsledků dostat; na vyřazení z indexu slouží noindex [8]. Noindex jde dát jako meta tag nebo HTTP hlavičku X-Robots-Tag (funguje i pro PDF) [1].
- Noindex funguje, jen když stránka není blokovaná v robots.txt, jinak ho Googlebot nepřečte a stránka se může ukázat, když na ni vedou odkazy [1].
- Sitemap: malé weby (cca do 500 stránek) s dobrým prolinkováním ji nutně nepotřebují; odeslání nezaručuje procházení ani indexování [2]. Limit 50 000 URL / 50 MB na soubor 🟡 z obecné znalosti, neověřeno.
- Canonical je preferovaná verze ze stejných či podobných stránek. Přesměrování a rel="canonical" jsou silné signály, zařazení do sitemapy slabý; bez určení vybere Google sám a sám rozhoduje, co je duplicita [3]. Na kanonikalizaci nepoužívat robots.txt ani noindex [3].
- Přesměrování: 301 a 308 jsou trvalá (cíl se stane kanonickým a ukazuje se ve výsledcích), 302, 303 a 307 dočasná (ve výsledcích zůstává původní URL). Přednost mají serverová přesměrování, JavaScript jen v nouzi [4]. Jak dlouho redirecty držet: 🟡 z obecné znalosti (aspoň rok), neověřeno.
### Mobil a rychlost
- Google indexuje a řadí podle mobilní verze. Doporučuje responzivní web; na mobilu musí být stejný obsah, nadpisy, title, meta description a strukturovaná data jako na desktopu. Obsah v záložkách a akordeonech je v pořádku, ale Google neklikne ani nepíše, aby obsah načetl [5].
- Rychlost a Core Web Vitals: viz příručka Web a konverze.
### URL a interní odkazy
- URL ze srozumitelných slov v jazyce publika, slova oddělená pomlčkami (ne podtržítky), minimum parametrů; URL rozlišují velká a malá písmena; ne-ASCII znaky (diakritiku) v odkazech kódovat [6]. Pasáž o pomlčkách Google upřesnil 23. 10. 2026 [13].
- Google spolehlivě prochází jen odkazy <a href>. Každá důležitá stránka má mít odkaz aspoň z jedné jiné stránky webu. Text odkazu popisný a stručný, ne „klikněte zde“, bez nacpaných klíčových slov [7].
### Title a meta description
- Každá stránka má mít vlastní popisný a stručný <title>, bez opakování klíčových slov a šablonovitého textu. Délkový limit není, ve výsledcích se zkrátí podle šířky zařízení [8].
- Google může ukázat jiný titulek (z h1, og:title, textů odkazů atd.), hlavně když je title poloprázdný, zastaralý, nepřesný nebo skoro stejný na víc stránkách. Ručně to změnit nejde, úprava se projeví za dny až týdny [8].
- Snippet Google skládá hlavně z obsahu stránky, meta description použije, když stránku popisuje lépe. Má být unikátní pro každou stránku, bez seznamu klíčových slov, délkový limit nemá. Ovládání: nosnippet, max-snippet, data-nosnippet [9].
### Strukturovaná data
- LocalBusiness: povinné name a address; doporučené geo (aspoň 5 desetinných míst), openingHoursSpecification, telephone, url, priceRange; použít co nejkonkrétnější podtyp. Může pomoct ke knowledge panelu s otevírací dobou a recenzemi [10]. Konkrétní podtyp pro úklidovou firmu 🟡 neověřeno, zkontrolovat na schema.org.
- Service (schema.org): „služba poskytovaná organizací“, vlastnosti areaServed (Praha, Brno), provider, serviceType, offers, hasOfferCatalog [15]. Že Google pro Service nemá vlastní rich výsledek: 🟡 z obecné znalosti, neověřeno; Rich Results Test testuje jen typy podporované Googlem [14].
- FAQ: od 8. 8. 2023 Google FAQ výsledky ukazoval jen u známých vládních a zdravotnických webů [12]; od 7. 5. 2026 se v Googlu neukazují vůbec a 15. 6. 2026 Google dokumentaci odstranil [13]. Nepoužívaná strukturovaná data neškodí, není nutné je mazat [12].
- Další zrušené typy: 9. 9. 2025 course info, estimated salary, learning video, special announcement, vehicle listing; 5. 11. 2025 practice problem a dataset [13].
- Self-serving reviews: když firma kontroluje recenze sama o sobě, stránky s LocalBusiness nebo Organization nemají nárok na hvězdičky. Recenze v těchto typech jsou jen pro weby, které hodnotí jiné firmy [10][11].
- Recenze musí být na stránce viditelné, nesmí se agregovat z jiných webů, zvýhodněné recenze se musí přiznat [11]. 15. 1. 2025 Google doporučil přijímat jen hodnocení s komentářem a jménem autora, 24. 7. 2026 přidal pravidlo proti falešným a nepřiznaným placeným recenzím [13].
- Rich Results Test kontroluje strukturovaná data (JSON-LD, RDFa, Microdata) pro typy podporované Googlem, živou URL nebo vložený kód; výchozí je smartphone. Google nezaručuje, že se výsledek ukáže jako v náhledu [14].
### Kanibalizace a vícejazyčnost
- Kanibalizace klíčových slov: v ověřených zdrojích Google pojem nepoužívá. Pravidlo palce: jeden záměr hledání = jedna hlavní stránka, ostatní na ni odkazují [produkt]. Skoro stejné stránky řeší canonical nebo 301 [3][4].
- Vícejazyčnost (třeba anglická verze pro cizince): řeší se značkami hreflang, každá verze odkazuje na sebe i na ostatní 🟡 z obecné znalosti, v této kapitole neověřeno.

## Jak to SEO a obsah používá
- Při auditu nejdřív ověří, že klíčové landing pages (úklid domácnosti, kanceláří, mytí oken × Praha, Brno) nejsou v robots.txt ani noindex a mají správný canonical [1][3].
- Doporučí LocalBusiness pro každou pobočku zvlášť s vlastní adresou a otevírací dobou [10] a Service pro jednotlivé služby s areaServed [15].
- Nedoporučí přidávat hvězdičky z vlastních recenzí ani z widgetu do LocalBusiness [11]; recenze patří na Firmy.cz a Google profil firmy [produkt].
- FAQ sekce na stránkách nechá kvůli lidem a dotazům, ale nebude slibovat FAQ výsledky v Googlu [13].
- Pro každou stránku navrhne vlastní title a meta description s městem a službou, bez skládání klíčových slov [8][9].
- Při změně URL (např. nový web) vždy dodá tabulku 301 přesměrování starých adres na nové [4].

## Časté chyby
- Blokovat stránku v robots.txt a čekat, že zmizí z Googlu, nebo k tomu ještě přidat noindex, který Google nepřečte [1].
- Kopírovat stránku Praha na Brno se záměnou názvu města; Google vybere jednu jako kanonickou [3].
- Používat 302 u trvalé změny adresy [4].
- Schovat na mobilu obsah, který je na desktopu [5].
- Spoléhat na to, že Google použije přesně zadaný title nebo meta description [8][9].
- Brát zelený Rich Results Test jako záruku hvězdiček nebo jiného rich výsledku [14].

## Zdroje
[1] Block Search indexing with noindex, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/block-indexing, staženo 2026-12-16
[2] Learn about sitemaps, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview, staženo 2026-12-16
[3] How to specify a canonical URL with rel="canonical" and other methods, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls, staženo 2026-12-16
[4] Redirects and Google Search, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/301-redirects, staženo 2026-12-16
[5] Mobile site and mobile-first indexing best practices, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing, staženo 2026-12-16
[6] URL structure best practices for Google Search, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/url-structure, staženo 2026-12-16
[7] Link best practices for Google, Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/links-crawlable, staženo 2026-12-16
[8] Influencing your title links in search results, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/title-link, staženo 2026-12-16
[9] Control your snippets in search results, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/snippet, staženo 2026-12-16
[10] Local business (LocalBusiness) structured data, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/structured-data/local-business, staženo 2026-12-16
[11] Review snippet (Review, AggregateRating) structured data, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/structured-data/review-snippet, staženo 2026-12-16
[12] Changes to HowTo and FAQ rich results, Google Search Central Blog, 2023-08-08 (aktualizace 2023-09-14), https://developers.google.com/search/blog/2023/08/howto-faq-changes, staženo 2026-12-16
[13] Latest Google Search documentation updates, Google Search Central, průběžně (záznamy 2025–2026), https://developers.google.com/search/updates, staženo 2026-12-16
[14] Rich Results Test, Search Console Help, bez data, https://support.google.com/webmasters/answer/7445569, staženo 2026-12-16
[15] Service, schema.org, bez data, https://schema.org/Service, staženo 2026-12-16
