# Kam dát peníze: alokace při omezené hotovosti
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[12]
Kontext: CFO malé s.r.o. (vzor: úklidová služba, 45 lidí, hotovost kolem spodní meze 1,5 mil. Kč, propad v lednu a únoru) dostává víc požadavků, než má volných peněz: marketing a obchod chce víc na reklamu, provoz chce stálé lidi do slabší pobočky, majitel chce vyplatit zisk nebo expandovat. CFO požadavky převede na stejné měřítko, seřadí je a doporučí; rozhoduje majitel. Výpočet jednoho rozhodnutí je v příručce Unit economics (`cfo-unit/knowledge/decision-economics.md`), financování v příručce Cash flow (`cfo-cash/knowledge/financing-and-crisis.md`).

## Pravidla a postupy
### Počítat rozdílové peněžní toky, ne hrubou částku požadavku
- Do rozhodnutí patří jen budoucí výnosy a náklady, které se mezi variantami liší; utopený náklad (už vynaložený) nejde ovlivnit a nepatří tam [1].
- Ušlá příležitost se počítá jako náklad: co firma ztratí tím, že druhou variantu nezvolí [1]. U omezené hotovosti je to přínos nejlepšího odmítnutého požadavku [produkt].
- Požadavek „300 tis. Kč na stálé lidi“ se převede na rozdíl proti dnešku: plný náklad stálých lidí minus ušetření brigádníci a přesčasy, plus přínos (méně stížností, udržení zákazníků). Rozpočítaná režie, která zůstane v obou variantách, se nepočítá [1] [produkt].
### NPV, návratnost a nejnižší bod hotovosti
- NPV: projekt s kladnou čistou současnou hodnotou se přijímá, se zápornou zamítá; ze dvou vzájemně se vylučujících se bere vyšší NPV [2][4].
- Návratnost (payback) = doba, za kterou se vrátí počáteční výdaj. Je jednoduchá a říká, jak dlouho jsou peníze vázané: čím kratší, tím vyšší likvidita projektu [3].
- Slabiny návratnosti: nebere v úvahu časovou hodnotu peněz ani riziko, ignoruje toky po bodu návratnosti a hranice „kolik let je ještě OK“ je libovolná [3]. Diskontovaná návratnost řeší jen časovou hodnotu peněz [5].
- Pravidlo [produkt]: u firmy, která sedí u spodní meze, se vedle NPV vždy uvádí návratnost a **nejnižší bod výhledu hotovosti** (obvykle únor) s projektem a bez něj. Požadavek s kladnou NPV, který stáhne nejnižší bod pod 1,5 mil. Kč, se nedoporučí v plné výši: rozdělit na kroky, posunout za sezónu, nebo krýt úvěrem se sladěnou splatností.
- Přednost likvidity před NPV u malé firmy s napjatou hotovostí neopírá tato kapitola o výzkum, je to pravidlo opatrnosti produktu 🟡 z obecné znalosti, neověřeno.
### Omezený kapitál: hodnota na korunu
- Index ziskovosti (PI) = současná hodnota přínosů / současná hodnota výdajů; přijmout při PI > 1. Rozhodnutí přijmout/zamítnout vychází stejně jako u NPV, navíc ale umí projekty seřadit [5].
- Při omezeném rozpočtu (capital rationing) se zamítnou projekty se zápornou NPV, zbytek se seřadí podle PI a bere se odshora, dokud peníze stačí; cílem je největší součet NPV v rámci rozpočtu [4].
- Řazení jen podle NPV jednotlivých projektů klame: dva menší projekty mohou dohromady přidat víc než jeden velký za stejné peníze [4].
- ACCA učí: u dělitelných projektů řadit podle PI, u nedělitelných porovnat NPV jednotlivých kombinací, které se vejdou do rozpočtu; patří k tomu i rozbor důvodů omezení [6]. Omezení na víc období se jedním PI vyřešit nedá 🟡 z obecné znalosti, neověřeno.
- Příklad [produkt]: volných 400 tis. Kč nad mezí. Expanze 400 tis., NPV 100 tis. (PI 1,25). Reklama 150 tis., NPV 75 tis. (PI 1,5) a stálí lidé 250 tis., NPV 75 tis. (PI 1,3). Reklama + lidé = NPV 150 tis., víc než expanze.
### Mezní, ne průměrná návratnost
- Zákon klesajícího mezního produktu: když se k pevnému vstupu přidávají další jednotky, přírůstek výstupu dřív nebo později klesá; příčinou je pevný vstup [7].
- U reklamy je „pevný vstup“ trh v dosahu firmy: další koruna přivede méně zákazníků než průměrná [7] [produkt]. Proto CFO chce od marketingu mezní cenu zákazníka (přírůstek výdajů / přírůstek zákazníků), ne průměrný CAC; postup a stropy jsou v příručce CRO `cro/knowledge/budget-and-max-customer-price.md`.
- PI požadavku na reklamu se počítá z mezních čísel. Když je známý jen průměr, CFO přínos sníží a označí ho jako odhad [produkt].
### Po krocích, s možností zastavit
- Klasické NPV předpokládá, že firma o projektu rozhodne jednou a neodchýlí se od plánu; možnost projekt opustit při špatném vývoji nebo rozšířit při dobré poptávce neřeší [8].
- Příklad z McKinsey: továrna za 100 mil. USD s NPV −20 mil. by se zamítla; když firma nejdřív zaplatí pilot za 10 mil. a továrnu postaví jen při úspěchu, vychází hodnota kladně [8].
- Hodnota pružnosti je největší u těsných rozhodnutí s NPV blízko nuly a vysokou nejistotou; u velmi kladné nebo velmi záporné NPV moc nepřidá [8].
- Opce nemůže mít zápornou hodnotu, takže možnost rozhodnout se později hodnotu projektu jen zvyšuje [9]. Strategie se finančně podobá spíš řadě opcí než jednomu plánu toků: něco se udělá hned, jiné se odloží, až bude jasněji [10].
- Pravidlo [produkt]: každý požadavek nad 100 tis. Kč dostane kroky (např. reklama 50 tis. na měsíc, stálí lidé nejdřív 2 místo 5) a ke každému kroku **Úspěch** (číslo a termín) a **Stopku** (číslo, při kterém se přestane). Další krok se uvolní jen po splněném Úspěchu.
### Přerozdělovat, ne kopírovat loňský rozpočet
- Hall, Lovallo a Musters (data 1 616 amerických firem, 1990–2005): u třetiny divizí byla alokace kapitálu téměř stejná jako loni (průměrná korelace 0,99), v celé ekonomice 0,92 [11].
- Horní třetina firem podle přerozdělování přesunula za 15 let v průměru 56 % kapitálu a měla zhruba o 30 % vyšší roční výnos akcionářům (TRS) než dolní třetina; o 13 % častěji se vyhnula převzetí nebo bankrotu [11].
- Pozor: v obdobích kratších než 3 roky měly firmy s vyšším přerozdělováním výnosy nižší [11]. Jde o velké víceoborové firmy; přenos na malou s.r.o. je úsudek [produkt].
- Doporučení článku: rozhodovací pravidla, která přenesou důkaz na toho, kdo si chce peníze ponechat, a kotvit alokaci na vnější měřítka, ne na loňský rozpočet [11]. Pro CFO [produkt]: každý rok začít od nuly, nikdo nemá nárok na „jako loni“.
### Optimismus v požadavcích
- Lovallo a Kahneman: většina velkých podnikových iniciativ nedosáhne očekávání kvůli optimismu manažerů [12]. Plánovací klam = sklon podceňovat dobu a náklady, i když člověk ví, že podobné úkoly se většinou zpozdily nebo předražily; manažeři přeceňují přínosy [12].
- Příčinou je pohled zevnitř (vlastní případ jako jedinečný). Lék je pohled zvenčí: srovnávací třída podobných minulých projektů [12].
- Postup v 5 krocích: vybrat srovnávací třídu, zjistit rozdělení výsledků, odhadnout pozici projektu v něm, posoudit spolehlivost odhadu, opravit intuitivní odhad směrem k průměru třídy [12].
- U malé firmy jsou srovnávací třída vlastní minulé požadavky (slíbený vs. skutečný přínos). Dokud data nejsou, CFO krátí přínosy z požadavků o 30 % a prodlužuje náběh o polovinu [produkt]. Toto procento nemá zdroj, je to výchozí nastavení produktu.
### Výplata zisku proti reinvestici a rezervě
- Pořadí, když hotovost nestačí na všechno [produkt]: (1) zákonné platby (mzdy, odvody, daně); (2) provoz a spodní mez 1,5 mil. Kč včetně sezónního propadu; (3) investice seřazené podle PI, po krocích; (4) rozdělení zisku.
- Výplata zisku musí projít kapitálovým a insolvenčním testem podle ZOK (příručka Právo, `cfo-pravo/knowledge/managing-director-and-llc.md`). Výplata v létě se počítá proti únorovému nejnižšímu bodu, ne proti zůstatku k datu výplaty [produkt].
- Rezerva nad spodní mezí není „volné peníze“: když výhled ukazuje, že ji propad spotřebuje, nejde ani do investic, ani do výplaty [produkt].
### Úvěr na financování požadavku
- Úvěr dává smysl jen tehdy, když očekávaná návratnost projektu (mezní, po korekci optimismu) převyšuje celý náklad úvěru včetně poplatků [produkt]; ceny úvěrů a srovnání s ČNB jsou v příručce Cash flow.
- Splatnost úvěru se sladí s účelem: sezónní propad krátkodobý rámec splacený v sezóně, expanze termínovaný úvěr splácený z jejího výnosu; investice z kontokorentu bere rámec příští zimě (příručka Cash flow).
- Hotovost z úvěru se nepočítá do podmínky typu „investujeme, až bude hotovost nad X“; platí čistá hotovost (příručka Cash flow).

