# Google Ads: nastavení kampaní, reklamy a měření
Ověřeno: 2026-12-16 · Platnost: 3 měsíce · Zdroje: [1]–[24]
Kontext: malé české firmy s rozpočtem 20–200 tis. Kč měsíčně, cílení CZ a EU (souhlas podle GDPR). Doplňuje kapitolu o shodách klíčových slov, Smart Bidding, rozpočtech a základech PMax; to tady neopakuju. Neplatí pro Hotel, App a Shopping kampaně (mají vlastní pravidla).

## Pravidla a postupy
### Nastavení kampaně a výchozí pasti
- **Lokace:** výchozí volba je „Presence or interest“ (lidé v oblasti i lidé, kteří se o ni zajímají), Google ji uvádí jako výchozí a doporučenou. „Presence“ = jen lidé, kteří v oblasti jsou nebo pravidelně bývají. Po přepnutí na Presence má většina kampaní méně zobrazení. Vyloučení lokací je ve výchozím stavu Presence [1].
- **Search partneři** jsou v nové Search kampani zapnutí ve výchozím stavu; vypíná se v Nastavení > Sítě (zrušit „Include Google search partners“). CTR na partnerech neovlivňuje Quality Score a Google neukazuje, na kterém webu partnera reklama běžela (výjimka PMax) [2].
- **Display Expansion v Search:** zapíná se volbou „Include Google Display Network“. Od 10/2026 jde nastavit prioritu (High/Low) a strop denního rozpočtu v %; od 02/2027 se kampaně s Display Expansion převedou automaticky a výdaje se mohou přelévat mezi Search, partnery a Display. Zachování dosavadního chování: Display na Low a strop 50 % [3]. 🟡 z obecné znalosti, neověřeno: průvodce novou Search kampaní má Display síť předvybranou.
- **Jazyk:** Google může ukázat reklamu i uživateli s jiným jazykem hledání, když si je jistý, že jazyku reklamy rozumí; text reklamy nepřekládá [22].
- **Rozvrh reklam:** výchozí je „celý den“; jde upravovat nabídky podle dne a hodiny [22].
- **Úpravy nabídek podle zařízení:** rozsah −100 % až +900 %. U Target ROAS, Maximize conversions a Maximize conversion value funguje jen −100 % (vypnutí zařízení); u Target CPA se úprava bere jako úprava cílové CPA. Ruční úpravy u Smart Bidding obecně „nejsou podporované“ [4].
- **Automatické uplatňování doporučení (auto-apply):** umí mj. měnit cíle CPA a ROAS, přepnout bidding, přidat broad match a další klíčová slova, rozšířit na search partnery, zapnout Display expansion, mazat „nadbytečné“ vylučující výrazy, upravovat RSA. Zvýšení rozpočtu mezi nimi není; „Add responsive search ads“ se od 26. 1. 2026 automaticky neuplatňuje. Vypíná se v nastavení auto-apply, uplatněné změny jsou v záložce History a v Historii změn [5].
- **Optimization score** (0–100 %) jen odhaduje, jak je účet nastavený podle doporučení Googlu; Quality Score ho nepoužívá [6]. Není to metrika výkonu.

### Reklamy a assety
- **RSA:** 3–15 nadpisů po 30 znacích, 2–4 popisy po 90 znacích, 2 cesty po 15 znacích. Připnutý text na pozici Nadpis 1, Nadpis 2 a Popis 1 se zobrazí vždy, Nadpis 3 a Popis 2 ne. Připínání snižuje počet testovaných kombinací i Ad Strength, Google ho většině inzerentů nedoporučuje. Doporučení: aspoň 2 RSA na reklamní sestavu s hodnocením Good nebo Excellent [7].
- **Ad Strength** (Incomplete až Excellent) **není faktor aukce:** nepočítá se do Ad Rank, Quality Score ani o tom, jestli reklama běží. Měří relevanci textů ke klíčovým slovům, počet assetů a sitelinky (aspoň 6 zlepšuje hodnocení); kvalitu landing page nehodnotí [8].
- **Assety (dřív rozšíření):** sitelinky, popisky (callouts), strukturované úryvky, volání, lokace, obrázky, ceny, promo akce, aplikace, formulář pro leady (lead form), textové disclaimery. Část jde zadat na úrovni účtu nebo kampaně; účtové automatické assety přidává Google sám. Zobrazení není zaručené (záleží na předpokládaném přínosu, pozici a Ad Rank), výjimkou jsou textové disclaimery. Google doporučuje 4 a více typů assetů [9]. 🟡 z obecné znalosti, neověřeno: konkrétnější úroveň (sestava > kampaň > účet) přebíjí obecnější.

### Quality Score a Ad Rank
- **Quality Score** 1–10 na úrovni klíčového slova ze 3 složek: očekávaná CTR, relevance reklamy, zážitek z landing page (každá Above average / Average / Below average). Porovnává se s inzerenty na úplně stejné hledání za posledních 90 dní. **Není vstupem do aukce**, je to diagnostika [10].
- **Ad Rank** tvoří: nabídka, kvalita reklamy a landing page v daném okamžiku, prahy Ad Rank, konkurenčnost aukce, kontext hledání (lokace, zařízení, čas, dotaz, ostatní reklamy) a očekávaný dopad assetů. Relevantní reklama může porazit vyšší nabídku za nižší cenu [11].

