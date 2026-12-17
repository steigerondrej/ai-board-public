# Meta Ads: cíle, publika, kreativa a měření
Ověřeno: 2026-12-16 · Platnost: 3 měsíce (do 2027-03-16) · Zdroje: [1]–[18]
Kontext: malé české firmy s rozpočtem 20–200 tis. Kč měsíčně, reklama do EU (GDPR, souhlas s cookies). Doplňuje kapitoly o learning phase, rozpočtu, atribuci a konsolidaci, ty tu nejsou. Neplatí pro politické reklamy (v EU zakázané, [4]) a do detailu ani pro app kampaně.

## Pravidla a postupy
### Cíl kampaně, místo konverze, výkonnostní cíl
- Ads Manager má 6 zjednodušených cílů: Povědomí, Návštěvnost, Interakce, Potenciální zákazníci (Leads), Propagace aplikace, Prodej (Sales) [1]. Starý cíl „Konverze“ už není: konverze na webu se dělají přes Leads (web, app) nebo Sales (web, app, Messenger, WhatsApp) [1].
- Nastavení má tři vrstvy: cíl kampaně (celkový výsledek), místo konverze (web, formulář, chat, hovor) a výkonnostní cíl (na co systém skutečně optimalizuje doručení) [1]. O výsledku rozhoduje výkonnostní cíl a zvolená událost, ne název cíle.
- Formulář přímo ve FB/IG (instant form): cíl Leads, místo konverze Instant forms. Kombinace „Website and instant forms“ pošle člověka tam, kde spíš konvertuje, ale umí jen „Maximize number of leads“ a událost Lead; optimalizace na kvalitní leady („qualified leads“) jde jen se samostatným místem konverze [18]. Jde zapnout filtr kvality (ověření přes SMS) [18].
- Rezervace termínu na webu: cíl Leads, místo konverze Website, optimalizace na standardní událost Schedule (rezervace návštěvy) nebo Lead; online platba: cíl Sales s událostí Purchase [1][9]. Volba Schedule u rezervací je doporučení produktu, Meta ji výslovně nepředepisuje.
- 🟡 z obecné znalosti, neověřeno: cíl už spuštěné kampaně nejde změnit, nová kampaň = nové učení.

### Pixel, Conversions API, události
- Meta doporučuje redundantní nastavení: stejné události posílat pixelem z prohlížeče i přes Conversions API (CAPI) ze serveru, CAPI zachytí, co pixel ztratí [7]. Cíl: poměr pokrytí událostí CAPI k pixelu aspoň **75 %** (Events Manager, event coverage) [7].
- Deduplikace: shodné event_name a pixelové eventID = event_id v CAPI; duplikát Meta zahodí, když přijde do **48 hodin** od prvního; záložní párování přes fbp nebo external_id funguje hlavně, když dorazí dřív prohlížeč [8]. Bez deduplikace se konverze počítají dvakrát [7].
- Event Match Quality (EMQ): skóre do **10** u serverových událostí; zlepší ho víc zákaznických parametrů (e-mail, telefon, IP, jméno), client_user_agent je povinný u webových událostí, external_id a event_id posílat u všech [10]. Data jen se zákonným oprávněním a souhlasy [7]. Události posílat v reálném čase [7].
- Standardní události (17), mimo jiné Lead, Schedule, Contact, SubmitApplication, CompleteRegistration, Purchase [9]. Vlastní události (název do 50 znaků) a vlastní konverze (pravidla nad URL v Events Manageru, max **100 na reklamní účet**, lze na ně optimalizovat) [11]. Parametry value a currency jsou povinné u nákupu a u optimalizace na hodnotu [11].
- Optimalizace na hodnotu (Maximize value of conversions) chce událost s hodnotou a měnou a na webu aspoň **100 konverzí s 5 různými hodnotami za 14 dní**; zpřístupnění trvá i několik týdnů [12].

