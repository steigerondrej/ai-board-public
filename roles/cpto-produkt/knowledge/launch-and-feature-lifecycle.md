# Spuštění, zavedení mezi uživatele a život funkce
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17; požadavky obchodů s aplikacemi [14][16] ověřit znovu každý rok v září) · Zdroje: [1]–[16]
Kontext: Firma s vlastní aplikací, systémem nebo digitální službou, která funkci dostavěla a řeší, jak ji pustit ven, jak dosáhnout, aby ji lidé používali, co dělat, když ji nepoužívají, a kdy ji vypnout. Hlavní případ: malá servisní firma (10–200 lidí), kde uživateli jsou hlavně vlastní zaměstnanci, často v terénu. Kde se liší firma, která software prodává (B2B SaaS), je to napsáno. A/B testy webu jsou v `roles/cro-web/knowledge/ab-tests.md`, rozhovory se zákazníky v `roles/cro-zakaznik/knowledge/interviews-and-jtbd.md`, přepnutí celého systému a plán návratu v `roles/cpto-it/knowledge/system-replacement.md`, zaškolení podle postupu (TWI) v `roles/coo-procesy/knowledge/procedures-and-checklists.md`.

## Pravidla a postupy
### Postupné spuštění a možnost vrátit
- Novou funkci pustit nejdřív malé části uživatelů a sledovat klíčová čísla proti zbytku; teprve když vypadají bezpečně, zapnout všem (canary release, např. 1 % uživatelů) [1].
- Přepínač funkce (feature flag) umožní nasadit kód, který uživatel nevidí, a zapnout ho později bez nového nasazení [1][2]. Malé změny se snáz kontrolují i vracejí [2].
- U malé servisní firmy je pilot jedna parta, směna nebo pobočka s vedoucím, který funkci chce, ne náhodné procento [produkt]. U B2B SaaS se funkce zapíná vybraným zákazníkům (beta) a přepínač podle oprávnění může žít roky [1].
- Přepínače jsou zásoba, která stojí peníze: přidávají větvení kódu a testování. Při zavedení přepínače založit úkol na jeho odstranění, dát mu datum vypršení a hlídat jejich počet [1].
- Před spuštěním napsat dvě věty: **Úspěch** (číslo a termín, např. 70 % techniků zapisuje zakázky v aplikaci do 6 týdnů) a **Stopka** (číslo, při kterém funkci vypneme nebo vrátíme, např. víc než 3 ztracené zakázky týdně). Bez nich se po spuštění nedá rozhodnout, jestli pokračovat [produkt].
- Metriky naplánovat dřív, než se staví, a nebrat jen analytiku: přidat zpětnou vazbu uživatelů, data z telefonické podpory a náklady [3].
- Plán návratu: kdo rozhodne o vypnutí, podle čeho a jak rychle; přepínač to zkrátí na minuty, bez něj je návrat nové nasazení [1][produkt].
### Zavedení: hotová funkce, kterou nikdo nepoužívá
- Hotová funkce je teprve začátek. O využití rozhoduje hlavně to, jestli ji lidé považují za užitečnou: ve 2 studiích (152 uživatelů, 4 aplikace) korelovala vnímaná užitečnost s používáním silněji (r = 0,63) než vnímaná snadnost (r = 0,45) a snadnost působí spíš přes užitečnost [7].
- Prosci ADKAR (Hiatt, 2006): aby se člověk změnil, musí projít pěti kroky: vědět, proč změna (Awareness), chtít se zapojit (Desire), vědět jak (Knowledge), umět to v praxi (Ability) a mít to čím udržet (Reinforcement) [5]. Podpora míří na první krok, kde to vázne [5]; samotné znalosti nestačí a chuť nejde nařídit, jen ovlivnit [6].
- Zaměstnanci si funkci nevybírají, dostanou ji. Potřebují od svého vedoucího slyšet proč (co jim to ušetří, ne co to dá firmě), zaškolení na vlastních zakázkách a jasný den, odkdy se staré cesty (papír, SMS, tabulka) nepoužívají [5][produkt].
- Starý kanál souběžně je nutný na přechod, ale bez data konce lidé zůstanou u něj; GOV.UK plánuje přesun mezi kanály předem, počítá s asistovanou podporou pro ty, kdo to sami nezvládnou, a plán po spuštění reviduje každých 6–12 měsíců [4].
- U SaaS je místo vedoucího zákaznická podpora, oznámení v aplikaci a průvodce prvním použitím (onboarding); rozhodnutí o změně ale dělá zákazník, ne my 🟡 z obecné znalosti, neověřeno.
### Funkce pro lidi v terénu
- Malá obrazovka zvyšuje námahu: co se na velkém monitoru vejde na jednu obrazovku, je na telefonu 5 obrazovek; proto nejdůležitější úkon první a zbytek pryč [10].
- Práce v terénu je přerušovaná (průměrná relace na mobilu 72 sekund proti zhruba 150 na počítači) a signál není všude; aplikace musí průběžně ukládat rozdělanou práci, aby šlo navázat [10].
- Zkoušet na telefonu, rukavicích a slabém signálu u skutečné práce, ne v kanceláři na Wi-Fi [10][produkt].
### Diagnóza nízkého využití
- Čtyři příčiny, každá má jiný lék: **nevědí** o ní (oznámení, vedoucí), **neumí** ji (zaškolení, úprava rozhraní), **nepotřebují** ji (funkce řeší špatný problém, zastavit) a **nefunguje** (chyba, pomalost, offline; opravit) [5][7][produkt].
- Jak je rozlišit z dat o použití po krocích: kolik lidí funkci aspoň jednou otevřelo (pod polovinou: nevědí), kolik z nich úkon dokončilo (úspěšnost dokončení, completion rate [3]; nízká: neumí nebo nefunguje), kolik se vrátilo další týden (dokončí a nevrátí se: nepotřebují) [3][produkt]. Chyby a pády z logů oddělí „nefunguje“ od „neumí“ [produkt].
- Data řeknou kde, ne proč. Proto rozhovor nebo pozorování u 5 uživatelů: 5 lidí najde zhruba 85 % problémů s použitelností a víc se vyplatí tři kola po 5 s opravami mezi nimi než jedno s 15 [8].
- Omezení pěti uživatelů: platí pro hledání problémů, ne pro čísla. U víc skupin uživatelů (technici, dispečink) 3–4 z každé [8]; na měření (čas, úspěšnost) je potřeba zhruba 20 lidí, s 10 je chyba odhadu kolem ±27 % [9]. Jeden uživatel nestačí, může být nereprezentativní [8].
- Dokud není jasná příčina, nepřidávat odměnu, soutěž, slevu ani kampaň: když funkci nepotřebují nebo nefunguje, kampaň jen zdraží neúspěch [produkt].
### Konec funkce
- Každá funkce stojí dál: údržbu, testování, složitost pro uživatele i vývojáře; přepínače a mrtvé větve kódu jsou dluh [1]. Údržba tvoří většinu nákladů na software za dobu života (čísla v `system-replacement.md`).
- Před vypnutím rozhodnout, co bude s potřebou, kterou funkce plnila: zanikla, nebo ji pokryje něco jiného, a uživatele tam převést [12].
- Oznámení uživatelům: co se mění, proč, co mají udělat a co bude s jejich daty; těm, kdo jsou na funkci napojení přes API, dát vědět co nejdřív, protože úprava jejich softwaru trvá; lidem, kteří potřebují pomoc, přes podporu a tam, kde funkci používají [12].
- Po vypnutí nechat na staré adrese aspoň rok přesměrování nebo vysvětlení, že služba skončila; data zabezpečit podle pravidel uchovávání [12].
- U SaaS je deprecation slib zákazníkům: termín a náhrada se oznámí předem a dodrží [12][produkt]. U interní funkce stačí oznámení vedoucím a den vypnutí [produkt].
- Utopený náklad: kdo už do projektu investoval, má větší sklon v něm pokračovat a přeceňuje jeho šanci na úspěch; motivem je nechtít vypadat, že plýtvá [13]. Do rozhodnutí patří jen budoucí náklady a přínosy (účetní stránka v `roles/cfo-unit/knowledge/decision-economics.md`).
### Interní systém, nebo vlastní aplikace
- U malé firmy je často nejlepší „produkt“ nastavení nástroje, který už má (formulář, pohled, automatizace), ne nová aplikace [produkt]; žebříček od nejlevnějšího řešení je v `roles/cpto-ai/knowledge/what-and-for-how-much.md`.
- Responzivní web je obvykle nejlevnější na vývoj i údržbu a funguje na všech zařízeních; nativní aplikace dává smysl pro trvalou přítomnost v telefonu, funkce zařízení nebo práci bez signálu, a před ní zvážit progresivní webovou aplikaci (PWA) [11].
- Nativní aplikace je nekonečný náklad i pro malou uzavřenou skupinu: musí se udržovat při každé aktualizaci operačního systému [11].
- Google Play (k 2026-12-17): od 31. 8. 2026 musí nové aplikace a aktualizace cílit na Android 16 (API 36); stávající aplikace pod Android 15 (API 35) přestanou být dostupné novým uživatelům na novějších telefonech; výjimkou jsou trvale soukromé aplikace jen pro vlastní organizaci [14]. Účet vývojáře jednorázově 25 USD [15].
- Apple (k 2026-12-17): od 28. 4. 2026 se aplikace nahrávají jen sestavené v Xcode 26 se SDK 26 a od 9. 9. 2026 musí cílit na iOS 13 a výš; Apple Developer Program stojí 99 USD ročně [16]. Požadavky se mění každý rok, takže aplikace bez vývojáře na údržbě časem vypadne z obchodu [14][16][produkt].