### Měření konverzí
- **Primární vs. sekundární akce:** primární jsou ve sloupci Conversions a řídí bidding (pokud je cíl použit pro bidding), sekundární jen v „All conversions“. Výjimka: ve vlastním cíli (custom goal) se pro bidding použijí obě [12].
- **Počítání:** „Every“ pro nákupy, „One“ pro leady (jeden lead na kliknutí). Výchozí „Every“ mají webové konverze a importy, „One“ volání z reklam. Změna platí jen dopředu [13].
- **Okno konverze:** kliknutí výchozí 30 dní (nastavitelné 1–30, 60, 90), Google doporučuje aspoň 7 dní; engaged-view 3 dny; view-through 1 den. Změna není zpětná [14].
- **Enhanced conversions:** k existujícím konverzím přidají hashovaná (SHA256) first-party data, např. e-mail. Verze pro web (online nákupy) a pro leady (offline obchod, který začal leadem na webu) [15].
- **Offline import:** konverze nahraná víc než 90 dní po posledním kliknutí se nenaimportuje; u enhanced conversions for leads je limit 63 dní a podporované jsou jen soubory přes Google Ads Data Manager. Statistiky se objeví zhruba po 3 hodinách [16].
- **Consent Mode (EEA):** basic = tagy blokované do volby v liště, bez souhlasu nejde k Googlu nic; advanced = tagy se načtou, bez souhlasu posílají bezcookiesové pingy a umožní přesnější modelování konverzí. Modelování potřebuje práh dat; dopad je vidět po 7 celých dnech [17]. Pro EEA přibyly parametry `ad_user_data` a `ad_personalization`; když se tag blokuje do interakce s lištou, Google nemůže ověřit souhlas a hrozí ztráta dat [18]. Bez akce od začátku března 2024 jdou do publik propojených reklamních produktů jen uživatelé mimo EEA; remarketing a personalizace vyžadují souhlas přes `ad_personalization` [19]. 🟡 z obecné znalosti, neověřeno: přesný dopad chybějícího CMv2 na měření konverzí v Google Ads.
- **Data exclusions** při výpadku měření (rozbitý tag, zdvojené konverze, nepovedený upload): vyloučit dny kliknutí včetně zpoždění konverzí, aspoň 90 % dotčených kliknutí; nepoužívat často ani dlouhodobě, po nasazení neodstraňovat; nefunguje v Demand Gen. Výkyvy 1–2 konverzní cykly [20].
- **Seasonality adjustments:** jen pro velkou očekávanou změnu konverzního poměru u krátkých akcí 1–7 dní, nad 14 dní horší výsledky. Search: jen Target CPA a Target ROAS; PMax: všechny strategie [21].

### Performance Max a Demand Gen
- **PMax:** asset groups = sady assetů kolem tématu nebo publika; audience signals jen navádějí učení, nejsou omezením cílení; Search kampaň s exact match klíčovým slovem shodným s dotazem má přednost před PMax [23].
- **Search themes:** až 50 na asset group, stejná priorita jako phrase a broad v Search; vylučující slova na ně platí [23][24].
- **Kontrola:** vylučující slova na úrovni kampaně PMax i sdílené seznamy (od 2025), search terms report pro všechny PMax, cílení na zařízení a věk, plné statistiky assetů, reportovatelné a odstranitelné assety z Final URL expansion, channel performance report [24]. Final URL expansion ukazuje i jiné stránky webu a generuje dynamické assety, odpovědnost za obsah má inzerent [23].
- **Brand exclusions** v PMax platí jen pro inventář Search, Shopping a YouTube search [24]. **Účtová vylučující slova:** max. 1 000 na účet, platí pro Search, PMax, App, Shopping, Smart a Local; neberou blízké varianty [24].
- **Demand Gen:** YouTube vč. Shorts, Discover, Gmail, Display síť; lookalike segmenty; minimum 5 USD denně; při Target CPA Google doporučuje denní rozpočet aspoň 10× cílová CPA. Display kampaně se přesouvají do Demand Gen (dobrovolně od 06/2026) [24].

## Jak to Výkonnostní reklama používá
- Při auditu nové kampaně projde výchozí pasti v pevném pořadí: lokace, sítě (partneři, Display), jazyk, auto-apply, primární konverze, počítání, Consent Mode.
- U místní firmy navrhne přepnout lokaci na „Presence“ (pravidlo produktu, Google doporučuje opak); vysvětlí kompromis: méně zobrazení, ale méně kliknutí odjinud.
- Optimization score a Ad Strength nikdy nepoužije jako důkaz výkonu; rozhoduje CPA, ROAS a počet kvalitních leadů.
- U leadových firem chce „One“, primární jen skutečný lead nebo prodej a enhanced conversions for leads s importem do 63 dní.
- Při výpadku měření navrhne data exclusion s přesným rozsahem dnů a upozorní na 1–2 cykly výkyvů.
- U EU klientů ověří Consent Mode v2 (oba nové parametry, basic vs. advanced) dřív, než začne řešit bidding.
- Do účtu sám nic nezapisuje: každou změnu předkládá jako návrh s odhadem dopadu.

