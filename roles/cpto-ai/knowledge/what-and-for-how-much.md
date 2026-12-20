# Čím a za kolik automatizovat
Ověřeno: 2026-12-17 · Platnost: 3 měsíce u cen a slev výrobců (do 2027-03-17), 12 měsíců u ostatního · Zdroje: [1]–[14]
Kontext: Malá servisní firma bez vlastního vývojového týmu, která už ví, co a proč chce automatizovat (to rozhoduje `coo-procesy`, viz `roles/coo-procesy/knowledge/what-to-automate.md`), a řeší čím a za kolik. TCO a migraci běžného systému řeší `roles/cpto-it/knowledge/system-replacement.md`, tady jen to, co je u AI jiné. Ceny výrobců modelů jsou proměnlivé, platí ke dni ověření; neplatí pro firmy, které model samy trénují nebo provozují.

## Pravidla a postupy
### Žebříček: od nejlevnějšího řešení
- Pořadí: 1) jednoduché pravidlo nebo hotová funkce v nástroji, který firma už má; 2) integrační nástroj (propojení systémů bez kódu); 3) AI zabudovaná v hotovém produktu; 4) vlastní řešení nad API modelu; 5) nechat člověka. Na další stupeň až tehdy, když předchozí neunese úlohu [produkt].
- AI je prostředek, ne cíl; počítat i se závěrem, že AI není pro daný problém to nejlepší a že ho líp vyřeší zavedená technologie [9].
- AI vůbec ne, když: úloha je deterministická (stejný vstup musí dát vždy stejný výsledek: výpočet ceny, mzdy, termín); chyba je drahá nebo jde ven bez kontroly (peníze, sliby zákazníkům, rozhodnutí o lidech); objem je malý a stavba ani kontrola se nevrátí [9] [produkt].
- Generativní AI umí sebejistě tvrdit nepravdu (confabulation) a lidé mají sklon jí přehnaně věřit (automation bias) [10]; stoprocentně přesné výstupy za všech podmínek nejsou realistické [9].
- U vysoce rizikových rozhodnutí ovlivněných AI má výstup potvrdit člověk; kde to v reálném čase nejde (chatbot), musí být kontrola v jiné fázi a cesta, jak si stěžovat a dostat se k člověku [9].
- Malé firmy většinou začínají AI zabudovanou v nástrojích, které už mají, nebo hotovými nástroji bez napojení; vlastní řešení je až vyšší stupeň [11].
### Stavět, nebo koupit u AI
- Hotový SaaS s AI: platí se licence (často za uživatele), firma nemá vliv na model, prompty ani na to, kam data jdou; obecný rámec build vs buy a TCO je v `system-replacement.md` [produkt].
- Vlastní řešení nad API: platí se tokeny, integrace, údržba promptů a testovací sady na vlastních vzorcích, monitoring a přechody mezi modely [produkt]. Nasazení AI stojí výpočetní výkon a vyžaduje průběžné investice do údržby; v zadání počítat se skrytými náklady a se strategií proti vendor lock-in [9].
- Modely mají životnost: výrobce model označí za deprecated, určí datum vyřazení a pak požadavky na něj selhávají; u veřejně vydaných modelů dává aspoň 60 dní předem a doporučuje otestovat náhradu na vlastních úlohách s předstihem [2]. Každý přechod = přetestovat sadu vzorků a upravit prompty [produkt].
- I u stejné verze se mění chování a cena: novější tokenizer jednoho výrobce dělá ze stejného textu asi o 30 % víc tokenů [1]. Chyby a změny v převzatém modelu se propisují do výsledků a těžko se dohledává, kde vznikly [10].
- Závislost na výrobci zmírní: prompty a testovací sada uložené u firmy, aplikace napsaná tak, aby šel model vyměnit, a aspoň jednou ročně zkušební běh na modelu jiného výrobce [produkt].
### Náklady na tokeny
- Cena = vstupní tokeny × cena vstupu za milion + výstupní tokeny × cena výstupu za milion; ceníky všech tří výrobců jsou za 1M tokenů a výstup je několikrát dražší než vstup [1][3][6].
- Vstup = všechno, co se modelu pošle v každém dotazu: instrukce, definice nástrojů, historie konverzace, přiložené dokumenty, výsledky vyhledávání [1]. Proto náklad roste s délkou vstupu víc než s počtem dotazů: delší kontext se platí u každého dotazu znovu [produkt].
- U některých modelů dlouhý vstup zdraží i cenu za token: např. nad 200 tis. tokenů v dotazu [6], nad 272 tis. [3] nebo nad 100 tis. u jednoho menšího modelu [1] (stav k 2026-12-17).
- Levnější varianty, od nejjednodušší: menší model, pokud na vzorcích obstojí; kratší kontext (shrnutí místo celé historie, jen relevantní dokumenty); prompt caching; dávkové zpracování; jejich kombinace (slevy se u výrobce [1] sčítají) [1][produkt].
- Prompt caching (Anthropic, k 2026-12-17): čtení z mezipaměti 0,1× základní ceny vstupu (u některých modelů 0,05× nebo 0,025×), zápis 1,25× (5 minut) nebo 2× (1 hodina); vyplatí se po 1, resp. 2 čteních [1].
- Prompt caching (OpenAI): zapnutý automaticky, sleva na vstup až 95 %, od 1 024 tokenů; neměnné instrukce dát na začátek, proměnlivé údaje na konec, shodovat se musí celý začátek dotazu [4]. Google: automatický (implicit) caching, cachované tokeny o 90–95 % levnější, bez záruky úspory; od 12. 1. 2027 zápis 1,25× u modelů Gemini 4 [7].
- Dávkové zpracování: sleva 50 % u všech tří výrobců, výsledek do 24 hodin, tedy jen pro to, na co nikdo nečeká (noční zpracování, třídění, vyhodnocení testů) [1][5][8].
- Cena za stejný výkon rychle klesá: dotaz na úrovni GPT-3.5 zlevnil mezi 11/2022 a 10/2024 víc než 280× [13]. Výpočet na 1–3 roky proto dělat s dnešní cenou a scénářem poklesu, ne slibovat úsporu z poklesu [produkt].
### Přínos: co se opravdu počítá
- Ušetřený čas se počítá jen ten, který se opravdu uvolní: méně placených hodin, nepřijatý člověk při růstu, nebo jiná práce, která má cenu. Kdo má stálý úvazek a nemá co jiného dělat, firmě nic neušetří; relevantní je jen náklad, kterému se volbou vyhneme [14] [produkt].
- Kontrola člověkem je náklad: minuty na kontrolu × počet výstupů × sazba; bez ní se sklon k přehnané důvěře projeví jako chyby [10] [produkt].
- Chybovost je náklad: podíl chybných výstupů × počet × cena nápravy (oprava, sleva, ztracený zákazník). Chybovost se měří na vlastních vzorcích, ne podle slibu dodavatele [produkt].
- Opatrně s převzatými čísly: AI asistent v zákaznické podpoře (5 172 operátorů) zvýšil počet vyřešených případů za hodinu v průměru o 15 %, hlavně u méně zkušených; u nejzkušenějších jen málo a kvalita mírně klesla [12]. Jedna studie z velké firmy není odhad pro malou.

