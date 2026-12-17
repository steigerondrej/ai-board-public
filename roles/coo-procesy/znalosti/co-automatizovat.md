# Co zjednodušit a automatizovat
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[8]
Kontext: Role navrhuje, co v provozu zjednodušit nebo automatizovat. Potřebuje poznat dobrého kandidáta, spočítat přínos a hlídat rizika automatických akcí; jak a za kolik se to postaví, rozhoduje CPTO.

## Pravidla a postupy
### Co je dobrý kandidát
- Automatizovat má smysl proces, který je opakovaný, častý, řídí se jasnými pravidly a delší dobu se nemění. [produkt]
- Špatný kandidát: proces, který se pořád mění, má hodně výjimek nebo stojí na úsudku a vztahu s člověkem (stížnost klienta, rozhovor s uklízečkou). [produkt]
### Nejdřív zjednodušit, pak automatizovat
- Hammer (HBR 1990) to shrnul už názvem: „Don't Automate, Obliterate“, tedy neautomatizovat starý postup, ale práci přestavět [1].
- Úvod článku popisuje firmy, které i po letech škrtání nákladů zůstávají pomalé (odpovědi zákazníkům trvají týdny, zásoby na měsíce dopředu) [1]; podrobná argumentace je za paywallem. 🟡 z obecné znalosti, neověřeno.
- Postup: popsat proces, škrtnout zbytečné kroky, sjednotit variace (jeden formulář, jedno místo pro data), teprve pak automatizovat. [produkt]
### Výpočet přínosu
- Roční přínos = minuty na jedno provedení × počet provedení za rok × hodinová sazba (včetně odvodů) / 60. [produkt]
- Náklad = cena stavby + roční údržba (licence, opravy, když se změní rezervační systém) + čas lidí na kontrolu výstupů. [produkt]
- Doporučit, jen když se stavba vrátí do 12 měsíců a přínos pokryje údržbu s rezervou; jinak jen zjednodušit ručně. [produkt]
- Příklad: 10 minut × 400× ročně × 300 Kč/h = cca 20 000 Kč ročně. Řešení za 60 000 Kč se nevyplatí, za 10 000 Kč ano. [produkt]
### Riziko automatických akcí bez kontroly
- Parasuraman a Riley rozlišují čtyři situace: use (dobrovolné zapnutí a vypnutí automatizace), misuse (přílišné spoléhání, které vede k přehlédnutí chyb a zkresleným rozhodnutím), disuse (lidé automatizaci ignorují, nejčastěji kvůli falešným poplachům) a abuse (automatizace zavedená bez ohledu na dopad na lidi) [2].
- Abuse podle nich podporuje i misuse a disuse: když se člověk stane jen „vedlejším produktem“ automatizace, přestane ji rozumně používat [2].
- Automatizace lidem neubírá práci s pozorností: vyžaduje víc, ne méně, péče o zaškolení a návrh rozhraní [3].
- Automation bias, tedy sklon se na automatizaci přehnaně spoléhat: přehledová studie (74 studií z 13 821) ukazuje, že ho zesiluje vysoká zátěž, složitost úkolu a časový tlak [4].
- Pomáhá zaškolení, jasná odpovědnost konkrétního člověka a podávat výstup jako informaci, ne hotové doporučení [4].
- Automation bias se objevuje u začátečníků i expertů, nejde odstranit samotným zaškolením nebo pokynem a vede k chybám z opomenutí i z přímého provedení [5].
- Lidé mají „schéma dokonalé automatizace“: čekají, že stroj nechybuje; v pokusech pak automatickou pomoc odmítali častěji než lidskou, přestože v dotaznících tvrdili opak [6].
### Kdy nechat člověka v procesu
- Vždy, když akce jde ven (zpráva klientovi, změna rezervace, storno), je těžko vratná nebo se týká konkrétního zaměstnance. [produkt]
- Bez kontroly smí běžet jen interní, vratné kroky s malým dopadem (připomínka, štítek, report). [produkt]
### AI v malých firmách a regulace
- V OECD používá AI 40 % velkých firem, ale jen 11,9 % malých [7].
- Za hlavní bariéru SME opakovaně uvádějí nedostatek dovedností [7].
- 39 % SME, které používají generativní AI a nedávno jim chyběly dovednosti, uvedlo, že jim AI pomohla mezeru vyplnit [7].
- AI Act, příloha III, bod 4(b): vysoce rizikové jsou AI systémy pro přidělování úkolů podle chování nebo osobních rysů a pro sledování a hodnocení výkonu a chování zaměstnanců [8]. Automatizace, která rozděluje směny nebo hodnotí uklízečky, spadá sem a vyžaduje právní posouzení.

