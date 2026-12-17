# GA4 a UTM: odkud zákazník přišel
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[14]
Kontext: Měření a atribuce musí umět říct, jestli rezervace úklidu přišla z Google Ads, z Mety, nebo odjinud, a vysvětlit, proč se čísla v GA4, v Ads a v rezervačním systému nikdy úplně neshodují.

## Pravidla a postupy
### Model událostí a klíčové události
- GA4 sbírá všechno jako události. Jsou čtyři druhy: automaticky sbírané (běží hned po instalaci), rozšířené měření (jen když je zapnuté), doporučené (předepsané názvy a parametry) a vlastní, které se mají zakládat až tehdy, když nic jiného nesedí [5].
- Jedno odeslání dat má limit 16 KB, události se posílají v dávkách nejvýš po 20 [5].
- Klíčová událost je událost označená jako důležitá pro byznys, standardní property jich unese nejvýš **30** (Analytics 360 **50**). Označuje se hvězdičkou v Admin > Events, potřeba je role Editor; nová událost s rovnou zapnutým „Mark as key event“ chce roli Marketer [4].
- 🟡 Z obecné znalosti, neověřeno: přejmenování „konverzí“ v GA4 na „klíčové události“ proběhlo v roce 2024; slovo „konverze“ teď v GA4 znamená akci použitou pro Google Ads. Jak klíčovou událost dostat do Ads jako konverzi: viz příručka Výkonnostní reklamy.

