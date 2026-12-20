# Odhady, zadání a přejímka vývoje
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[15]
Kontext: Firma, která si nechává stavět vlastní aplikaci, systém nebo digitální službu od vývojáře na volné noze nebo malého dodavatele a nemá produktový tým. Platí i pro firmu, která software prodává (B2B SaaS), rozdíly jsou vyznačené. Co postavit a koupit místo toho, TCO a údržbu řeší `roles/cpto-it/knowledge/system-replacement.md`, obchodní stránku dodavatele `roles/coo-dodavatele/knowledge/contracts-sla-and-dependency.md`, přístupy a hesla technicky `roles/cpto-it/knowledge/access-and-security.md`, smlouvu a autorská práva `cfo-pravo`. Tady je to, co je navíc produktové: jak odhad číst, jak zadat a jak převzít.

## Pravidla a postupy
### Odhady: proč vycházejí moc optimisticky
- Plánovací klam (planning fallacy): lidé podceňují dobu i náklady vlastních úkolů, protože vycházejí z konkrétního plánu a přehlížejí, jak dopadly podobné úkoly dřív [2][3]. Studenti odhadli dokončení diplomky v průměru na 33,9 dne, trvalo jim to 55,5 dne a v odhadu jich skončilo jen 29,7 % [1].
- I „nejhorší možný“ odhad byl optimistický: termín podle něj stihlo jen 48,7 % studentů [1]. Požádat vývojáře o pesimistickou variantu tedy problém neřeší [1].
- Oprava: vnější pohled (outside view), tedy odhad podle referenční třídy. Tři kroky: najít třídu podobných dokončených projektů, zjistit, jak dopadly (rozdělení skutečných nákladů a termínů), a vlastní projekt do toho rozdělení zařadit [3]. Výhoda je největší u projektů, které firma dělá poprvé [3].
- Pro malou firmu je referenční třída: minulé zakázky téhož vývojáře (odhad proti skutečnosti), vlastní minulé projekty, a když nic není, obecná čísla z IT projektů. Poměr skutečnost/odhad z minula se násobí do nového odhadu [3] [produkt].
- IT projekty mají tlusté chvosty: průměrný přečerpaný rozpočet 27 %, ale každý šestý projekt přetáhl náklady v průměru o 200 % a termín skoro o 70 % [4]. Proto zátěžový test: unesla by firma, kdyby její největší projekt přetáhl o 400 % a přinesl jen 25–50 % plánovaného přínosu [4]?
- Proti velkým propadům: rozdělit velký projekt na menší části omezené rozsahem, složitostí a délkou, mít plán pro známá rizika a odhadovat referenční třídou [4].
### Kužel nejistoty: odhad je rozpětí
- Na začátku (první nápad) může být odhad 4× vyšší nebo 4× nižší než skutečnost, celkové rozpětí je 16×; kužel se zužuje jen rozhodnutími, která nejistotu odstraní: co produkt dělá a co ne, požadavky, návrh obrazovek [5].
- Závazek (pevný termín a cena) dává smysl až po zúžení kužele, zhruba po 30 % délky projektu; dřív je chyba odhadu 2× až 4× [5]. Krátké iterace (pod měsíc) zúží odhad jednotlivé dávky ze 4× na asi 1,6× [5].
- Odhad se proto chce a zapisuje jako rozpětí s datem a fází („dnes 120–300 hodin, po návrhu obrazovek upřesníme“), ne jako jedno číslo [5] [produkt].
- Termín za vývojáře se dál neslibuje (zákazníkům, majitelům, obchodu). Ven jde nejvýš horní hranice rozpětí po korekci z referenční třídy; u B2B SaaS slibovat zákazníkovi funkci k datu až po zúžení kužele [5] [produkt].
### Zadání: problém a cíl, ne hotové řešení
- Zadání popisuje uživatele, potřebu a důvod („Jako… potřebuji… abych…“); jinou formu jde použít, ale kdo, co a proč v ní být musí [9]. Zápis příběhu je jen připomínka rozhovoru; skutečný požadavek vzniká z rozhovoru, příkladů, pravidel a testů [8].
- Dobrý příběh splňuje INVEST: nezávislý, vyjednatelný (ne pevná smlouva na funkce), hodnotný, odhadnutelný, malý a testovatelný [6][7]. Malý = nejvýš pár člověkotýdnů práce; menší příběhy se přesněji odhadují [6]. Když zadavatel neumí říct, jak příběh otestovat, nejspíš ho sám nerozumí nebo nemá hodnotu [6].
- Velký příběh (epic, víc než pár týdnů) rozdělit na menší, které jdou dokončit v jedné iteraci [9]; dělit podle toho, co uživatel nově zvládne, ne podle technických vrstev (zvlášť databáze, zvlášť obrazovky) [8].
- Akceptační kritéria: seznam výsledků, podle kterých se pozná, že potřeba je splněná, často „hotovo, když…“ [9]; jasná a jednoznačná „smlouva“ mezi zadavatelem a vývojářem [7]. Šablona Given-When-Then (výchozí stav, akce, pozorovatelný výsledek) [7].
- Definice hotového (Definition of Done): společný písemný seznam, co musí splnit každá dodávka (otestováno, nasazeno, zdokumentováno), navíc ke kritériím jednotlivého příběhu [7]. Jen ústní dohoda ztrácí většinu hodnoty [7].
- MVP: do 3 měsíců od startu mít funkční minimální produkt, který řeší hlavní potřebu uživatele, a dávat ho uživatelům brzy, aby zpětná vazba měnila návrh [11]. U služby veřejné správy předchází ověřování prototypy (alpha), jejichž kód se počítá k zahození [10].
### Malé dávky místo jednoho velkého předání
- Dodávky často (víckrát měsíčně), ne milníky po měsících; prioritizovaný seznam funkcí a chyb (backlog) a správa verzí kódu [11].
- Malé dávky zkracují zpětnou vazbu; dávka, kterou nejde dokončit a zkontrolovat do týdne, je moc velká [14]. Rychlost a stabilita nejdou proti sobě, u většiny týmů rostou spolu [13].
- Měřit dodávku jde čtyřmi čísly z výzkumu DORA (Accelerate): jak často se nasazuje, za jak dlouho jde změna do provozu, kolik nasazení selže a jak rychle se provoz obnoví [13]. Pro malou firmu stačí sledovat první dvě a počet oprav po nasazení [produkt].
- Nejdřív omezené spuštění pro pár skutečných uživatelů (private beta), sbírat zpětnou vazbu, upravovat, a teprve pak pro všechny [10].
### Přejímka
- Každá dodávka se přebírá podle akceptačních kritérií jejích příběhů a definice hotového; co nesplní, se nepočítá jako hotové [7].
- Zkouška se skutečnými uživateli: časté testy použitelnosti [11]; ve firmě aspoň 2–3 lidé, kteří funkci budou používat, ji vyzkouší na svých skutečných případech, ne vývojář na testovacích datech [produkt].
- Kód a data patří firmě: kód ukládat do repozitáře firmy a do sdíleného repozitáře dát firmě přístup [12]; software třetích stran a data pod kontrolou zadavatele [11]. Minimum (kód, hosting, doména a databáze na účtech firmy, dokumentace) viz `system-replacement.md`.
- Na konci každé iterace musí být práce hotová, otestovaná, přístupná, nasazená, zdokumentovaná a bezpečná [12].
- Platby po milnících = po převzetí funkční dodávky, ne po odevzdání dokumentu nebo „hotové analýzy“ [11][12] [produkt].
- Záruční doba, ve které dodavatel opraví nahlášené chyby bez příplatku, a plán předání na konci spolupráce (transition-out) [11]. Při předání: repozitář s historií, přístupy převedené na firmu (hesla jen přes správce hesel), postup nasazení, který si druhý člověk vyzkoušel [produkt].
### Typ smlouvy z produktového pohledu
- Pevná cena vyžaduje pevný rozsah na začátku, tedy ve široké části kužele; dodavatel si přidá rezervu nebo každou změnu účtuje zvlášť [5] [produkt]. Hodí se na malý, přesně popsaný kus (kužel už je úzký) [produkt].
- Čas a materiál (sazba za hodinu) se stropem celkové částky dává pružnost a snadné ukončení, když se změní směr nebo kvalita nestačí; firma si ponechá, co už bylo dodáno [12]. Vyžaduje ale víc práce zadavatele během projektu [12] a průběžnou kontrolu kvality [12].
- Krátké období spolupráce s možností pokračovat, ne víceletý závazek [12]. Mix cenových modelů je v pořádku [11].
- B2B SaaS: vývoj je jádro produktu, takže dlouhodobě vlastní tým nebo stálý partner a smlouvy s plněním po iteracích; malá servisní firma kupuje spíš ohraničené kusy, kde pevná cena za malý krok dává smysl [produkt].
### Závislost na jednom vývojáři (bus factor)
- Bus (truck) factor: kolik lidí by muselo odejít, aby byl projekt ve vážných potížích. U 65 % ze 133 populárních open source projektů byl 2 nebo méně [15]. U jednoho vývojáře na volné noze je to 1 [produkt].
- Snižují ho malé dávky do repozitáře firmy, dokumentace k nasazení a druhý člověk, který nasazení zopakuje [12][14] [produkt]. Smluvní ochranu řeší `cfo-pravo`.