## Počítaný příklad: asistent na odpovědi zákazníkům
- Vymyšlené ceny [produkt]: vstup 50 Kč za 1M tokenů, výstup 250 Kč za 1M. Dotaz dnes: instrukce 1 500 + dotaz zákazníka 500 = 2 000 tokenů vstupu, odpověď 300 tokenů výstupu.
- Jeden dotaz dnes: 2 000 × 50 / 1M = 0,10 Kč + 300 × 250 / 1M = 0,075 Kč = 0,175 Kč. Při 300 dotazech měsíčně 52,5 Kč.
- A) 10× víc dotazů, stejná délka: 3 000 × 0,175 = 525 Kč (10×).
- B) Stejných 300 dotazů, ale s celou historií zákazníka (50 000 tokenů): vstup 52 000 × 50 / 1M = 2,60 Kč + 0,075 = 2,675 Kč na dotaz, 300 × 2,675 = 802,5 Kč (15×). Delší vstup zdražil víc než desetinásobný objem.
- C) Plán (10× objem i historie): 3 000 × 2,675 = 8 025 Kč měsíčně, 153× dnešek.
- Levnější varianta C: místo celé historie shrnutí 3 000 tokenů (připravené přes noc dávkou za poloviční cenu [1][5][8]): vstup 5 000 × 50 / 1M = 0,25 + 0,075 = 0,325 Kč, 3 000 dotazů = 975 Kč. Caching instrukcí ušetří dalších zhruba 200 Kč, pokud dotazy chodí v řadě za sebou [1][4].
- Proti tomu lidé: kontrola 1 minuty na odpověď × 3 000 × 300 Kč/h = 15 000 Kč měsíčně; chybovost 2 % × 3 000 × náprava 300 Kč = 18 000 Kč. Tokeny jsou i v nejdražší variantě menší položka než kontrola a chyby.
- Přínos: když asistent zkrátí odpověď ze 6 na 3 minuty (včetně kontroly), je to 150 hodin měsíčně, tedy 45 000 Kč, ale jen pokud se hodiny uvolní (bez náboru při 10× růstu). Jinak je přínos 0 a projekt je čistý náklad [14] [produkt].
- Závěr: rozhoduje délka vstupu a cena kontroly, ne počet dotazů. Pilot: změřit na 200 vlastních dotazech chybovost a čas, se zkrácenou historií; Stopka, když chybovost přes 5 % nebo čas neklesne aspoň o 2 minuty [produkt].

