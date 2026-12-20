# Zjišťování potřeb a test předpokladů před stavbou
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[17]
Kontext: Firma s 10–200 lidmi, která zvažuje postavit nebo rozšířit vlastní aplikaci, systém nebo digitální službu (pro zákazníky i pro vlastní lidi), typicky s jedním vývojářem na volné noze nebo malým dodavatelem a bez produktového týmu. Platí i pro firmu, která software prodává; kde se rada liší, je to napsané. Vedení rozhovorů a JTBD v marketingu řeší `roles/cro-zakaznik/knowledge/interviews-and-jtbd.md`, A/B testy webu `roles/cro-web/knowledge/ab-tests.md`, výběr a náhradu systému `roles/cpto-it/knowledge/system-replacement.md`, co a proč automatizovat `roles/coo-procesy/knowledge/what-to-automate.md`. Tady jen produktová část: jak zjistit, jestli problém existuje a jestli ho řešení vyřeší, dřív než se zaplatí stavba.

## Pravidla a postupy
### Nejdřív problém, pak řešení
- Zadání, které přijde jako hotové řešení („potřebujeme appku na X“), se nejdřív přeformuluje na problém, na kterém se pracuje [16]. Dobrá potřeba popisuje problém uživatele, ne možné řešení (potřebuje připomenutí, ne e-mail) [16].
- Názory a návrhy, které nepřišly od uživatelů, jsou předpoklady, které se musí ověřit výzkumem [16].
- Požadavek od stakeholdera (majitel, obchod, vedoucí provozu) není potřeba zákazníka. Neodmítat ani neodkývat: s ním projít, co nápad předpokládá, a zeptat se „stojí za to to dál zkoumat?“; když obstojí, porovnat ho s tím, co se už dělá, aby věděl, co jeho prioritou odsune [5].
- Otázky za požadavkem [produkt]: komu a v jaké situaci to pomůže, jak to ten člověk dělá dnes, co se stane, když to neuděláme, podle čeho poznáme, že to funguje.
- Fáze zjišťování (discovery) nic nestaví; má zjistit, kdo jsou uživatelé, čeho chtějí dosáhnout, jaká jsou omezení a jestli pokračovat. Zastavit po ní není selhání, když výzkum ukáže, že je to nejlepší [16]. Typicky 4–8 týdnů u veřejné služby [16]; u malé firmy stačí 1–3 týdny [produkt].
### Nejdřív zkontrolovat, co firma už má
- Služba nemá zdvojovat jinou existující službu a vždy se zvažují alternativy ke stavbě (obsah na webu, kampaň, změna postupu) [16].
- Pořadí [produkt]: 1) změnit postup bez softwaru; 2) funkce v nástroji, který firma už platí; 3) hotový produkt; 4) vlastní vývoj. Soupis nástrojů a duplicit je v `roles/cpto-it/knowledge/tools-and-costs.md`.
- Pravidlo [produkt]: nic za stovky tisíc Kč (nebo víc než měsíc práce vývojáře) bez dvou důkazů: že problém existuje u konkrétních lidí (minulé chování, ne názor) a že navržené řešení ho u nich řeší (test nebo pilot). Bez nich se stavba neschvaluje.
### Práce, kterou uživatel potřebuje udělat (JTBD produktově)
- Job je pokrok, o který člověk usiluje v konkrétní situaci; produkt si „najme“, když mu job vznikne. Má funkční, sociální i emoční stránku [6][7].
- Rozhoduje situace, ne vlastnosti produktu nebo demografie; stejný produkt se najímá na různé joby v různých chvílích [7].
- Produktově z toho plyne [produkt]: skutečným konkurentem nové funkce je dnešní obcházka (tabulka, WhatsApp, papír, kolega na telefonu). Když obcházka stačí a nikoho nebolí, funkce se nepoužije.
### Čtyři rizika produktu
- Před stavbou se posuzují čtyři rizika: hodnota (budou to zákazníci kupovat nebo uživatelé používat), použitelnost (zvládnou to ovládat), proveditelnost (postavíme to s naším časem, lidmi a technologií), životaschopnost (funguje to i pro ostatní části byznysu) [8].
- Velká rizika řešit brzy, hlavně hodnotu a životaschopnost [8]. Za hodnotu a životaschopnost odpovídá produktový manažer, za použitelnost designér, za proveditelnost vedoucí vývojář [8].
- Malá firma bez produktového týmu [produkt]: hodnotu a životaschopnost drží majitel procesu ve firmě, proveditelnost vývojář nebo dodavatel; dodavatel sám hodnotu neověří, platí se mu za stavbu.
- Torresová přidává pátý typ předpokladu, etický (proč si myslíme, že řešení nikomu neublíží); na přesném zařazení předpokladu nezáleží [4].
### Průběžné zjišťování potřeb
- Definice: přinejmenším týdenní kontakt se zákazníky, který vede tým, jenž produkt staví, formou malých výzkumných aktivit směřujících k žádanému výsledku [1].
- Strom příležitostí a řešení (opportunity solution tree): kořen = žádaný výsledek (chování zákazníka, které tým ovlivní), pod ním příležitosti (potřeby, bolesti, přání), pod nimi řešení a pod nimi testy předpokladů [2]. Rozhovory se zákazníky běží průběžně, týden co týden [2].
- Ne jedno řešení, ale zhruba tři pro stejnou příležitost, a jejich předpoklady testovat vedle sebe; otázka zní „které vypadá nejlépe?“, ne „je tohle dost dobré?“ [3].
- B2B SaaS: týdenní rytmus je reálný a nutný, zákazníků je dost [1]. Malá servisní firma s interní aplikací: stačí 1–2 rozhovory nebo pozorování týdně během zjišťování a pak měsíčně [produkt].
### Rozhovory o minulém chování
- Mluvit o životě člověka, ne o svém nápadu; ptát se na konkrétní minulé situace, ne na obecné zvyky a názory na budoucnost; víc poslouchat než mluvit [15]. Pochvala je slabý signál; silný je závazek (čas, doporučení, peníze) [15].
- Otázka „používal(a) byste…?“ nebo „zaplatil(a) byste…?“ nic neověří [15]. Postup rozhovoru, počet respondentů a zpracování: `roles/cro-zakaznik/knowledge/interviews-and-jtbd.md`.
- Co lidé říkají a co dělají, jsou dvě různé věci; rozhovory a dotazníky jsou slabý důkaz [11].
### Test předpokladů levně
- Testovat předpoklady, ne celé nápady; nejdřív ty, které jsou pro úspěch zásadní a mají nejméně důkazů (mapa předpokladů podle Blanda) [3][10]. Začít nejmenším rychlým testem, třeba data z provozu nebo stížnosti [3].
- Kritérium úspěchu stanovit před testem [3]. Většina testů dopadne hůř, než se čekalo; neúspěšný předpoklad ukáže, co změnit [3].
- Důkaz je tím silnější, čím blíž je skutečnému nákupu nebo použití: chování (nákup, používání, návrat) > deklarovaný záměr > názor [10][11].
- MVP je verze, která přinese nejvíc ověřeného učení o zákaznících s nejmenší námahou; nejde o minimální produkt [12].
- Levné testy [10][11][12] a kdy je použít [produkt]:
  - Falešné dveře (fake door): tlačítko nebo nabídka funkce, která ještě neexistuje, a měří se, kolik lidí klikne; blízko simulovaného prodeje [11]. Hodí se pro B2B SaaS a zákaznické aplikace; po kliknutí poctivě říct, že funkce se připravuje [produkt].
  - Concierge: službu dělá ručně člověk, zákazník dostane výsledek; ruční proces ověří, jestli má smysl automatizace [10]. U interních nástrojů nejlevnější test: týden to dělá administrátorka v tabulce [produkt].
  - Prototyp: hrubý, slouží jen k ověření předpokladů; drtivá většina nápadů se při testu neosvědčí [9]. Prototypy testovat se skutečnými lidmi, pokud to jde v terénu [17].
  - Pilot u pár zákazníků nebo na jedné pobočce: nejsilnější důkaz před plnou stavbou (skutečné použití) [10]; s předem daným kritériem úspěchu a stopkou [3][produkt].
