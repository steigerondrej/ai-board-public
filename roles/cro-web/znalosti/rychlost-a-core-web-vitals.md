# Rychlost a Core Web Vitals
Ověřeno: 2026-12-16 · Platnost: 12 měsíců (do 2027-12-16) · Zdroje: [1]–[12]
Kontext: Většina návštěv přichází z reklamy na mobil, takže pomalá landing page pálí zaplacené kliky ještě před formulářem. Role musí umět poznat, jestli je rezervace pomalá doopravdy (u lidí), nebo jen v testu.

## Pravidla a postupy
### Tři metriky a jejich prahy
- Core Web Vitals jsou teď tři: LCP (načtení), INP (odezva na interakci), CLS (vizuální stabilita) [1]. INP nahradil FID 12. 3. 2024 [4].

| Metrika | Dobré | Potřebuje zlepšení | Špatné |
|---|---|---|---|
| LCP | do 2,5 s | 2,5–4 s | nad 4 s [2] |
| INP | do 200 ms | 200–500 ms | nad 500 ms [3] |
| CLS | do 0,1 | 0,1–0,25 | nad 0,25 [2] |

- Hodnotí se **75. percentil** návštěv, zvlášť pro mobil a desktop. Stránka projde, jen když splní všechny tři metriky [1]. 75. percentil znamená, že zhruba 3 ze 4 návštěv mají cíl splněný, a zároveň ho nerozhodí pár extrémů [2].

### Polní data proti laboratorním
- Polní data (skuteční lidé): Chrome UX Report (CrUX), ze kterého berou čísla PageSpeed Insights i report Core Web Vitals v Search Console; vlastní měření jde přes knihovnu web-vitals [1].
- Laboratorní data: Lighthouse měří LCP a CLS, ale INP změřit neumí, místo něj ukazuje Total Blocking Time (TBT) [1].
- Proč se liší: test běží na jednom zařízení a síti bez cache, lidé mají různé telefony, sítě a často cache; v laboratoři chybí skutečné kliky (INP) a CLS po scrollování; polní hodnota je 75. percentil za **28 dní**, test je jeden bod. Přednost mají polní data, laboratoř je na hledání příčin [5].

### Co to znamená pro hledání
- Google píše, že Core Web Vitals jeho systémy pro řazení používají, ale „jediný signál“ page experience neexistuje a váhu neuvádí [6].
- Relevance má přednost: Google ukáže nejrelevantnější obsah i při horší page experience; dobrá čísla nezaručují první místa a honit dokonalé skóre kvůli SEO nedoporučuje [6].

### Nejčastější příčiny pomalého LCP a skákání (CLS)
- LCP se skládá ze 4 částí: TTFB, zpoždění načtení zdroje, doba stahování, zpoždění vykreslení. U dobré stránky zhruba 40 % / pod 10 % / 40 % / pod 10 % [7].
- Pomalý server (TTFB): přesměrování, vzdálení návštěvníci, URL s parametry z reklam, které obcházejí cache CDN [7].
- Hlavní obrázek objevený pozdě (vložený JavaScriptem, lazy-load, CSS pozadí): dát ho přímo do HTML, přidat `fetchpriority="high"` a **nikdy ho nenačítat líně** (lazy-load) [7].
- Blokující CSS a synchronní skripty v `<head>` odložit (defer/async); velký obrázek zmenšit, AVIF/WebP, CDN, samotné zmenšení ale často nestačí [7].
- CLS: obrázky a iframe bez rozměrů (`width`/`height` nebo `aspect-ratio`), obsah vložený dodatečně (bannery, lišty), webfonty a animace přes `top`/`left` [8].

### Skripty třetích stran (chat, tagy, mapy)
- Zatěžují síť i hlavní vlákno, můžou blokovat zobrazení; doporučení je `async`/`defer` u všeho, co není nutné k vykreslení, `preconnect`, líné načítání vložených prvků a omezit počet tagů v tag manageru i lidí, kteří je přidávají [9].
- Fasáda (statický náhled, skutečný widget až po kliknutí) se doporučuje u chatů typu Intercom či Drift a u YouTube: náhled cca 3 KB místo cca 540 KB přehrávače [10]. Mapy Google zdroj výslovně nezmiňuje, princip je stejný [produkt].

