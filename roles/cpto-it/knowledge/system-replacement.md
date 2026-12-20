# Náhrada systému: zůstat, koupit jiný, postavit vlastní
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17; po 12. 1. 2027 ověřit, že poplatky za změnu poskytovatele opravdu zmizely) · Zdroje: [1]–[11]
Kontext: Malá servisní firma (do zhruba 50 lidí), která řeší, co s klíčovým systémem (rezervace, fakturace, docházka), když zdraží, přestane stačit nebo končí smlouva. Platí pro technickou stránku: celkové náklady (TCO) na 3 roky, build vs buy, migrace dat, načasování a návrat. Obchodní stránku dodavatele (cena, SLA, výpovědní lhůty smlouvy, plán B) řeší `roles/coo-dodavatele/knowledge/contracts-sla-and-dependency.md`, smlouvy a právo `cfo-pravo`. Neplatí pro firmy s vlastním IT týmem, tam je vlastní vývoj jiná úloha.

## Pravidla a postupy
### Tři možnosti a co se počítá
- Vždy se porovnají aspoň tři varianty: zůstat (i s vyjednáním ceny), koupit jiný hotový systém (SaaS), postavit vlastní [produkt].
- Do rozhodnutí patří jen budoucí náklady a výnosy, které se mezi variantami liší; už zaplacené zavedení současného systému je utopený náklad a nepočítá se [5].
- Ušlá příležitost se počítá: čas lidí na migraci chybí jinde [5].
- Make or buy: relevantní jsou náklady, které se liší, a fixní náklady, kterým se dá vyhnout; vedle čísel se posuzuje, že při nákupu závisí firma na dodavateli v kvalitě, termínech a ceně [6].
- Počítat co nejúplnější cenu postavení i nákupu a předem si určit strop, kolik je výsledek firmě maximálně za to [1]. Cílem je nejnižší TCO včetně rizika závislosti na dodavateli [2].
- Koupit dává smysl, když hotový produkt pokryje většinu potřeb; postavit dává větší kontrolu nad požadavky [1]. Hotový produkt raději nastavovat než upravovat na zakázku, úpravy pak brání aktualizacím i odchodu [1].
### Údržba vlastního vývoje
- Vývojem náklady nekončí: údržba a další vývoj tvoří v empirických studiích 60 % až přes 90 % celkových nákladů na software za dobu jeho života [8]. Americká státní správa dává na provoz a údržbu existujících systémů zhruba 80 % výdajů na IT [9].
- Roční objem údržby odpovídá podílu kódu, který se za rok přidá nebo změní (maintenance change factor v modelu COCOMO II) [7].
- Pro odhad TCO bereme roční údržbu 15–20 % ceny vývoje 🟡 z obecné znalosti, neověřeno (primární zdroj s tímto číslem jsem nenašel). Proto se počítá i citlivost na 10 % a 30 % [produkt].
- IT projekty přetahují: ve vzorku 1 471 projektů byl průměrný přečerpaný rozpočet 27 % a každý šestý projekt přečerpal v průměru o 200 % a termín asi o 70 % [10]. Nabídka na vývoj se proto počítá i s rezervou [produkt].
### Závislost na jednom vývojáři
- Systém, kterému rozumí jen pár lidí, je riziko: nedostatek odborníků na údržbu kritického systému je podle GAO významné riziko a firma za ně platí příplatek [9].
- Ztráta lidí, nejasné vlastnictví a chybějící dokumentace migraci brzdí a prodražují, protože se systém musí nejdřív znovu pochopit [4].
- Minimum u vlastního vývoje: zdrojový kód a přístupy (hosting, doména, databáze) na účtech firmy, dokumentace a druhý člověk, který si nasazení vyzkoušel [produkt].
### Migrace dat
- Při migraci se data skoro vždy přenášejí, potřebují tedy plán stejně jako systém; firma má mít soupis, jaká data má a kde [4].
- Exportovatelná data podle Data Actu jsou vstupní a výstupní data včetně metadat, která vytvořil zákazník; nepatří sem data a nástroje chráněné jako duševní vlastnictví nebo obchodní tajemství poskytovatele (čl. 2 bod 38) [11]. Nastavení, šablony a vazby uvnitř systému proto nemusí jít přenést [produkt].
- Co obvykle jde: zákazníci, adresy, budoucí rezervace, ceník. Co často nejde nebo jen jako tabulka: historie zakázek s vazbami, hodnocení, odeslané SMS, automatizace 🟡 z obecné znalosti, neověřeno.
- Test: zkušební import vzorku, pak celý import a kontrolní součty (počet zákazníků, počet a součet zakázek za měsíc) proti starému systému, postup v `integration-and-data-flow.md` [produkt].
- Před přepnutím vyzkoušet nový systém naostro: dotazy posílat do nového i starého a porovnat výsledky (dark launch) [3]. Prototyp má být realistický, ne zjednodušený model [3].
### Načasování, vratnost a plán návratu
- Den vypnutí starého systému se dohodne předem; rezerva měsíc nebo dva skluzu, víc ne [3].
- Přepnutí nedávat těsně před konec smlouvy nebo licence starého systému; při skluzu by se musela prodloužit [3]. Smlouvy podle možnosti s výpovědí nejpozději po 2 letech a s malými náklady na odchod [1].
- Přepínat mimo sezónu a mimo měsíční uzávěrku (fakturace, mzdy) [produkt].
- Plán návratu: do kdy se dá vrátit, kdo o tom rozhodne a podle čeho (např. víc než N chybějících rezervací za týden); starý systém zůstává do té doby v provozu jen ke čtení [produkt].
### Data Act technicky (lhůty a smlouvy viz coo-dodavatele)
- Poskytovatel cloudové služby nesmí bránit přenosu exportovatelných dat k jinému poskytovateli (čl. 23) a smlouva musí obsahovat seznam dat, která jde přenést (čl. 25 odst. 2 písm. e) [11].
- Od 12. 1. 2027 nesmí poskytovatel za změnu poskytovatele účtovat žádné poplatky; do té doby jen snížené, nejvýš přímé náklady změny (čl. 29) [11].
- Kde chybí společné normy, provede poskytovatel na žádost export všech exportovatelných dat ve strukturovaném, běžně používaném a strojově čitelném formátu (čl. 30 odst. 5) [11].
- Služby vyvinuté na zakázku a nenabízené v katalogu jsou z části povinností vyjmuté, mimo jiné ze zákazu poplatků (čl. 31) [11]. U vlastního vývoje se export a předání musí zajistit smlouvou s vývojářem [produkt].

