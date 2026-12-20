# Tagy, souhlas a cookies
Ověřeno: 2026-12-16 · Platnost: 6 měsíců (do 2027-06-16) · Zdroje: [1]–[13]
Kontext: Když se tag spustí špatně nebo bez souhlasu, rozpadne se celé měření (a firma riskuje pokutu od ÚOOÚ). Měření a atribuce proto hlídá, co a kdy se na webu spouští a jestli cookie lišta odpovídá českému právu.

## Pravidla a postupy
### Google tag a Google Tag Manager
- Náhled (Preview) načte na webu rozpracovaný kontejner, jako by byl publikovaný; Tag Assistant ukáže, které tagy se spustily a v jakém pořadí. Ladicí panel vidí jen ten prohlížeč, kde se náhled zapnul, a lidé, se kterými se náhled sdílí, běžní návštěvníci ne [1].
- Náhled jde pustit i pro starší uloženou verzi (Versions > More Actions > Preview) a náhledovou URL jde poslat kolegovi [1].
- Od 17. 11. 2026 se každý Google tag stává kontejnerem Tag Manageru: i weby jen s Google tagem dostanou rozhraní GTM, ladění a verze. Chování na stránce se nemění, nové instalační kódy už neobsahují příkaz `gtag config`, nepodporované instalace dostanou upgrade v lednu 2027 [2].
- Od 8. 10. 2026 se příkazy `gtag('config')` objevují jako události `gtag.config` a mohou spustit triggery na „všechny vlastní události“ [2].
- Kontejnery s tagy Google Ads a Floodlight od dubna 2025 automaticky načítají Google tag [2].
- Režim „first-party mode“ se 8. 5. 2025 přejmenoval na **Google tag gateway for advertisers** a je dostupný všem (napojení přes Cloudflare, Akamai, Fastly, Google Cloud, CloudFront) [2].
- Server-side tagging: kontejner neběží v prohlížeči, ale na serveru, který firma ovládá (typicky vlastní projekt v Google Cloud); data jdou nejdřív k vám a vy rozhodnete, kam dál. Google silně doporučuje server na vlastní doméně [3]. Provoz serveru platí firma [3].

### Consent Mode v2
- Typy souhlasu: `ad_storage`, `analytics_storage`, `ad_user_data` (posílání dat o uživateli Googlu pro reklamu), `ad_personalization` (personalizovaná reklama), dál `functionality_storage`, `personalization_storage`, `security_storage` [4].
- Basic: tagy se nenačtou, dokud uživatel na liště nerozhodne; při odmítnutí se Googlu nepošle nic, ani stav souhlasu. Advanced: tagy se načtou hned s výchozím `denied` a bez souhlasu posílají měření bez cookies [4].
- Modelování: basic dává obecný model, advanced model pro konkrétního inzerenta; obojí vyžaduje minimální objem dat [4]. Konkrétní prahy pro GA4 viz kapitola GA4 a UTM.
- Výchozí stav (`consent default`) musí proběhnout před jakýmkoli příkazem, který posílá data; pro pomalu se načítající lištu slouží `wait_for_update` v milisekundách; výchozí stav jde nastavit zvlášť pro regiony; po kliknutí na liště se musí poslat `consent update` a volbu je nutné uložit pro další stránky. V GTM se používá `setDefaultConsentState` a `updateConsentState` [5].
- Pro uživatele v EHP musí inzerent sbírat souhlas a posílat signály Googlu, jinak nemůže dál používat měření, personalizaci a remarketing; přibyly `ad_user_data` a `ad_personalization` [6]. Když tagy čekají na kliknutí v liště, Google neověří volbu uživatele a hrozí ztráta dat [6].
- Certifikovaná CMP integrovaná s IAB TCF je povinná pro **vydavatele** (AdSense, Ad Manager, AdMob) od 16. 1. 2024 v EHP a UK a od 31. 7. 2024 ve Švýcarsku [7]. Pro inzerenta to stránka nepředepisuje, odkazuje ho na program CMP partnerů [7]. Kdo certifikovanou CMP má, má ji nechat aktualizovat na nejnovější verzi Consent Mode [6].

### České právo a lišta
- § 89 odst. 3 zákona 127/2005 Sb.: kdo ukládá údaje do koncového zařízení nebo k nim přistupuje, musí mít „předem prokazatelný souhlas“; výjimka platí jen pro technické ukládání pro přenos zprávy nebo pro to, co je nezbytné pro službu, kterou si uživatel výslovně vyžádal [8].
- Opt-in platí od **1. 1. 2022** (novela zákona o elektronických komunikacích); souhlas nejde získat nastavením prohlížeče ani větou „setrváním na stránce souhlasíte“ [9].
- ÚOOÚ: analytické cookies jsou netechnické, potřebují souhlas. Tlačítka „souhlasím“ a „nesouhlasím“ mají být ve stejné vrstvě lišty a souhlas nemá být výrazně větší nebo barevnější. Předem zaškrtnutá políčka ani zavření lišty nejsou souhlas. Cookie wall je nepřípustná. Odvolání musí být stejně snadné jako udělení [10].
- ÚOOÚ: přiměřená platnost souhlasu je **12 měsíců**; po odmítnutí se znovu neptat aspoň **6 měsíců** [10].
- EDPB taskforce (přijato 17. 1. 2023): naprostá většina úřadů považuje lištu, která má „přijmout“, ale v žádné vrstvě s ním nemá „odmítnout“, za porušení. Předvyplněná políčka nejsou platný souhlas. Barvy a kontrast se posuzují případ od případu. „Nezbytné“ cookies musí správce umět doložit; cookies, které si pamatují volbu uživatele, nezbytné jsou [11].