## Jak to Produkt používá
- Ke každé spouštěné funkci napíše pilot (kdo, jak dlouho), Úspěch, Stopku, plán návratu a datum odstranění přepínače [1][produkt].
- Ke spuštění pro zaměstnance přidá plán zavedení po krocích ADKAR: kdo řekne proč, kdo zaškolí, kdy končí starý kanál [5].
- Při nízkém využití nejdřív diagnóza (data po krocích, pak 5 uživatelů), až potom návrh léku [3][8].
- Jednou za půl roku projde funkce s nízkým využitím a navrhne vypnutí s plánem oznámení [12].
- Nic nezapíná ani nevypíná; nasazení dělá vývojář, rozhodnutí CPTO s majitelem, zaškolení `coo-procesy`.

## Časté chyby
- Pustit funkci všem naráz bez možnosti ji rychle vypnout [1][2].
- Nechat přepínače v kódu natrvalo, bez data vypršení [1].
- Spustit bez předem napsaného Úspěchu a Stopky a pak rozhodovat podle pocitu [produkt].
- Považovat nasazení za hotovou práci a nechat zaměstnance, ať si funkci najdou sami [5][7].
- Nechat starý papírový nebo SMS kanál běžet bez data konce [4].
- Na nízké využití odpovědět kampaní nebo odměnou, dřív než je jasné, jestli o ní nevědí, neumí, nepotřebují, nebo nefunguje [produkt].
- Použít 5 uživatelů na měření čísel, nebo testovat jen jednoho [8][9].
- Testovat aplikaci pro terén v kanceláři na Wi-Fi [10].
- Nechat žít funkci, kterou nikdo nepoužívá, protože „už stála hodně peněz“ [13].
- Postavit nativní aplikaci tam, kde stačí web nebo nastavení stávajícího nástroje, a nepočítat s ročními požadavky obchodů [11][14][16].