## Počítaný příklad: rezervační systém zdraží o 40 %
- Výchozí stav: rezervační systém za 4 500 Kč měsíčně zdraží o 40 % na 6 300 Kč. Rozdíl 1 800 Kč měsíčně, za 3 roky 64 800 Kč. To je částka, o kterou jde.
- A) Zůstat: 6 300 × 36 = 226 800 Kč.
- B) Jiný SaaS za 4 200 Kč měsíčně: 4 200 × 36 = 151 200 Kč, migrace (export, import, test, zaškolení, interní hodiny) 40 000 Kč, 1 měsíc souběhu starého systému 6 300 Kč. Celkem 197 500 Kč, o 29 300 Kč méně než A.
- C) Vlastní vývoj, nabídka 450 000 Kč, 4 měsíce vývoje: starý systém po dobu vývoje 4 × 6 300 = 25 200 Kč, hosting 1 500 Kč × 32 měsíců = 48 000 Kč, údržba 20 % ročně = 90 000 Kč × 32/12 = 240 000 Kč. Celkem 763 200 Kč.
- Citlivost C: údržba 10 % → 643 200 Kč; s průměrným přečerpáním 27 % u vývoje (571 500 Kč) a údržbou 20 % → 884 700 Kč [10]. I v nejlepším případě je C asi 2,8× dražší než A.
- Závěr: B ušetří 29 300 Kč za 3 roky, ale jen když migrace nepřesáhne 40 000 Kč a firma o nic nepřijde; strop migrace, při kterém se B ještě vyplatí, je (6 300 − 4 200) × 36 − 6 300 = 69 300 Kč. První krok je vyjednat se současným dodavatelem cenu, s nabídkou B v ruce; C dává smysl jen tehdy, když hotové systémy nepokryjí potřebu, ne kvůli ceně (výpočet [produkt], princip [1][5][6]).

