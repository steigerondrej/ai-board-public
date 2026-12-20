# Finanční obraz firmy pro majitele
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[12]
Kontext: CFO malé české s.r.o. (vzor: úklidová služba, 45 lidí, obrat 38 mil. Kč) dostane stanoviska 5 specialistů (reporting a plán, unit economics, cash flow, právo, daně) a skládá z nich jeden obraz pro majitele. Oborové detaily (výsledovka, výhled hotovosti, daně, ZOK) jsou v příručkách `roles/cfo-*/knowledge/`; tahle kapitola říká, jak je vedoucí čte, spojuje a předává. Neplatí jako náhrada účetní závěrky ani daňové nebo právní rady.

## Pravidla a postupy
### Tři pohledy, které se nesmí zaměnit
- **Zisk (akruál):** výnosy a náklady se účtují v období, kdy vznikly, ne když se pohnou peníze [2]. Odpisy snižují zisk, ale nejsou výdaj peněz [1].
- **Hotovost:** co je a bude na účtu. Firma může být zisková a přitom nemít dost hotovosti, a naopak může mít ztrátu a peníze na účtu [1].
- **Marže na jednotku:** příspěvek zakázky, zákazníka nebo města (počítá `cfo-unit` a `cfo-reporting`). Kladná marže neříká nic o tom, kdy peníze přijdou [produkt].
- I zisková firma může skončit, když nezvládne platit krátkodobé závazky; řízení pracovního kapitálu má proto dva cíle, likviditu a ziskovost, a ty jdou proti sobě [5].
- Rostoucí firma potřebuje víc pracovního kapitálu, i když je velmi zisková [3]. Nedostatek pracovního kapitálu na objem činnosti (overtrading) se pozná podle rostoucího podílu krátkodobého financování proti dlouhodobému [5].
- Opačný případ: ztrátový měsíc s plným účtem (zákazníci zaplatili prosincové faktury, odvody za mzdy jsou splatné až příští měsíc) není dobrá zpráva, jen posun v čase [1] [produkt].
### Jedna stránka pro majitele
- Výkonnost se nejlépe posuzuje srovnáním skutečnosti s plánem a několika klíčovými poměry; většina firem potřebuje výkaz aspoň čtvrtletně, lépe měsíčně [6].
- Informace má být relevantní a ověřená a má vést k rozhodnutí (principy GMAP: komunikace, relevantní informace, analýza tvořící hodnotu, správa svěřených zdrojů) [9].
- Na stránku patří nejvýš 6 řádků, každý s vazbou na rozhodnutí [produkt]:
  1. **Výsledek proti plánu** (měsíc a od začátku roku) a hlavní odchylka jednou větou [6].
  2. **Nejnižší bod hotovosti v příštích 13 týdnech proti mezi** z `company.md`, s týdnem, kdy nastane [4][8].
  3. **Příspěvek po segmentech** (město, typ zákazníka), režie zvlášť pod čarou (detail v `cfo-reporting/knowledge/management-income-statement.md`).
  4. **Pohledávky po splatnosti** a doba inkasa (debtor days) [7].
  5. **Blížící se povinnosti** (lhůty, zálohy, valná hromada) a **rizika** s odhadem dopadu v Kč [produkt].
  6. Co z toho plyne: jedno doporučení (postup ve sdílené kapitole `cro/knowledge/owner-recommendations.md`).