### Výzkum s interními uživateli
- Zaměstnanci jsou uživatelé: interní služba má stejný standard jako veřejná a testuje se s lidmi, kteří úkol skutečně dělají [14]. Do potřeb patří i lidé, kteří službu provozují nebo podporují (dispečink, zákaznická linka) [16].
- Stávající postup není potřeba uživatele [14]. Dobré interní služby snižují náklady na zaškolení a čas na opravy chyb [14].
- Pozorovat lidi při práci, s jejich daty a zařízeními; ukáže překážky a jak je obcházejí [17]. Dotazník nestačí: odpovídá menšina a nejhlasitější stížnosti; pozorování odhalí lepíky, taháky a ústní předávání informací [13].
- Interní uživatelé nemají na výběr, proto se hodnota měří používáním a obcházkami (vede si to dál bokem?), ne spokojeností [produkt]. Zahrnout i lidi v terénu a na směnách, ne jen kancelář [produkt].

## Časté chyby
- Vzít požadavek majitele nebo obchodu jako zadání pro vývojáře, bez otázky, jaký problém řeší a pro koho [5][16].
- Ptát se „používali byste to?“ a souhlas brát jako důkaz poptávky [11][15].
- Postavit vlastní aplikaci na něco, co umí nástroj, který firma už platí [16].
- Testovat jen proveditelnost („vývojář říká, že to jde“) a přeskočit hodnotu a životaschopnost [8].
- Dovést do testu jediné řešení a hodnotit, jestli je „dost dobré“, místo porovnání aspoň tří [3].
- Stanovit kritérium úspěchu až po testu, podle toho, jak to dopadlo [3].
- Plést MVP s levnou první verzí celého produktu místo nejmenšího testu, který něco naučí [12].
- U interní aplikace se ptát vedoucích místo lidí, kteří úkol dělají, nebo spoléhat na dotazník bez pozorování [13][14].
- Udělat jednorázový výzkum na začátku a pak rok jen stavět, bez průběžného kontaktu s uživateli [1][17].