## Jak to Systémy a IT používá
- U každé otázky „zůstat, nebo změnit“ dá tabulku tří variant s TCO na 3 roky, citlivostí údržby a rezervou na přečerpání, a jmenuje, kdo co udělá; rozhoduje CPTO, peníze nad limit CFO a majitel [1][10] [produkt].
- Před doporučením změny ověří technicky export ze stávajícího systému (co jde ven, v jakém formátu, co chybí) [11].
- Navrhne termín přepnutí mimo sezónu a uzávěrku, s rezervou a dostatečně před koncem smlouvy, a plán návratu [3] [produkt].
- U vlastního vývoje trvá na kódu a přístupech na účtech firmy a na dokumentaci [4][9] [produkt].
- Nic nekupuje, nevypovídá ani nemigruje; obchodní jednání předá `coo-dodavatele`.

## Časté chyby
- Porovnat jen měsíční cenu a zapomenout migraci, souběh a interní čas [1][5].
- Počítat vlastní vývoj bez údržby nebo s údržbou „až bude potřeba“ [7][8].
- Věřit nabídce na vývoj bez rezervy na přečerpání [10].
- Do rozhodnutí počítat, kolik už stálo zavedení současného systému [5].
- Zjistit, co nejde exportovat, až po výpovědi [4][11].
- Přepínat v sezóně nebo týden před koncem smlouvy starého systému [3].
- Nechat zdrojový kód a hosting na účtu vývojáře [9] [produkt].

## Zdroje
[1] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Define your purchasing strategy, aktualizováno 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy, staženo 2026-12-17
[2] GOV.UK Service Manual (Government Digital Service), Choosing technology: an introduction, aktualizováno 2024-10-15, https://www.gov.uk/service-manual/technology/choosing-technology-an-introduction, staženo 2026-12-17
[3] GOV.UK Service Manual (Government Digital Service), Moving away from legacy systems, 2016, https://www.gov.uk/service-manual/technology/moving-away-from-legacy-systems, staženo 2026-12-17
[4] GOV.UK (Central Digital and Data Office), Managing legacy technology, aktualizováno 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology, staženo 2026-12-17
[5] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, staženo 2026-12-17
[6] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.3 Evaluate and Determine Whether to Make or Buy a Component, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-3-evaluate-and-determine-whether-to-make-or-buy-a-component, staženo 2026-12-17
[7] B. Boehm a kol. (University of Southern California), COCOMO II Model Definition Manual, verze 1.4, odd. 2.3.5 Applications Maintenance, https://www.cs.montana.edu/courses/spring2004/352/public/cocomo/modelman.pdf, staženo 2026-12-17
[8] J. Koskinen (University of Eastern Finland), Software Maintenance Costs, přehled empirických studií, 2015, https://ocw.unican.es/pluginfile.php/2171/course/section/2000/SMCOSTS.pdf, staženo 2026-12-17
[9] U.S. Government Accountability Office, GAO-25-107795 Information Technology: Agencies Need to Plan for Modernizing Critical Decades-Old Legacy Systems, 2025-07-17, https://files.gao.gov/reports/GAO-25-107795/index.html, staženo 2026-12-17
[10] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (plný text v otevřené verzi arXiv:1304.0265), https://arxiv.org/abs/1304.0265, staženo 2026-12-17
[11] Evropský parlament a Rada EU, Nařízení (EU) 2023/2854 (Data Act), čl. 2 bod 38, čl. 23, 25, 29, 30, 31, https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:32023R2854, staženo 2026-12-17 (načteno přes prohlížeč)