## Jak to AI a automatizace používá
- U každého návrhu projde žebříček od pravidla nahoru a napíše, proč nižší stupeň nestačí [9] [produkt].
- Náklad modelu počítá z délky vstupu a výstupu, objemu a ceny ke dni výpočtu, vždy i pro 10× objem a pro delší kontext; ceny označí jako proměnlivé s datem [1][3][6].
- K tokenům přidá kontrolu člověkem, chybovost a údržbu (testy, přechod na nový model aspoň jednou ročně) [2][9] [produkt].
- Přínos z ušetřeného času uzná jen s tím, kde se čas uvolní; jinak ho vykáže jako nulu [14].
- Nic nekupuje ani nezapíná; co a proč automatizovat bere od `coo-procesy`, systémy a integrace předá `cpto-it`.

## Časté chyby
- Sáhnout po AI tam, kde stačí pravidlo nebo funkce v nástroji [9].
- Počítat tokeny jen podle počtu dotazů a zapomenout, že historie a dokumenty se platí v každém dotazu [1][produkt].
- Vzít cenu z ceníku jako trvalou a nepočítat s vyřazením modelu a novým testováním [2].
- Dávat do vlastního nástroje proměnlivé údaje na začátek promptu, takže caching nefunguje [4].
- Použít dávkové zpracování na úlohu, kde zákazník čeká na odpověď [5][8].
- Počítat úsporu času, který se neuvolní [14].
- Vynechat z nákladů kontrolu člověkem a cenu chyb [10].
- Převzít procento zlepšení ze studie velké firmy jako odhad pro malou [12].

## Zdroje
[1] Anthropic, Pricing (Claude API: ceny modelů, prompt caching, batch processing, long context, tokenizer), https://platform.claude.com/docs/en/about-claude/pricing, staženo 2026-12-17
[2] Anthropic, Model deprecations, https://platform.claude.com/docs/en/about-claude/model-deprecations, staženo 2026-12-17
[3] OpenAI, API Pricing, https://developers.openai.com/api/docs/pricing, staženo 2026-12-17
[4] OpenAI, Prompt caching (guide), https://developers.openai.com/api/docs/guides/prompt-caching, staženo 2026-12-17
[5] OpenAI, Batch API (guide), https://developers.openai.com/api/docs/guides/batch, staženo 2026-12-17
[6] Google, Gemini API Pricing, https://aistudio.google.com/docs/pricing, staženo 2026-12-17
[7] Google, Gemini API Context caching, https://aistudio.google.com/docs/caching, staženo 2026-12-17
[8] Google, Gemini API Batch API, https://aistudio.google.com/docs/batch-api, staženo 2026-12-17
[9] GOV.UK (Government Digital Service), Artificial Intelligence Playbook for the UK Government, 2025-02-10 (principy 4 a 6, Limitations of AI, Specifying your requirements), https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html, staženo 2026-12-17
[10] NIST, AI 600-1 Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, červenec 2024 (odd. 2.2, 2.7, 2.12), https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, staženo 2026-12-17
[11] OECD, AI adoption by small and medium-sized enterprises, 2025, https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/12/ai-adoption-by-small-and-medium-sized-enterprises_9c48eae6/426399c1-en.pdf, staženo 2026-12-17
[12] E. Brynjolfsson, D. Li, L. Raymond, Generative AI at Work, NBER Working Paper 31161 (2023), Quarterly Journal of Economics 2025; abstrakt přes arXiv https://arxiv.org/abs/2304.11771 (nber.org automatické stažení odmítl), staženo 2026-12-17
[13] Stanford HAI, AI Index Report 2025, hlavní zjištění č. 7, https://hai.stanford.edu/ai-index/2025-ai-index-report, staženo 2026-12-17
[14] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, staženo 2026-12-17