## Příklad akceptačního kritéria: zrušení rezervace zákazníkem
- Příběh: Jako zákazník chci zrušit rezervaci online, abych nemusel volat na recepci [9].
- Kritérium 1: Za předpokladu, že rezervace je za víc než 24 hodin, když zákazník klikne na „Zrušit“ a potvrdí, pak je termín uvolněný v kalendáři do 1 minuty a zákazník dostane e-mail s potvrzením [7].
- Kritérium 2: Za předpokladu, že rezervace je za méně než 24 hodin, když zákazník klikne na „Zrušit“, pak uvidí text s telefonem na recepci a rezervace zůstane beze změny [7].
- Kritérium 3: Zrušení se zapíše do historie rezervace s časem a tím, kdo ho provedl [produkt].
- Přejímka: dvě recepční to vyzkouší na 5 skutečných rezervacích v testovacím prostředí; hotovo, když projdou všechna tři kritéria a definice hotového [7][11].

## Jak to Produkt používá
- Každý odhad převede na rozpětí, opraví poměrem skutečnost/odhad z minulých zakázek a napíše, v jaké fázi kužele je [3][5].
- Zadání píše jako příběhy s akceptačními kritérii, kontroluje INVEST a dělí velké kusy pod jeden týden práce [6][9][14].
- Přejímku vede podle kritérií a zkoušky s uživateli; platbu doporučí uvolnit až po převzetí [11][12].
- Smlouvy nepodepisuje ani nevyjednává; produktové požadavky předá `cfo-pravo` a `coo-dodavatele`.