### Meta pixel
- Na každé stránce volat `fbq('consent', 'revoke')` ještě před `fbq('init', …)`, po souhlasu `fbq('consent', 'grant')`; pixel do té doby neposílá data [12]. Conversions API a deduplikace viz příručka Výkonnostní reklamy.

## Jak to Měření a atribuce používá
- Jednou za čtvrtletí projde web v náhledu GTM a v anonymním okně ověří: před kliknutím v liště se nespustí žádný tag GA4, Ads ani Meta s cookies; po „odmítnout vše“ taky ne; po „přijmout“ ano [1][5][12].
- Pro malou firmu doporučí **advanced** Consent Mode přes CMP z nabídky Google, protože basic bez souhlasu neposílá nic [4][6]; zároveň upozorní, že při objemu úklidové firmy modelování v GA4 nejspíš stejně nenaskočí (kapitola GA4 a UTM).
- Kontroluje lištu proti ÚOOÚ a EDPB: „Odmítnout vše“ v první vrstvě, stejně velké a výrazné jako „Přijmout vše“, žádná předvyplněná políčka, trvalý odkaz na změnu souhlasu v patičce [10][11].
- Server-side tagging ani Google tag gateway nedoporučí jako první krok: jde o placený server a údržbu, smysl to začíná dávat až při větším rozpočtu [3][produkt].
- Po každé změně webu nebo rezervačního formuláře chce test konverze přes Troubleshoot v Ads (Tag Assistant), než se změna nechá běžet [13].

## Časté chyby
- Tag se spustí dřív než výchozí stav souhlasu [5]; 🟡 typicky kód GTM nad kódem lišty nebo tag lišty na triggeru „All Pages“ místo „Consent Initialization“ (obecná znalost, neověřeno).
- Zdvojené tagy: GA4 vložené natvrdo v šabloně webu a zároveň v GTM, nebo Google tag načtený navíc automaticky kontejnerem s tagem Ads [2] 🟡 (zdvojení jako příčina dvojích událostí je obecná znalost, neověřeno).
- Lišta jen s „Přijmout“ a „Nastavení“, odmítnutí schované ve druhé vrstvě [10][11].
- Analytické cookies GA4 označené jako „nezbytné“, aby běžely bez souhlasu [10][11].
- Konverze ve stavu „Unverified“ nebo „Tag inactive“, protože nikdo neprošel testovací rezervaci; po ověření má akce stav „No recent conversions“ a s první konverzí „Recording“ [13].
- Meta pixel bez `revoke` před `init`, takže pixel jede od prvního načtení stránky [12].

## Zdroje
[1] Preview and debug containers, Google Tag Manager Help, bez data, https://support.google.com/tagmanager/answer/6107056, staženo 2026-12-16
[2] Release notes, Google Tag Manager Help, průběžně (záznamy 2025–17. 11. 2026), https://support.google.com/tagmanager/answer/4620708, staženo 2026-12-16
[3] An introduction to server-side tagging, Google for Developers (Tag Platform), bez data, https://developers.google.com/tag-platform/tag-manager/server-side/intro, staženo 2026-12-16
[4] Consent mode overview, Google for Developers (Tag Platform), bez data, https://developers.google.com/tag-platform/security/concepts/consent-mode, staženo 2026-12-16
[5] Set up consent mode on websites, Google for Developers (Tag Platform), bez data, https://developers.google.com/tag-platform/security/guides/consent, staženo 2026-12-16
[6] Updates to consent mode for traffic in European Economic Area (EEA), Google Ads Help, bez data, https://support.google.com/google-ads/answer/13695607, staženo 2026-12-16
[7] Google consent management requirements for serving ads in the EEA, the UK, and Switzerland (for publishers), Google Ad Manager Help, bez data, https://support.google.com/admanager/answer/13554116, staženo 2026-12-16
[8] Zákon č. 127/2005 Sb., o elektronických komunikacích, § 89 odst. 3, Zákony pro lidi, aktuální znění 3. 12. 2026, https://www.zakonyprolidi.cz/cs/2005-127, staženo 2026-12-16
[9] Cookies od začátku roku 2022 pouze se souhlasem, ÚOOÚ, 25. 11. 2021, https://uoou.gov.cz/novinky/vse/cookies-od-zacatku-roku-2022-pouze-se-souhlasem, staženo 2026-12-16
[10] Cookies (otázky a odpovědi), ÚOOÚ, bez data, https://uoou.gov.cz/verejnost/qa-otazky-a-odpovedi/cookies, staženo 2026-12-16
[11] Report of the work undertaken by the Cookie Banner Taskforce, EDPB, přijato 17. 1. 2023 (zveřejněno 18. 1. 2023), https://www.edpb.europa.eu/system/files/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf, staženo 2026-12-16
[12] General Data Protection Regulation (Meta Pixel, Implementation), Meta for Developers, bez data, https://developers.facebook.com/docs/meta-pixel/implementation/gdpr, staženo 2026-12-16
[13] Use Tag Assistant to troubleshoot your unverified or inactive conversion actions, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10989978, staženo 2026-12-16