## Zdroje
[1] Teresa Torres, Continuous Discovery Habits, Product Talk LLC, 2021; definice ověřena přes rozhovor M. Suzuno, Creating value with continuous discovery: a discussion with Teresa Torres (Part 1), Productboard, 2021-06-30, https://www.productboard.com/blog/creating-value-with-continuous-discovery-a-discussion-with-teresa-torres-part-1/ (definice z knihy, assumption testy vs. rozhovory), staženo 2026-12-17
[2] Teresa Torres, Opportunity Solution Trees: Visualize Your Discovery to Stay Aligned and Drive Outcomes, Product Talk, 2023-12-06, https://www.producttalk.org/opportunity-solution-trees/ (čtyři úrovně stromu, rozhovory týden co týden), staženo 2026-12-17
[3] Teresa Torres, Assumption Testing: Everything You Need to Know to Get Started, Product Talk, 2023-10-18, https://www.producttalk.org/assumption-testing/ (testovat předpoklady, tři řešení, kritérium předem), staženo 2026-12-17
[4] Teresa Torres, Evaluating Solutions: The 5 Types of Assumptions that Underlie Our Ideas, Product Talk, 2023-10-11, https://www.producttalk.org/five-types-of-assumptions/ (pět typů předpokladů), staženo 2026-12-17
[5] Teresa Torres, Ask Teresa (and the Community): What Do You Do With Stakeholder Feature Requests?, Product Talk, 2023-12-20, https://www.producttalk.org/stakeholder-feature-requests/ (jak naložit s požadavkem stakeholdera; použita jen její vlastní odpověď), staženo 2026-12-17
[6] Clayton M. Christensen, Taddy Hall, Karen Dillon, David S. Duncan, Know Your Customers' "Jobs to Be Done", Harvard Business Review, září 2016, https://hbr.org/2016/09/know-your-customers-jobs-to-be-done (za paywallem, ověřen jen úvod), staženo 2026-12-17
[7] Christensen Institute, Jobs to Be Done (theory), nedatováno, https://www.christenseninstitute.org/theory/jobs-to-be-done/ (definice jobu, situace místo vlastností), staženo 2026-12-17
[8] Marty Cagan, The Four Big Risks, Silicon Valley Product Group, 2017-12-04, https://www.svpg.com/four-big-risks/ (čtyři rizika a kdo za ně odpovídá; totéž rozvádí kniha Inspired, 2. vyd., Wiley 2017, ta neotevřena), staženo 2026-12-17
[9] Marty Cagan, Product is Hard, přednáška na ProductTank London, záznam Mind the Product (autor zápisu neuveden), https://www.mindtheproduct.com/product-is-hard-by-marty-cagan/ (prototypy jen k učení, většina nápadů nevyjde), staženo 2026-12-17
[10] David J. Bland, Alexander Osterwalder, Testing Business Ideas, Wiley, 2019; čerpáno ze shrnutí Strategyzer, Testing Business Ideas: Book Summary and Key Takeaways, 2025-05-28, https://www.strategyzer.com/library/testing-business-ideas-book-summary (žádoucnost, proveditelnost, životaschopnost, mapa předpokladů, concierge, síla důkazů), staženo 2026-12-17
[11] Alexander Osterwalder, How strong is your innovation evidence?, Strategyzer, 2017-03-21, https://www.strategyzer.com/library/how-strong-is-your-innovation-evidence (říkají vs. dělají, simulovaný prodej), staženo 2026-12-17
[12] Eric Ries, Minimum Viable Product: a guide, Startup Lessons Learned, 2009-08-03, http://www.startuplessonslearned.com/2009/08/minimum-viable-product-guide.html (definice MVP; pojem rozvádí kniha The Lean Startup, Crown 2011, ta neotevřena), staženo 2026-12-17
[13] Therese Fessenden, Field Studies Should Inform Intranet Redesign, Nielsen Norman Group, 2018-07-08, https://www.nngroup.com/articles/field-studies-intranet-redesign/ (pozorování zaměstnanců vs. dotazník, obcházky), staženo 2026-12-17
[14] GOV.UK Service Manual (Government Digital Service), Designing services for government users, 2018-01-11, https://www.gov.uk/service-manual/design/services-for-government-users (interní služby stejný standard, zaměstnanci jsou uživatelé), staženo 2026-12-17
[15] Rob Fitzpatrick, The Mom Test, vlastním nákladem, 2013; kniha neotevřena, tři pravidla a signál závazku podle recenze Unusual Ventures, Rob Fitzpatrick's The Mom Test, 2024-10-31, https://www.unusual.vc/rob-fitzpatricks-mom-test/, staženo 2026-12-17
[16] GOV.UK Service Manual (Government Digital Service), How the discovery phase works, https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works, a Learning about users and their needs, https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs (problém místo řešení, nestavět v discovery, alternativy, lidé provozující službu), staženo 2026-12-17
[17] GOV.UK Service Manual, Contextual research and observation, https://www.gov.uk/service-manual/user-research/contextual-research-and-observation, a U.S. Digital Service, Digital Services Playbook, play 1 a 4, https://playbook.usds.gov/ (pozorování v prostředí uživatele, prototypy se skutečnými lidmi, pravidelné testování), staženo 2026-12-17