## Jak to CFO používá
- Všechny požadavky převede na stejnou kartu: rozdílové toky po měsících, NPV, PI, návratnost, nejnižší bod hotovosti s projektem a bez, kroky s Úspěchem a Stopkou [1][3][4] [produkt].
- Přínosy z požadavků opraví o optimismus a u reklamy chce mezní čísla od CRO [7][12] [produkt].
- Majiteli předloží pořadí podle PI v rámci peněz nad spodní mezí, varianty kombinací a co by se stalo při výplatě zisku hned vs. po sezóně. Doporučí, nerozhoduje; každé rozhodnutí nad 50 tis. Kč měsíčně zapíše s Úspěchem, Stopkou a datem kontroly [4] [produkt].
- Na kontrole porovná slíbený a skutečný přínos a uloží ho do srovnávací třídy pro příští požadavky [12] [produkt].

## Časté chyby
- Hodnotit požadavek podle hrubé částky nebo započítat utopené a rozpočítané náklady [1].
- Řadit požadavky podle absolutní NPV, když peníze nestačí na všechny; správně je hodnota na korunu (PI) nebo nejlepší kombinace [4][6].
- Vybrat projekt s nejkratší návratností a přehlédnout, že po bodu návratnosti nic nepřináší [3].
- Schválit projekt s kladnou NPV, který v únoru stáhne hotovost pod spodní mez [produkt].
- Dát reklamě víc podle průměrného CAC, i když další koruna přivede dražší zákazníky [7].
- Zamítnout těsný projekt podle záporné NPV, i když se dá rozdělit na pilot a pokračování [8].
- Rozdělit peníze „jako loni“ bez porovnání s ostatními požadavky [11].
- Převzít přínosy z požadavku bez korekce a bez srovnání s podobnými minulými projekty [12].
- Vyplatit zisk podle zůstatku k datu výplaty bez výhledu na zimní propad a bez insolvenčního testu [produkt].
- Financovat dlouhodobou investici krátkodobým rámcem určeným na sezónu (příručka Cash flow).