## Časté chyby
- Brát jedno číslo od vývojáře jako termín a dál ho slíbit zákazníkovi nebo majitelům [5].
- Myslet si, že pesimistický odhad plánovací klam vyřeší [1].
- Odhadovat jen z detailů vlastního plánu a nepodívat se, jak dopadly minulé zakázky [3].
- Sledovat průměrné přečerpání a přehlédnout, že každý šestý IT projekt přetáhne o 200 % [4].
- Zadat hotové řešení („udělej tlačítko“) místo problému a cíle, bez akceptačních kritérií [8][9].
- Chtít jedno velké předání na konci místo dodávek víckrát měsíčně [11][14].
- Platit za dokumenty a slíbené milníky, ne za převzatou funkční dodávku [11][12].
- Uzavřít pevnou cenu na nejasný rozsah a pak platit každou změnu zvlášť [5][12].
- Přebírat jen podle ukázky vývojáře bez zkoušky se skutečnými uživateli [11].
- Nechat kód v repozitáři vývojáře, bez záruky a bez plánu předání [11][12].

## Zdroje
[1] R. Buehler, D. Griffin, M. Ross, Exploring the „Planning Fallacy“: Why People Underestimate Their Task Completion Times, Journal of Personality and Social Psychology 67(3), 1994, s. 366–381 (studie 1: 33,9 vs. 55,5 dne, 29,7 %, 48,7 %), https://bear.warrington.ufl.edu/brenner/mar7588/Papers/buehler-et-al-1994.pdf, staženo 2026-12-17
[2] D. Kahneman, A. Tversky, Intuitive Prediction: Biases and Corrective Procedures, TIMS Studies in Management Science 12, 1979, s. 313–327 (původní text nešel otevřít; čerpáno z citací a parafrází v [1] a [3]: pojem planning fallacy, singulární vs. distribuční informace), staženo 2026-12-17
[3] B. Flyvbjerg, From Nobel Prize to Project Management: Getting Risks Right, Project Management Journal 37(3), 2006, s. 5–15 (vnější a vnitřní pohled, tři kroky referenční třídy), https://arxiv.org/abs/1302.3642, staženo 2026-12-17
[4] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (1 471 projektů, 27 %, 200 %, 70 %, zátěžový test, dělení projektů), https://arxiv.org/abs/1304.0265, staženo 2026-12-17
[5] S. McConnell, Software Development's Cone of Uncertainty, Construx Software, 2010 (white paper upravený z knihy Software Estimation: Demystifying the Black Art, Microsoft Press 2006: 4×/0,25×, 16×, závazky po zúžení, 1,6× v iteraci), https://www.construx.com/wp-content/uploads/2019/02/CxWhitePaper_ConeOfUncertainty.pdf, staženo 2026-12-17
[6] B. Wake, INVEST in Good Stories, and SMART Tasks, XP123, 2003-08-17 (Small, Testable), https://xp123.com/invest-in-good-stories-and-smart-tasks/, staženo 2026-12-17
[7] Agile Alliance, Agile Glossary: INVEST, Acceptance Testing, Given-When-Then, Definition of Done, https://www.agilealliance.org/glossary/ (hesla /invest/, /acceptance/, /given-when-then/, /definition-of-done/), staženo 2026-12-17
[8] M. Cohn, User Stories Applied: For Agile Software Development, Addison-Wesley 2004 (obsah knihy podle stránky autora https://www.mountaingoatsoftware.com/books/user-stories-applied); příběh jako připomínka rozhovoru, akceptační kritéria, dělení příběhů podle průvodce Mountain Goat Software https://www.mountaingoatsoftware.com/agile/user-stories, staženo 2026-12-17
[9] GOV.UK (Government Digital Service), Service Manual: Writing user stories, https://www.gov.uk/service-manual/agile-delivery/writing-user-stories, staženo 2026-12-17
[10] GOV.UK (Government Digital Service), Service Manual: How the alpha phase works; How the beta phase works, https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works a https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works, staženo 2026-12-17
[11] U.S. Digital Service, Digital Services Playbook (play 4 agile a MVP do 3 měsíců, play 5 rozpočty a smlouvy: časté dodávky, záruka, plán předání, kontrola nad daty), https://playbook.usds.gov/, staženo 2026-12-17
[12] 18F (GSA), De-risking Guide: Buying custom software development services (čas a materiál se stropem, 1–3 roky, kód v repozitáři zadavatele, kritéria hotové iterace), https://guides.18f.org/derisking-government-tech/buying-development-services/ (archiv k 2025-01-20), staženo 2026-12-17
[13] N. Forsgren, J. Humble, G. Kim, Accelerate: The Science of Lean Software and DevOps, IT Revolution 2018 (údaje o knize https://itrevolution.com/product/accelerate/); metriky podle DORA, DORA's software delivery performance metrics, https://dora.dev/guides/dora-metrics-four-keys, staženo 2026-12-17
[14] DORA (Google Cloud), Capabilities: Working in small batches, https://dora.dev/capabilities/working-in-small-batches/, staženo 2026-12-17
[15] G. Avelino, L. Passos, A. Hora, M. T. Valente, A Novel Approach for Estimating Truck Factors, ICPC 2016 (133 projektů na GitHubu, 65 % s truck factor ≤ 2), https://arxiv.org/abs/1604.06766, staženo 2026-12-17