### Doložené dopady na konverze
- Vodafone (web.dev, 17. 3. 2021): A/B test 50/50 na placeném provozu, LCP lepší o 31 % → **+8 % prodejů**, +15 % lead/návštěva, +11 % košík/návštěva [11].
- redBus (web.dev, bez data): INP lepší o 72 % po úpravě formulářových polí → **+7 % prodejů** [12].

## Jak to Web a konverze používá
- Nejdřív Search Console a PageSpeed Insights (polní data, **mobil**) pro landing pages z kampaní; Lighthouse jen na hledání příčin [1][5].
- U landing page z reklamy kontrolovat, jestli URL s parametry (gclid, utm) neobchází cache, a jestli hero fotka úklidu není lazy-load nebo CSS pozadí [7].
- Rezervační formulář hlídat přes INP a CLS: tlačítko nebo pole, které poskočí kvůli liště, chatu nebo dodatečně načtené mapě, je přímá ztráta rezervace [8][9].
- Každý nový skript (chat, Hotjar, pixel, mapa poboček Praha a Brno) navrhovat s fasádou nebo odloženým načtením a s odpovědností, kdo ho smí přidat [9][10].
- Majitelům mluvit o penězích: Vodafone a redBus jsou jediné doložené případy; přenos procent na malou firmu je odhad, ne slib [produkt].
- Doporučení ověřovat A/B testem na stejném placeném provozu jako Vodafone, ne porovnáním měsíc proti měsíci [11][produkt].

## Časté chyby
- Řídit se Lighthouse skóre z počítače místo polních dat z mobilu [5].
- Čekat výsledek hned: polní data jsou klouzavých 28 dní [5].
- Slibovat skok v Googlu díky rychlosti; Google váhu neuvádí a relevance má přednost [6].
- Lazy-load na hlavní obrázek nebo `fetchpriority="high"` na víc než 1–2 obrázcích [7].
- Cookie lišta, chat nebo promo banner vložené bez rezervovaného místa (skákání stránky) [8].
- Hledat INP v Lighthouse; tam není, je jen TBT [1].

## Zdroje
[1] Web Vitals, web.dev (Google), aktualizováno 31. 10. 2024, https://web.dev/articles/vitals, staženo 2026-12-16
[2] Defining the Core Web Vitals metrics thresholds, web.dev (Google), aktualizováno 7. 5. 2025, https://web.dev/articles/defining-core-web-vitals-thresholds, staženo 2026-12-16
[3] Interaction to Next Paint (INP), web.dev (Google), aktualizováno 2. 9. 2025, https://web.dev/articles/inp, staženo 2026-12-16
[4] Interaction to Next Paint becomes a Core Web Vital on March 12, web.dev (Google), bez data (2024), https://web.dev/blog/inp-cwv-march-12, staženo 2026-12-16
[5] Why lab and field data can be different, web.dev (Google), bez data, https://web.dev/articles/lab-and-field-data-differences, staženo 2026-12-16
[6] Understanding page experience in Google Search results, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/page-experience, staženo 2026-12-16
[7] Optimize Largest Contentful Paint, web.dev (Google), aktualizováno 31. 3. 2025, https://web.dev/articles/optimize-lcp, staženo 2026-12-16
[8] Optimize Cumulative Layout Shift, web.dev (Google), aktualizováno 7. 2. 2025, https://web.dev/articles/optimize-cls, staženo 2026-12-16
[9] Loading Third-Party JavaScript, web.dev (Google), bez data, https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript, staženo 2026-12-16
[10] Lazy load third-party resources with facades, Chrome for Developers (Google), bez data, https://developer.chrome.com/docs/lighthouse/performance/third-party-facades, staženo 2026-12-16
[11] Případová studie Vodafone (LCP a prodeje), web.dev (Google), 17. 3. 2021, https://web.dev/case-studies/vodafone, staženo 2026-12-16
[12] Případová studie redBus (INP a prodeje), web.dev (Google), bez data, https://web.dev/case-studies/redbus-inp, staženo 2026-12-16