### Publika
- Advantage+ audience: **kontroly** jsou tvrdá hranice (lokalita, minimální věk, vyloučená vlastní publika, jazyky); **návrhy** jsou měkké (věk, pohlaví, detailní cílení, zahrnutá vlastní publika) a reklama může jít i mimo ně, nikdy mimo kontroly. Příklad Meta: návrh „ženy“ se může doručit i mužům [3].
- Lokalitu systém nepřekročí, pokud nezaškrtnete „Reach more people likely to respond“ [3]. Tvrdé omezení věku, pohlaví nebo zájmů: volba „Further limit“ a odškrtnout „Use as a suggestion“ [3]. Publika, která nemají reklamu vidět nikdy (zaměstnanci, stávající klienti), patří do nastavení reklamního účtu [3].
- Kampaně ve speciální kategorii Advantage+ audience nemají [3].

### Umístění a kreativa
- Advantage+ placements: systém kupuje nejlevnější příležitosti napříč umístěními, ne nejnižší cenu v každém. Vypnout „drahé“ umístění může celek zhoršit (příklad Meta: 9 výsledků za 27 USD proti 8 za 26 USD) [13].
- Poměry stran: feed 1:1 a 4:5 (obrázek do FB feedu 4:5, do IG feedu 1:1), Stories, Status a Reels **9:16**, carousel 1:1, Audience Network 9:16 [14]. Až 10 obrázků nebo videí v jedné reklamě; chybějící poměry systém doplní ořezem nebo AI, ořezy a safe zone zkontrolovat; ořez sám nezastaví doručení, na to slouží opt-out umístění [14].
- Advantage+ creative: kolem 30 vylepšení (část generativní AI: text, pozadí, animace, hudba, překlady, titulky); mění média i text „při zachování hlavního sdělení“, některá jsou zapnutá defaultně, jdou kdykoli vypnout i hromadně [15]. Speciální kategorie a regulované obory nemusí mít AI funkce [15].
- Flexibilní formát: víc obrázků, videí a textů v jedné reklamě, formát volí systém; max 5 textů na typ; jen cíle Sales a Propagace aplikace [16]. 🟡 dynamic creative zde neověřeno.
- Únava kreativy: frekvence = zobrazení / dosah; když s rostoucí frekvencí klesá výkon, publikum je unavené a je čas měnit kreativu nebo cílení [17]. Pevný práh Meta neuvádí.

### Speciální kategorie (SAC)
- Kategorie: bydlení, zaměstnání, finanční produkty a služby (od ledna 2025 nahradila „Credit“), sociální témata, volby a politika [4][6].
- **Zaměstnání** = reklama, která propaguje pracovní příležitost nebo na ni odkazuje (plný i částečný úvazek, stáž, certifikace), i pracovní portály, veletrhy a reklamy na firemní benefity bez konkrétní nabídky [4]. Nábor je vždy SAC.
- Pro reklamy cílené do USA, Kanady a Evropy: věk pevně **18–65+**, nelze volit pohlaví, okruh kolem města nebo bodu min. **15 km** v Evropě, žádná PSČ, nelze vylučovat lokality ani zájmy, chování a demografie zakázané, zájmy jen ze schváleného seznamu, lookalike nedostupné, uložená publika odstraněná; vlastní publika jdou [6][4].
- Politika: v EU od 6. 10. 2025 nejde tvořit ani upravovat reklamy o sociálních tématech, volbách a politice (nařízení TTPA) [4][6]. Nezvolená kategorie = zamítnutí [4].

### Schvalování
- Většina reklam projde kontrolou do **24 h**, kontrola může přijít i po spuštění. Nové schvalování spustí změna cílení, kreativy, optimalizace nebo billing event; změna rozpočtu, nabídky nebo plánu ne [5].
- Důvody zamítnutí: porušení zákona v zemi inzerenta, diskriminace, klamavé praktiky, porušení Advertising Standards nebo Commerce Policies [2]. Úprava ani smazání porušení z účtu neodstraní, smazáním přijdete o možnost přezkumu; přezkum v Business Support Home, cíl do 48 h; opakované porušení = omezení účtu [2].