### UTM parametry
- GA4 čte `utm_id`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content` a `utm_source_platform`. `utm_creative_format` a `utm_marketing_tactic` GA4 zatím v přehledech nezobrazuje [1].
- Vždy vyplnit aspoň `utm_source`, `utm_medium` a `utm_campaign`; chybějící parametry končí v přehledech jako „(not set)“ [1].
- Hodnoty rozlišují velká a malá písmena: `google` a `Google` jsou pro GA4 dva různé zdroje [1].

### Výchozí skupiny kanálů a „Unassigned“
- Paid Social při ručním značení: zdroj odpovídá seznamu sociálních sítí a medium odpovídá regexu `^(.*cp.*|ppc|retargeting|paid.*)$` (tedy `cpc`, `paid_social` apod.) [2].
- Organic Social: zdroj je sociální síť, nebo medium `social`, `social-media`, `sm` apod. Email: zdroj nebo medium `email`/`e-mail`. Referral: medium `referral`, `app` nebo `link` [2].
- Google Ads s automatickým tagováním padá do Paid Search (kampaně Search) nebo Cross-network (Performance Max, Demand Gen, Smart, Local) [2].
- Unassigned = žádné pravidlo nesedí [2]. Typické příčiny „(not set)“: chybí událost `session_start` (Google tag se nespouští triggerem „Initialization“), neúplné nebo chybné UTM, nepropojený účet Google Ads, posílání událostí po odmítnutí souhlasu, parametr `srsltid` bez referreru Googlu [3].

### gclid, přesměrování, platební brány, víc domén
- Automatické tagování přidá k prokliku z reklamy parametr GCLID a uloží ho do cookie Analytics. Při přesměrování musí GCLID dojít až na cílovou stránku [6].
- V GA4 má automatické tagování přednost před ručním UTM a přepínač pro opak neexistuje [6].
- Rozdíl prokliky v Ads proti relacím v GA4 způsobí hlavně: přesměrování, které ztratí parametry, odchod před načtením tagu, víc prokliků v jedné relaci, neplatné prokliky (Ads je odfiltruje, GA4 ne), vypnuté auto-tagování, záložky s gclid a přepisovací pravidla serveru [7].
- Platební brána, ze které se zákazník vrací na web, se zapíše do „List unwanted referrals“ (Admin > Data streams > Configure tag settings), max. **50** domén na stream; GA4 pak k událostem přidá `ignore_referrer=true`. Vlastní domény GA4 vylučuje sama [9].
- Cross-domain: všechny domény musí mít tag se stejným ID „G-“; GA4 přidá do odkazu parametr `_gl`. Ten se ztratí při přesměrování, při navigaci přes JavaScript nebo když jiný skript zastaví propagaci kliknutí [10].

### Retence, prahy, vzorkování, modelování
- Retence uživatelských a událostních dat je 2, nebo 14 měsíců (360 i 26/38/50). Týká se jen průzkumů (explorations) a trychtýřů, standardní přehledy neomezuje. Prodloužení platí i pro už nasbíraná data [11]. 🟡 Výchozí hodnota jsou 2 měsíce (obecná znalost, na stránce neuvedeno).
- Prahy dat skrývají řádky s demografií a s hledanými výrazy, když je málo uživatelů; nastavit nejdou, pomáhá delší období [12].
- Vzorkování nastává při dotazu nad **10 milionů** událostí ve standardní property [13].
- Modelování dat bez souhlasu potřebuje aspoň **1 000 událostí denně** s `analytics_storage='denied'` po **7 dní** a **1 000 uživatelů denně** se souhlasem v 7 z posledních 28 dní, a i pak není zaručené. Zobrazí se při identitě přehledů „Blended“ [14].

### Proč se čísla neshodují
- Google Ads připisuje konverzi ke dni prokliku, ne ke dni konverze; pro srovnání s vlastním systémem použít sloupec „All conv. (by conv. time)“. Data se dotahují 24–48 hodin a rozdíl proti GA4 až kolem **20 %** je podle Googlu normální kvůli jiným atribučním modelům [8].

## Jak to Měření a atribuce používá
- Doporučí jednu konvenci UTM pro všechno mimo Google Ads [produkt]: vše malými písmeny, bez diakritiky, pomlčky místo mezer. `utm_source` = `facebook` / `instagram` / `newsletter` / `letak`; `utm_medium` = `paid_social` (Meta), `email`, `sms`, `qr`, `referral`; `utm_campaign` = `rrrr-mm_mesto_sluzba` (např. `2027-03_brno_myti-oken`); `utm_content` = označení kreativy; `utm_id` = ID kampaně z Meta.
- Google Ads nechá na automatickém tagování a ručně ho nedoplňuje, protože GA4 by UTM stejně přebil gclid [6]. Meta reklamy UTM mít musí [produkt]; 🟡 bez nich se v GA4 typicky ukážou jako referral nebo organic social z facebook.com či instagram.com (obecná znalost, neověřeno).
- Rezervační formulář má ukládat do skrytých polí `utm_*` a `gclid`, aby šla každá rezervace v interním systému spárovat se zdrojem; párování rezervací zpět do Ads viz příručka Výkonnostní reklamy (offline import) [produkt].
- Jednou měsíčně porovná tři čísla: rezervace v systému, klíčovou událost `rezervace` v GA4 a konverze v Ads „by conv. time“. Rozdíl do 20 % bere jako normální [8], nad 20 % hledá příčinu (souhlas, přesměrování, zdvojený tag) [produkt].
- U malé úklidové firmy počítá s tím, že modelování v GA4 skoro jistě nenaskočí (pod 1 000 uživatelů denně) [14] a že prahy budou skrývat demografii; rozhoduje proto podle delších období a podle interního systému [produkt].
- Doporučí nastavit retenci na 14 měsíců, aby šla porovnat sezóna (jarní úklidy) rok proti roku v průzkumech [11].

## Časté chyby
- UTM na interních odkazech webu (banner „Objednat úklid“ s `utm_source=web`), který rozbije původní zdroj návštěvy [produkt].
- Smíšená velikost písmen (`Facebook`, `facebook`, `FB`), takže jeden kanál je ve třech řádcích [1].
- Medium pro placenou Metu typu `social` nebo `facebook_ads`: první spadne do Organic Social, druhé do Unassigned [2].
- Přesměrování z `http` nebo z adresy bez `www`, které zahodí gclid i UTM [6][7].
- Platební brána nebo externí rezervační doména bez nastavení: rezervace se pak připíše jako referral z brány [9][10].
- Srovnávání sloupce „Conversions“ v Ads s denními rezervacemi v systému, bez ohledu na datum prokliku [8].

## Zdroje
[1] URL builders: Collect campaign data with custom URLs, Google Analytics Help, bez data, https://support.google.com/analytics/answer/10917952, staženo 2026-12-16
[2] Default channel group, Google Analytics Help, bez data, https://support.google.com/analytics/answer/9756891, staženo 2026-12-16
[3] What the value (not set) means in your reports, Google Analytics Help, bez data, https://support.google.com/analytics/answer/13504892, staženo 2026-12-16
[4] Mark events as key events, Google Analytics Help, bez data, https://support.google.com/analytics/answer/13128484, staženo 2026-12-16
[5] About events, Google Analytics Help, bez data, https://support.google.com/analytics/answer/9322688, staženo 2026-12-16
[6] About auto-tagging, Google Ads Help, bez data, https://support.google.com/google-ads/answer/3095550, staženo 2026-12-16
[7] Clicks and Sessions Discrepancy for Google Ads and Google Analytics: Troubleshoot, Google Analytics Help, bez data, https://support.google.com/analytics/answer/14452452, staženo 2026-12-16
[8] Understand your conversion tracking data, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6270625, staženo 2026-12-16
[9] Identify unwanted referrals, Google Analytics Help, bez data, https://support.google.com/analytics/answer/10327750, staženo 2026-12-16
[10] Set up cross-domain measurement, Google Analytics Help, bez data, https://support.google.com/analytics/answer/10071811, staženo 2026-12-16
[11] Data retention, Google Analytics Help, bez data, https://support.google.com/analytics/answer/7667196, staženo 2026-12-16
[12] [GA4] About Data Thresholds, Google Analytics Help, bez data, https://support.google.com/analytics/answer/9383630, staženo 2026-12-16
[13] About data sampling, Google Analytics Help, bez data, https://support.google.com/analytics/answer/13331292, staženo 2026-12-16
[14] [GA4] Behavioral modeling for consent mode, Google Analytics Help, bez data, https://support.google.com/analytics/answer/11161109, staženo 2026-12-16