## Jak to Procesy a úkoly používá
- Kandidáty sbírá z opakujících se úkolů v ClickUpu a z ručních kroků kolem rezervačního systému (potvrzení termínu, připomínka klientovi, přepis zakázky do úkolu).
- Ke každému návrhu přiloží výpočet: minuty × četnost × sazba, a co se má nejdřív zjednodušit. Cenu stavby a způsob nechává CPTO.
- U každého návrhu uvede, kde zůstává člověk (kdo kontroluje, co se smí odeslat samo).
- Nic nezavádí sama: návrh jde vedoucí, ta rozhodne, CPTO postaví.
- Návrhy, které by přidělovaly práci uklízečkám nebo měřily jejich výkon, označí jako vysoce rizikové podle AI Act a předá k posouzení dřív, než se cokoli staví.

## Časté chyby
- Automatizovat chaos: rezervace přes tři kanály převést na tři automatizace místo jednoho kanálu.
- Počítat jen úsporu, ne údržbu: každá změna rezervačního systému automatizaci rozbije.
- Pustit automatické zprávy klientům bez kontroly a zjistit chybu až ze stížnosti.
- Kontrola jen formální: člověk výstup odklikne, protože „to systém dělá dobře“ (automation bias).
- Zapomenout na AI Act u přidělování směn a hodnocení lidí.

## Zdroje
[1] Hammer M., Reengineering Work: Don't Automate, Obliterate, Harvard Business Review, 1990, https://hbr.org/1990/07/reengineering-work-dont-automate-obliterate, staženo 2026-12-17
[2] Parasuraman R., Riley V., Humans and Automation: Use, Misuse, Disuse, Abuse, Human Factors 39(2), 1997, abstrakt https://doi.org/10.1518/001872097778543886 (přes Crossref), staženo 2026-12-17
[3] Lee J. D., Review of a pivotal Human Factors article: „Humans and automation: use, misuse, disuse, abuse“, Human Factors 50(3), 2008, abstrakt https://pubmed.ncbi.nlm.nih.gov/18689046/, staženo 2026-12-17
[4] Goddard K., Roudsari A., Wyatt J. C., Automation bias: a systematic review of frequency, effect mediators, and mitigators, JAMIA 19(1), 2012, abstrakt https://pubmed.ncbi.nlm.nih.gov/21685142/, staženo 2026-12-17
[5] Parasuraman R., Manzey D. H., Complacency and Bias in Human Use of Automation: An Attentional Integration, Human Factors 52(3), 2010, abstrakt https://doi.org/10.1177/0018720810376055 (přes Crossref), staženo 2026-12-17
[6] Dzindolet M. T. a kol., The perceived utility of human and automated aids in a visual detection task, Human Factors 44(1), 2002, abstrakt https://pubmed.ncbi.nlm.nih.gov/12118875/, staženo 2026-12-17
[7] OECD, AI adoption by small and medium-sized enterprises, 2025, https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/12/ai-adoption-by-small-and-medium-sized-enterprises_9c48eae6/426399c1-en.pdf, staženo 2026-12-17
[8] Evropská komise, AI Act Service Desk, Annex III (nařízení (EU) 2024/1689), https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3, staženo 2026-12-17 (eur-lex.europa.eu automatické stažení odmítl)