## Jak to Výkonnostní reklama používá
- U každého návrhu kampaně uvede trojici cíl / místo konverze / výkonnostní cíl a událost, na kterou se optimalizuje.
- Před doporučením optimalizace na konverze zkontroluje měření: pixel + CAPI, pokrytí 75 %, deduplikaci přes event_id, EMQ, souhlasy.
- Lead formulář vs. web volí podle kvality leadů a CRM, ne podle ceny za lead; u instant forms navrhne filtr kvality.
- Value optimalizaci nenavrhuje, dokud účet nemá 100 konverzí s hodnotou za 14 dní.
- Tvrdá omezení (lokalita, věk, vyloučení) dává do kontrol nebo do nastavení účtu, zbytek nechá jako návrhy.
- Jakoukoli náborovou reklamu označí jako SAC zaměstnání a upozorní majitele, co v cílení nepůjde.
- Upozorní, které změny spustí nové schvalování, a navrhne je mimo špičku prodeje.

## Časté chyby
- Cíl Návštěvnost místo Leads nebo Sales u firmy, která chce poptávky: systém hledá klikače, ne zákazníky.
- Pixel a CAPI bez event_id: dvojí počítání konverzí a falešně nízké CPA.
- Návrh „ženy 30–45“ brán jako tvrdé cílení, reklama pak jde i mimo.
- Náborová reklama bez SAC: zamítnutí, opakovaně omezení účtu.
- Ruční vypínání umístění podle ceny za výsledek v jednom umístění.
- Spoléhání na automatické ořezy: text uříznutý v Reels a Stories.
- Generativní vylepšení nechaná zapnutá bez kontroly u regulovaných oborů nebo slibů v textu.
- Mazání zamítnuté reklamy místo žádosti o přezkum.

## Zdroje
[1] How to choose an ad objective in Meta Ads Manager, Meta Business Help Center, bez data, https://www.facebook.com/business/help/1438417719786914, staženo 2026-12-16
[2] How to troubleshoot a rejected ad, Meta Business Help Center, bez data, https://www.facebook.com/business/help/1210227555661027, staženo 2026-12-16
[3] About Audience controls and Audience suggestions in Advantage+ audience, Meta Business Help Center, bez data, https://www.facebook.com/business/help/938372127764391, staženo 2026-12-16
[4] How to choose a Special Ad Category, Meta Business Help Center, bez data, https://www.facebook.com/business/help/298000447747885, staženo 2026-12-16
[5] About ads in review, Meta Business Help Center, bez data, https://www.facebook.com/business/help/204798856225114, staženo 2026-12-16
[6] Special Ad Categories, Meta for Developers (Marketing API), bez data (API v27.0), https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category, staženo 2026-12-16
[7] Best practices for Conversions API to help improve ad performance, Meta Business Help Center, bez data, https://www.facebook.com/business/help/308855623839366, staženo 2026-12-16
[8] Handling Duplicate Pixel and Conversions API Events, Meta for Developers, bez data, https://developers.facebook.com/documentation/ads-commerce/conversions-api/deduplicate-pixel-and-server-events, staženo 2026-12-16
[9] Meta Pixel Reference (standard events), Meta for Developers, bez data, https://developers.facebook.com/docs/meta-pixel/reference, staženo 2026-12-16
[10] Best Practices: Conversions API, Meta for Developers, bez data, https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices, staženo 2026-12-16
[11] Conversion Tracking (Meta Pixel), Meta for Developers, bez data, https://developers.facebook.com/docs/meta-pixel/implementation/conversion-tracking, staženo 2026-12-16
[12] Requirements to use Maximize value of conversions, Meta Business Help Center, bez data, https://www.facebook.com/business/help/571188993373447, staženo 2026-12-16
[13] How the Meta delivery system works using Advantage+ placements, Meta Business Help Center, bez data, https://www.facebook.com/business/help/965529646866485, staženo 2026-12-16
[14] Best practices for aspect ratios in Meta ads, Meta Business Help Center, bez data, https://www.facebook.com/business/help/103816146375741, staženo 2026-12-16
[15] About Advantage+ creative, Meta Business Help Center, bez data, https://www.facebook.com/business/help/297506218282224, staženo 2026-12-16
[16] Get started with the flexible ad format, Meta for Developers, bez data, https://developers.facebook.com/documentation/ads-commerce/marketing-api/flexible-ad-format, staženo 2026-12-16
[17] Frequency, Meta Business Help Center, bez data, https://www.facebook.com/business/help/1546570362238584, staženo 2026-12-16
[18] Create a lead ad that optimizes for website and instant forms, Meta Business Help Center, bez data, https://www.facebook.com/business/help/1438863853809586, staženo 2026-12-16