## Zdroje
[1] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, staženo 2026-12-17
[2] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, kap. 16 How Companies Think about Investing (Summary, 16.2 NPV), 2026, https://openstax.org/books/principles-finance-2e/pages/16-summary, staženo 2026-12-17
[3] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.1 Payback Period Method, 2026, https://openstax.org/books/principles-finance-2e/pages/16-1-payback-period-method, staženo 2026-12-17
[4] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.5 Choosing between Projects, 2026, https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects, staženo 2026-12-17
[5] J. Dahlquist, R. Knight (OpenStax), Principles of Finance 2e, 16.4 Alternative Methods, 2026, https://openstax.org/books/principles-finance-2e/pages/16-4-alternative-methods, staženo 2026-12-17
[6] ACCA, Financial Management (FM) Syllabus and Study Guide September 2021 – June 2022, oddíl D4c (single-period capital rationing), 2021, https://www.accaglobal.com/content/dam/acca/global/PDF-students/acca/f9/studyguides/FM%20-%20Sept%2021-June%2022%20SG%20Final.pdf, staženo 2026-12-17
[7] S. A. Greenlaw, D. Shapiro, D. MacDonald (OpenStax), Principles of Economics 3e, 7.2 Production in the Short Run, 2022, https://openstax.org/books/principles-economics-3e/pages/7-2-production-in-the-short-run, staženo 2026-12-17
[8] T. E. Copeland, P. T. Keenan, How much is flexibility worth?, McKinsey Quarterly 1998 Number 2, s. 38–49, 1998, https://people.duke.edu/~charvey/Teaching/BA456_2006/McK98_2.pdf (kopie na stránkách Duke University), staženo 2026-12-17
[9] W. Parrott (ACCA), Using real options when making financial strategy decisions, studijní článek AFM (P4), bez data, https://accaglobal.com/an/en/student/exam-support-resources/professional-exams-study-resources/p4/technical-articles/real-options.html, staženo 2026-12-17
[10] T. A. Luehrman, Strategy as a Portfolio of Real Options, Harvard Business Review, září–říjen 1998, https://store.hbr.org/product/strategy-as-a-portfolio-of-real-options/98506 (ověřen jen abstrakt), staženo 2026-12-17
[11] S. Hall, D. Lovallo, R. Musters, How to put your money where your strategy is, McKinsey Quarterly, březen 2012, https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/how-to-put-your-money-where-your-strategy-is, staženo 2026-12-17
[12] D. Lovallo, D. Kahneman, Delusions of Success: How Optimism Undermines Executives' Decisions, Harvard Business Review, červenec 2003, https://hbr.org/2003/07/delusions-of-success-how-optimism-undermines-executives-decisions (ověřen jen úvod), a B. Flyvbjerg, M. Garbuio, D. Lovallo, Delusion and Deception in Large Infrastructure Projects, California Management Review 51(2), 2009, https://ora.ox.ac.uk/objects/uuid:3aa12b48-3281-412b-904a-cb5bbd9dca8e, staženo 2026-12-17