- **Skutečnost oddělená od odhadu:** u každého čísla je vidět, zda je z účetnictví, nebo je to výhled či odhad; neuzavřený měsíc se označí [produkt].
- **Rozpětí místo bodového čísla** u všeho, co je výhled: „nejnižší bod 1,6–2,1 mil. Kč v týdnu 25“, ne „1,85 mil.“ (pravidlo ve sdílené kapitole `owner-recommendations.md`) [produkt].
### Spojování dopadů napříč specialisty
- Každý specialista vidí svůj kus. Daň, odvody, výplata zisku, soudní spor nebo pokuta mění hotovost a plán, i když je našel někdo jiný [produkt].
- Rozpočet hotovosti počítá s minimálním zůstatkem a ukazuje, kolik krátkodobého financování bude potřeba [4]. Proto do výhledu patří **každá známá budoucí platba dřív, než se o ní rozhodne**: zálohy na daň z příjmů (termíny v `cfo-dane/knowledge/income-tax-and-calendar.md`), výplata podílu na zisku, splátky úvěrů a leasingů, doplatek daně, odstupné [produkt].
- Data ve výhledu se průběžně porovnávají se skutečností a upravují; špatný výhled končí v horším případě neschopností zaplatit kritickou platbu, v lepším zbytečným úvěrem [8].
- **Plán na další rok nese celoroční dopad letošních změn.** Příklad: od 1. 7. firma zvedla 40 lidem hrubou mzdu o 2 000 Kč. S odvody firmy 33,8 % je to 107 tis. Kč měsíčně, letos 6 měsíců = 642 tis., příští rok 12 měsíců = **1,28 mil. Kč**. Plán, který vezme letošní mzdové náklady a přičte jen novou valorizaci, je o 642 tis. Kč optimistický (výpočet [produkt]; sazby v `cfo-dane/knowledge/payroll-and-contributions.md`).
- Totéž platí pro nového zákazníka nebo zdražení od poloviny roku, nájem nové pobočky a ztrátu zákazníka v průběhu roku [produkt].
### Kontrola specialistů
- Stanoviska čte nezávisle, než je porovná, a klíčová čísla ověří proti datovému balíku (postup ve sdílené kapitole `cro/knowledge/conflicts-and-opinion-synthesis.md`) [produkt].
- Hledá hlavně **co chybí**: platbu, kterou žádný specialista nedal do výhledu, změnu, kterou reporting nepromítl do plánu, riziko z práva bez částky v Kč [produkt].
- Když se čísla dvou specialistů neshodují (zisk podle reportingu proti hotovosti podle cash flow), rozdíl rozloží na odpisy, pohledávky, závazky a investice, než ho přijme [1].
### Rozdělení zisku
- Výplata podílu na zisku je rozhodnutí majitele (valná hromada), CFO připraví podklad. Zákon vyžaduje kapitálový a insolvenční test (ZOK § 40); detail a kontrolní list má `cfo-pravo/knowledge/managing-director-and-llc.md`.
- Ekonomicky: dividenda potřebuje dost hotovosti i nerozděleného zisku [11]. Vyhlášení vytvoří závazek, hotovost klesne až výplatou [11].
- Insolvenční test se nedělá ke dni závěrky, ale ke dni výplaty proti 13týdennímu výhledu: po výplatě nesmí nejnižší bod klesnout pod mez z `company.md` [produkt].
- Příklad: zisk po zdanění 1,8 mil. Kč, nejnižší bod v příštích 13 týdnech 2,4 mil. (týden DPH a záloh), mez 1,5 mil. Výplata 1,5 mil. pošle nejnižší bod na 0,9 mil., pod mez. Doporučení: 0,9 mil. teď, zbytek po přepočtu výhledu v září (výpočet [produkt]).
- Ponechat zisk ve firmě dává smysl, když ho firma potřebuje na růst, nová aktiva nebo nové oblasti [11]. Ponechaný zisk ale není zadarmo: majitel za odloženou výplatu oprávněně čeká výnos [12].
- U malé firmy, kde je majitel zároveň jediný zdroj kapitálu, je ponechaný zisk i polštář proti špatnému měsíci; rostoucí firma potřebuje víc pracovního kapitálu [3] [produkt].
### Rytmus
- **Měsíčně:** uzávěrka a jednostránkový obraz (skutečnost proti plánu, poměry) [6].
- **Týdně:** hotovost, klouzavý výhled na 13 týdnů, aktualizovaný týdně nebo měsíčně podle oboru [8]; u firmy s výplatou a odvody v několika dnech měsíce týdně [produkt].
- **Čtvrtletně:** pohled dopředu, klouzavý plán, ke kterému se po uplynutí období přidá další [10]; kontrola plánu na zbytek roku a velkých rozhodnutí podle Úspěchu a Stopky [produkt].
- Výhled hotovosti ukáže, kdy může firmě dojít hotovost, a dá čas na nápravu dřív, než to nastane [6].

## Jak to CFO používá
- Každé stanovisko otevře třemi čísly: výsledek proti plánu, nejnižší bod hotovosti proti mezi, marže po segmentech. Nikdy neříká „vyděláváme“, když mluví o účtu, ani „máme peníze“, když mluví o zisku [1].
- Než doporučí cokoli, co stojí peníze (výplata zisku, nábor, investice), přepočítá nejnižší bod se všemi známými platbami od všech specialistů [4][8].
- Plán na další rok kontroluje na celoroční dopad změn z letoška a na platby, které letos nebyly (vyšší zálohy po dobrém roce) [produkt].
- Rozdělení zisku nedoporučuje bez 13týdenního výhledu k datu výplaty a bez kontrolního listu od `cfo-pravo`; rozhodne majitel [11] [produkt].
- Nic neplatí, neúčtuje ani nepodává. Doporučuje majiteli přes Chief of Staff.

