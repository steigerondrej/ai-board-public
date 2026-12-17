# Atribuční modely
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[14]
Kontext: Google Ads, GA4 a Meta každý počítá konverze jinak, takže stejná objednávka úklidu může být ve třech reportech třikrát, nebo v žádném. Role musí vědět, co který model a okno započítává, aby uměla čísla porovnat s rezervačním systémem a neplatila dvakrát za jednoho zákazníka.

## Pravidla a postupy
### Google Ads
- Google Ads dnes podporuje jen dva modely: **data-driven** (výchozí pro většinu konverzních akcí) a **last click** [1].
- Data-driven rozděluje zásluhy podle historických dat účtu a funguje pro každou konverzní akci bez ohledu na objem. Google ale doporučuje aspoň **200 konverzí a 2 000 interakcí za 30 dní**; s menšími daty model funguje, jen méně přesně [2]. Pokrývá Search (včetně Shopping), YouTube, Display a Demand Gen [2].
- Pravidlové modely (first click, lineární, time decay, position-based) Google ohlásil ke zrušení **6. 4. 2023**, od **poloviny července 2023** je u nových konverzí nejde vybrat [3]. Konverzní akce, které je používaly, Google převedl na data-driven [1]. V GA4 zmizely **v listopadu 2023** [8].
- Konverzní okno: výchozí **30 dní** po kliku, nastavitelné 1–90 dní podle zdroje; engaged-view (video) výchozí **3 dny**, view-through výchozí **1 den**. Google doporučuje okno aspoň 7 dní. Změna okna platí jen dopředu, zpětně se nic nepřepočítá [4].
- Hlavní sloupce konverzí se v Google Ads počítají **k datu kliku, ne k datu konverze**. Kdo klikl minulý týden a objednal tento týden, spadne do minulého týdne [5]. Sloupce „Conversions (by conv. time)“ ukazují datum konverze a slouží k porovnání s jinými systémy (data od března 2019) [5].
- Zpracování trvá **24–48 hodin**; proti nástrojům třetích stran je běžný rozdíl **až 20 %** kvůli jiným modelům [5]. Konverze se mohou dopsat až **90 dní** po kliku [7]. Google Ads počítá jen konverze, kterým předcházela interakce s reklamou ze stejného účtu [7].
### Zpoždění konverze (conversion lag)
- Segment Conversions > **Days to conversion** rozdělí konverze do až 19 řádků podle doby od kliku [6].
- Pro report zpoždění má období končit **aspoň 30 dní zpátky** (nebo víc, je-li okno delší). Čerstvá data vypadají hůř, protože část lidí ještě nekonvertovala, ale útrata je už celá, takže cena za konverzi vychází vyšší [6].
### GA4
- Modely v GA4: **data-driven**, **paid and organic last click** (= cross-channel last non-direct click) a **Google paid channels last click** (když v cestě není klik z Google Ads, spadne na paid and organic last click) [9][10].
- Přímé návštěvy (direct) zásluhu nedostávají nikdy, výjimkou je cesta složená jen z direct návštěv [9].
- Lookback window: pro akviziční události (first_visit, first_open) výchozí **30 dní** (volitelně 7), pro ostatní klíčové události výchozí **90 dní** (volitelně 30 nebo 60) [8].
- Změna reportovacího modelu platí **i zpětně**, změna lookback window **jen dopředu** [8][10].
- „Channels that can receive credit“: **Google paid channels** připisuje webové konverze exportované do Google Ads jen placeným kanálům Googlu, **Paid and organic** i organice. Výchozí stav: v reportech Google Ads je Google paid, v reportech GA4 paid and organic [8]. Změna platí dopředu a pro všechny propojené účty Google Ads [8].
### Meta
- Okna a view-through viz příručka Výkonnostní reklamy. Aktuálně: proklik 1 nebo 7 dní, zobrazení 1 den, nově i **engage-through 1 den** (kliky mimo odkaz, u videa 5 s přehrání); proklik už počítá jen **kliky na odkaz** a část účtů jede ještě na staré verzi [11].
- Meta má tři modely: **standard**, **incremental** a **custom** (vlastní atribuce z externího nástroje) [11]. Incremental attribution optimalizuje a reportuje jen konverze, které podle modelu strojového učení reklama skutečně způsobila [12].
- Incremental jde zapnout u cílů Prodej, Interakce a Potenciální zákazníci, s konverzí na webu a cílem maximalizovat počet nebo hodnotu konverzí. Nejdou s ním bid controls a model nejde po spuštění změnit, je potřeba nová kampaň [13].
- Výsledky sad reklam s různými modely nejdou porovnávat v jedné tabulce; Meta sama radí hodnotit výkon v externím nástroji, pokud ho firma má [11].
- V Ads Insights API přestala Meta od **12. 1. 2026** vracet okna 7d_view a 28d_view; zůstává proklik 1, 7 a 28 dní, engaged view 1 den a zobrazení 1 den [14].
### Proč součet platforem nesedí a samoreportovaná atribuce
- Každá platforma si připisuje konverze po svém: Google podle kliku na svou reklamu [7], Meta navíc i po zobrazení [11]. Zákazník, který viděl reklamu na Instagramu a pak klikl na Google, je tak v obou reportech. Součet platforem je proto horní mez, ne realita [produkt].
- Otázka „Jak jste se o nás dozvěděli?“ ve formuláři zachytí to, co pixely nevidí (doporučení, leták, auto s logem, zobrazení reklamy bez kliku). Je nepřesná (lidé si pamatují poslední nebo nejvýraznější dotek), takže slouží jako třetí pohled vedle platforem a GA4, ne jako pravda [produkt].