## Zdroje
[1] P. Hodgson, Feature Toggles (aka Feature Flags), martinfowler.com, revize 2017-10-09 (typy přepínačů, canary release, přepínače jako zásoba), https://martinfowler.com/articles/feature-toggles.html, staženo 2026-12-17
[2] DORA (Google Cloud), Capabilities: Working in small batches, aktualizováno 2025-12-08 (dark launching, feature toggles, snazší vracení malých změn), https://dora.dev/capabilities/working-in-small-batches/, staženo 2026-12-17
[3] GOV.UK Service Manual (Government Digital Service), Measuring the success of your service, 2018-08-06 (metriky od začátku, víc zdrojů dat, úspěšnost a čas úkolů), https://www.gov.uk/service-manual/measuring-success/measuring-the-success-of-your-service, staženo 2026-12-17
[4] GOV.UK Service Manual (Government Digital Service), Measuring digital take-up, aktualizováno 2021-02-19 (přesun mezi kanály, asistovaná podpora, revize po 6–12 měsících), https://www.gov.uk/service-manual/measuring-success/measuring-digital-take-up, staženo 2026-12-17
[5] J. M. Hiatt, ADKAR: A Model for Change in Business, Government and our Community, Prosci 2006; kniha neotevřena, čerpáno ze stránky Prosci The Prosci ADKAR Model (pět kroků, první místo, kde to vázne), https://www.prosci.com/methodology/adkar, a z tiskové zprávy o vydání knihy (2006-08-10), staženo 2026-12-17
[6] The Open University (OpenLearn), Hybrid working and change management, odd. 9.4 Prosci's ADKAR change model (změna z pohledu jednotlivce, chuť nejde nařídit), https://www.open.edu/openlearn/money-business/hybrid-working-change-management/content-section-9.4, staženo 2026-12-17
[7] F. D. Davis, Perceived Usefulness, Perceived Ease of Use, and User Acceptance of Information Technology, MIS Quarterly 13(3), 1989, s. 319–340; abstrakt přes Semantic Scholar, https://doi.org/10.2307/249008, staženo 2026-12-17
[8] J. Nielsen, Why You Only Need to Test with 5 Users, Nielsen Norman Group, 2000-03-19, https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/, staženo 2026-12-17
[9] J. Nielsen, Quantitative Studies: How Many Users to Test?, Nielsen Norman Group, 2006-06-25, https://www.nngroup.com/articles/quantitative-studies-how-many-users/, staženo 2026-12-17
[10] R. Budiu, Mobile User Experience: Limitations and Strengths, Nielsen Norman Group, 2015-04-19 (námaha na malé obrazovce, relace 72 s, ukládání stavu, proměnlivé připojení), https://www.nngroup.com/articles/mobile-ux/, staženo 2026-12-17
[11] GOV.UK Service Manual (Government Digital Service), Making sure your service works well on mobile, aktualizováno 2019-05-10 (responzivní web, PWA, kdy nativní aplikace, údržba při aktualizacích OS), https://www.gov.uk/service-manual/technology/working-with-mobile-technology, staženo 2026-12-17
[12] GOV.UK Service Manual (Government Digital Service), Retiring your service, aktualizováno 2025-08-26 (potřeba po vypnutí, oznámení uživatelům a uživatelům API, přesměrování, data), https://www.gov.uk/service-manual/phases/retirement, staženo 2026-12-17
[13] H. R. Arkes, C. Blumer, The Psychology of Sunk Cost, Organizational Behavior and Human Decision Processes 35, 1985, s. 124–140; čerpáno z abstraktu a citací v něm (plný text jen sken), https://doi.org/10.1016/0749-5978(85)90049-4, staženo 2026-12-17
[14] Android Developers (Google), Meet Google Play's target API level requirement, https://developer.android.com/google/play/requirements/target-sdk, staženo 2026-12-17
[15] Google, Play Console Help: Get started with Play Console (registrační poplatek 25 USD), https://support.google.com/googleplay/android-developer/answer/6112435, staženo 2026-12-17 (údaj z výpisu vyhledávání, stránka neotevřena celá)
[16] Apple, Upcoming Requirements, https://developer.apple.com/news/upcoming-requirements/, a What's included in the Apple Developer Program (99 USD ročně), https://developer.apple.com/programs/whats-included/, staženo 2026-12-17