## Časté chyby
- Nechat výchozí „Presence or interest“ u firmy, která obslouží jen jedno město, a platit za kliknutí z ciziny.
- Nechat zapnuté search partnery a Display Expansion bez kontroly segmentu podle sítě.
- Zapnuté auto-apply, které potichu mění cíle CPA a ROAS, přidává broad match a maže vylučující slova.
- Primární konverze na mikroakcích (návštěva stránky, kliknutí na telefon) a „Every“ u leadů, takže bidding optimalizuje na šum.
- Honit Ad Strength „Excellent“ a připínat nadpisy kvůli kontrole, čímž se zúží testování.
- Consent Mode jen v basic režimu nebo bez `ad_user_data` a `ad_personalization`; remarketingová publika z EEA pak nerostou.
- Mazat a znovu přidávat data exclusions nebo je používat na běžné výkyvy.
- Spoléhat na audience signals v PMax jako na cílení a nehlídat brand exclusions, takže PMax sbírá vlastní brand.

## Zdroje
[1] About advanced location options, Google Ads Help, bez data, https://support.google.com/google-ads/answer/1722038, staženo 2026-12-16
[2] About the Google Search Network, Google Ads Help, bez data, https://support.google.com/google-ads/answer/1722047, staženo 2026-12-16
[3] About Display Expansion on Search campaigns, Google Ads Help, bez data (zmiňuje 10/2026 a 02/2027), https://support.google.com/google-ads/answer/7193800, staženo 2026-12-16
[4] About bid adjustments, Google Ads Help, bez data, https://support.google.com/google-ads/answer/2732132, staženo 2026-12-16
[5] About applying recommendations automatically, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10279006, staženo 2026-12-16
[6] About optimization score, Google Ads Help, bez data, https://support.google.com/google-ads/answer/9061546, staženo 2026-12-16
[7] About responsive search ads, Google Ads Help, bez data, https://support.google.com/google-ads/answer/7684791, staženo 2026-12-16
[8] About Ad Strength for responsive search ads, Google Ads Help, bez data, https://support.google.com/google-ads/answer/9921843, staženo 2026-12-16
[9] About assets, Google Ads Help, bez data, https://support.google.com/google-ads/answer/7331111, staženo 2026-12-16
[10] About Quality Score for Search campaigns, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6167118, staženo 2026-12-16
[11] Ad Rank: Definition, Google Ads Help, bez data, https://support.google.com/google-ads/answer/1752122, staženo 2026-12-16
[12] About primary and secondary conversion actions, Google Ads Help, bez data, https://support.google.com/google-ads/answer/11461796, staženo 2026-12-16
[13] About conversion counting options, Google Ads Help, bez data, https://support.google.com/google-ads/answer/3438531, staženo 2026-12-16
[14] About conversion windows, Google Ads Help, bez data, https://support.google.com/google-ads/answer/3123169, staženo 2026-12-16
[15] About enhanced conversions, Google Ads Help, bez data, https://support.google.com/google-ads/answer/9888656, staženo 2026-12-16
[16] Guidelines for importing offline conversions, Google Ads Help, aktualizace 04/2026, https://support.google.com/google-ads/answer/15081888, staženo 2026-12-16
[17] About consent mode, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10000067, staženo 2026-12-16
[18] Updates to consent mode for traffic in European Economic Area (EEA), Google Ads Help, bez data, https://support.google.com/google-ads/answer/13695607, staženo 2026-12-16
[19] [GA4] Verify and update consent settings in Google Analytics, Analytics Help, bez data, https://support.google.com/analytics/answer/14275483, staženo 2026-12-16
[20] Use data exclusions for conversion data outages, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10276486, staženo 2026-12-16
[21] About seasonality adjustments, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10369906, staženo 2026-12-16
[22] Choose your location and language settings (https://support.google.com/google-ads/answer/1722072) a About Ad Scheduling (https://support.google.com/google-ads/answer/2404244), Google Ads Help, bez data, staženo 2026-12-16
[23] About Performance Max campaigns (https://support.google.com/google-ads/answer/10724817) a Use search themes with your Performance Max campaign (https://support.google.com/google-ads/answer/14767319), Google Ads Help, bez data, staženo 2026-12-16
[24] Unlock more visibility and control in Performance Max, Google Ads Help, 2025-08-07, https://support.google.com/google-ads/answer/16451273; Apply brand exclusions to Performance Max or Search campaigns, https://support.google.com/google-ads/answer/14505308; About account-level negative keywords, https://support.google.com/google-ads/answer/11396330; About Demand Gen campaigns, https://support.google.com/google-ads/answer/13695777; vše staženo 2026-12-16