## Jak to Měření a atribuce používá
- Jediná pravda o nových zákaznících je rezervační systém. Každý týden porovná **první objednávky nových zákazníků** se součtem konverzí Google Ads + Meta; poměr nad 1,0 znamená dvojí počítání a role ho hlásí jako „nafouknutí platforem“ [produkt].
- Porovnává jen stejné období podle data konverze: v Google Ads sloupec „by conv. time“ [5], v systému datum vytvoření objednávky. Poslední 2–3 dny nehodnotí kvůli 24–48h zpoždění [5].
- Jednou za čtvrtletí si stáhne Days to conversion [6]. Když většina objednávek přijde do 1–2 dnů od kliku, stačí týdenní hodnocení; když se táhne přes týden, doporučí hodnotit kampaně až po 7+ dnech [produkt].
- Doporučí přidat do rezervačního formuláře povinné pole „Jak jste se o nás dozvěděli?“ (Google, Instagram/Facebook, doporučení, jiné) a sledovat ho jen u nových zákazníků [produkt].
- U malého objemu (desítky až nízké stovky konverzí měsíčně) bere data-driven v Google Ads jako méně přesný, protože je pod doporučením 200 konverzí za 30 dní [2]; větší váhu dává srovnání se systémem.
- Incremental attribution v Metě doporučí jen jako test v samostatné kampani vedle standardní, protože model nejde změnit a čísla se nedají přímo srovnat [11][13].

## Časté chyby
- Sčítat konverze z Google Ads a Mety a vydávat to za počet nových zákazníků [produkt].
- Porovnávat Google Ads (datum kliku) s rezervačním systémem (datum objednávky) a divit se rozdílu v posledním týdnu [5][7].
- Měnit reportovací model v GA4 a nevědět, že se přepíše i historie, takže starší reporty přestanou sedět [8].
- Vyhodnocovat kampaň z dat posledních 2–3 dnů, kdy ještě nedoběhlo zpoždění konverzí [6].
- Porovnávat v Metě sady reklam se standardní a inkrementální atribucí v jedné tabulce [11].
- Brát odpovědi „Jak jste se o nás dozvěděli?“ doslova a škrtat podle nich kanály bez testu [produkt].

## Zdroje
[1] About attribution models, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6259715?hl=en, staženo 2026-12-16
[2] About data-driven attribution, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6394265?hl=en, staženo 2026-12-16
[3] New features & announcements (oznámení z 2023-04-06 a 2023-06-21), Google Ads Help, 2023, https://support.google.com/google-ads/announcements/9048695?hl=en, staženo 2026-12-16
[4] About conversion windows, Google Ads Help, bez data, https://support.google.com/google-ads/answer/3123169?hl=en, staženo 2026-12-16
[5] Understand your conversion tracking data, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6270625?hl=en, staženo 2026-12-16
[6] Find out how long it takes for your customers to convert, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6239119?hl=en, staženo 2026-12-16
[7] Data discrepancies: Factors and troubleshooting, Google Ads Help, bez data, https://support.google.com/google-ads/answer/7457111?hl=en, staženo 2026-12-16
[8] Select attribution settings, Google Analytics Help, bez data, https://support.google.com/analytics/answer/10597962?hl=en, staženo 2026-12-16
[9] Get started with attribution, Google Analytics Help, bez data, https://support.google.com/analytics/answer/10596866?hl=en, staženo 2026-12-16
[10] Change the reporting attribution model for key events, Google Analytics Help, bez data, https://support.google.com/analytics/answer/16291112?hl=en, staženo 2026-12-16
[11] About attribution models and attribution settings, Meta Business Help Center, bez data, https://www.facebook.com/business/help/460276478298895?locale=en_US, staženo 2026-12-16
[12] About incremental attribution, Meta Business Help Center, bez data, https://www.facebook.com/business/help/2366718460372682?locale=en_US, staženo 2026-12-16
[13] How to use incremental attribution in Meta Ads Manager, Meta Business Help Center, bez data, https://www.facebook.com/business/help/644554008179419?locale=en_US, staženo 2026-12-16
[14] Ads Insights API Metric Availability Updates, Meta for Developers, 2025-10-16, https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/, staženo 2026-12-16