## Časté chyby
- Zaměnit zisk za hotovost: „máme zisk 1,8 mil., tak je můžeme vyplatit“ [1][11].
- Ziskový měsíc s propadem na účtu vysvětlit jako chybu účetní, místo hledání v pohledávkách a pracovním kapitálu [1][5].
- Výplatu zisku testovat jen ke dni závěrky, ne k datu výplaty proti výhledu [produkt].
- Dát do výhledu jen platby, o kterých už se rozhodlo; zálohy na daň, splátky a navrženou výplatu zisku vynechat [4] [produkt].
- Plán na další rok postavit z letošních nákladů, když zvýšení mezd působilo jen půl roku [produkt].
- Převzít číslo specialisty bez ověření v balíku, nebo jen kontrolovat, co je napsané, a nehledat, co chybí [produkt].
- Ukázat odhad bez označení, nebo výhled jako jedno přesné číslo [produkt].
- Hlásit hotovost jen měsíčně, takže se schová propad uprostřed měsíce [8] [produkt].
- Brát ponechaný zisk jako bezplatný zdroj peněz [12].

## Zdroje
[1] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 5.5 The Statement of Cash Flows, 2022, https://openstax.org/books/principles-finance/pages/5-5-the-statement-of-cash-flows, staženo 2026-12-17
[2] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 4.1 Cash versus Accrual Accounting, 2022, https://openstax.org/books/principles-finance/pages/4-1-cash-versus-accrual-accounting, staženo 2026-12-17
[3] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 19.1 What Is Working Capital?, 2022, https://openstax.org/books/principles-finance/pages/19-1-what-is-working-capital, staženo 2026-12-17
[4] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, Ch. 19 Summary (19.3 Cash Management, 19.6 Using Excel to Create the Short-Term Plan), 2022, https://openstax.org/books/principles-finance/pages/19-summary, staženo 2026-12-17
[5] M. Ashworth (ACCA), Working capital management, studijní článek Financial Management, bez data, https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f9/technical-articles/wcm.html, staženo 2026-12-17
[6] ICAEW, Managing your business, bez data, https://www.icaew.com/about-icaew/find-a-chartered-accountant/help-with-your-business/managing-your-business, staženo 2026-12-17
[7] ICAEW, Business Finance Guide: Financial management, revidováno 2025-03-14, https://www.icaew.com/technical/corporate-finance/business-finance-guide/more-information/managing-your-cashflow/financial-management, staženo 2026-12-17
[8] Association of Corporate Treasurers (ve spolupráci s HSBC), Bedrock of treasury: Cash-flow forecasting, bez data, https://hub.treasurers.org/bedrock-of-treasury-cash-flow-forecasting/, staženo 2026-12-17
[9] D. Hackett (FM magazine, AICPA & CIMA), GMAP 2.0: Revised guidance for a rapidly changing world (o Global Management Accounting Principles, 2. vydání 2023), 2024-01-31, https://www.fm-magazine.com/news/2024/jan/gmap-2-0-revised-guidance-for-a-rapidly-changing-world/, staženo 2026-12-17
[10] AICPA & CIMA, Rolling Plans and Forecasts (definice CIMA Official Terminology), 2013-06-10, https://www.aicpa-cima.com/resources/article/rolling-plans-and-forecasts, staženo 2026-12-17
[11] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 14.3 Record Transactions and the Effects on Financial Statements for Cash Dividends, Property Dividends, Stock Dividends, and Stock Splits, 2019, https://openstax.org/books/principles-financial-accounting/pages/14-3-record-transactions-and-the-effects-on-financial-statements-for-cash-dividends-property-dividends-stock-dividends-and-stock-splits, staženo 2026-12-17
[12] J. Dahlquist, R. Knight (OpenStax, Rice University), Principles of Finance, 17.6 Alternative Sources of Funds, 2022, https://openstax.org/books/principles-finance/pages/17-6-alternative-sources-of-funds, staženo 2026-12-17
