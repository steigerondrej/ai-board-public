# Technická rozhodnutí: co postavit, koupit nebo automatizovat a v jakém pořadí
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[15]
Kontext: CPTO malé nebo střední firmy (10–200 lidí, často služba, bez IT oddělení, se SaaS nástroji a vývojářem na volné noze, majitel není technik) dostane stanoviska `cpto-it`, `cpto-ai` a `cpto-produkt` a požadavky CRO, COO a CFO a skládá z nich jedno technické doporučení. Oborové detaily tu nejsou: TCO a migrace v `roles/cpto-it/knowledge/system-replacement.md`, cena AI v `roles/cpto-ai/knowledge/what-and-for-how-much.md`, pořadí požadavků v `roles/cpto-produkt/knowledge/priorities-and-roadmap.md`. Tahle kapitola řeší celek: vratnost, co vůbec stavět, závislosti a pořadí rozhodnutí, záznam a kontrolu specialistů. Pro firmu, která software prodává, platí jinak část o jádru (viz níže).

## Pravidla a postupy
### Vratná a nevratná technická rozhodnutí
- Typ 1 je nevratné rozhodnutí („jednosměrné dveře“), dělá se pomalu a s rozvahou; typ 2 je vratné a má padnout rychle, klidně u jednoho člověka [1]. Obecné pravidlo a 70 % informací [2] jsou ve sdílené kapitole `roles/cro/knowledge/owner-recommendations.md`.
- Velké organizace chybují těžkým postupem i u vratných věcí [1]. Malá firma bez IT chybuje spíš opačně: nevratnou věc udělá rychle, protože vypadá jako „jen nástroj“ [produkt].
- Technicky nevratné nebo drahé na návrat [produkt]:
  - **migrace dat s vypnutím starého systému**: nastavení, šablony a vazby často nejdou exportovat (detail v `system-replacement.md`);
  - **výpověď systému nebo propadlá lhůta**: po ní se za starou cenu a podmínky nejde vrátit;
  - **vlastní vývoj s jedním vývojářem**: kód, kterému rozumí jeden člověk, je závazek na roky, údržba tvoří většinu nákladů za dobu života;
  - **závislost**: úpravy hotového produktu na zakázku brání aktualizacím i odchodu [7]; integrace, na které stojí další procesy.
- Vratné bývá: zkušební licence, pilot na jedné partě nebo pobočce, automatizace se zachovaným ručním postupem, funkce za přepínačem [produkt].
- Z nevratného jde často udělat vratné: smlouva s výpovědí nejpozději po 2 letech [7], kód a přístupy na účtech firmy, starý systém ke čtení až do konce lhůty návratu [produkt].
### Stavět jen to, co firmu odlišuje
- Jádro (core) jsou procesy, projekty a funkce, které posilují to, čím se firma odlišuje; všechno ostatní je kontext [3]. Z kontextu se mají rok co rok brát lidi a peníze a přesouvat ho na partnery, software nebo zákazníky [3].
- Kontext bývá zároveň kritický (mission critical): nejde ho odbýt, a proto vytlačuje jádro [3]. Fakturace, mzdy a docházka jsou kritické, ale neodlišují: koupit a spolehlivě provozovat, nevyvíjet [3] [produkt].
- Každá složka se vyvíjí od vzniku (genesis) přes zakázkovou výrobu a produkt ke komoditě; vlevo je výhoda a nejistota, vpravo „náklad na provoz byznysu“ [6]. Metody závisí na kontextu, univerzální neexistuje; outsourcovat se má průmyslová část vpravo, na nové se experimentuje [4].
- Wardleyho pravidlo ve shrnutí Kaiserové: vznik a zakázkové stavět doma, produkt kupovat nebo vzít open source, komoditu odebírat jako službu [5]. Pozor: stádia popisují vyspělost trhu, ne vnitřní rozhodnutí; komoditní složku, která je jádrem, může dávat smysl postavit, a odpověď je často „postavit i koupit“ [5].
- Koupit, když hotový produkt pokryje většinu potřeb bez velkých úprav; i malé úpravy hotového softwaru smažou většinu jeho výhod [7].
- Servisní firma: skoro všechno je pro ni produkt nebo komodita, odlišuje ji služba, ne software. Vlastní vývoj jen jako tenká vrstva, kterou žádný produkt nemá a která přímo nese odlišení (napojení na hotové systémy, ne jejich náhrada) [produkt].
- Firma, která software prodává: její produkt je jádro a staví se; účetnictví, CRM nebo hosting zůstávají kontext a kupují se [3] [produkt]. Čísla a TCO na 3 roky jsou v `system-replacement.md`, žebříček u AI v `what-and-for-how-much.md`.
### Závislosti a pořadí rozhodnutí
- Nejdřív sepsat, které rozhodnutí mění jiné. Nekupovat doplněk, nestavět integraci a nezadávat vývoj nad systémem, od kterého možná odejdeme; tyto požadavky čekají na rozhodnutí o systému (stejné pravidlo pro roadmapu má `priorities-and-roadmap.md`) [produkt].
- Kritická cesta je řada závislých kroků, která určuje nejkratší možnou dobu celku; kroky na ní nemají rezervu a zpoždění kteréhokoli posune konec [12]. U náhrady systému typicky: test exportu, výběr, smlouva, migrace, souběh, vypnutí [produkt].
- **Lhůta smlouvy je skutečný termín rozhodnutí.** Počítá se zpět od konce výpovědní lhůty, ne od konce smlouvy. Přechod nedávat těsně ke konci smlouvy nebo licence, při skluzu by se musela prodloužit; rezerva měsíc nebo dva [8].
- Příklad [produkt]: smlouva končí 31. 12., výpověď 3 měsíce, tedy podat do 30. 9. Aby výpověď nebyla skok do tmy, musí být do té doby hotový test exportu, výběr a zkušební import vzorku; s rezervou 1 měsíc rozhodnout do 31. 8. Rozhodovat v listopadu už není rozhodnutí, jen prodloužení.
- Hodnota počkat: klasické DCF předpokládá pevný plán bez ohledu na vývoj [11]. V příkladu Kulatilaky měl projekt NPV −230 tis. USD, s možností odložit spuštění vyšel kladně a s možností skončit po etapách ještě výš [9]. Opci navrhnout tak, aby nevyužitá stála málo, a porovnávat cenu jejího vytvoření, ne uplatnění [10]. Finanční stránka je v `roles/cfo/knowledge/money-allocation.md`.
- Počkat se vyplatí, když přijde nová informace (cena AI rychle klesá, od 12. 1. 2027 nesmí cloud účtovat poplatky za změnu poskytovatele, viz `system-replacement.md`) a čekání nic nestojí; nevyplatí se, když mezitím propadne lhůta smlouvy [produkt].
- Po krocích: pilot, pak rozšíření, každý krok s **Úspěchem** a **Stopkou**; další krok až po splněném Úspěchu (pravidlo v `money-allocation.md`) [produkt].
### Záznam technického rozhodnutí (ADR)
- Krátký záznam na 1–2 strany: název, kontext (síly ve hře, i ty v napětí), rozhodnutí („Uděláme…“), stav (navrženo, přijato, nahrazeno s odkazem), důsledky kladné, záporné i neutrální; záznamy se číslují a čísla se znovu nepoužívají [13].
- Zrušené rozhodnutí se nemaže, jen označí jako nahrazené; smysl je, aby ho nástupce ani slepě nepřijal, ani slepě nezrušil [13]. Přijatý záznam se už nemění, nahrazuje se novým [14]. Do záznamu patří i zvážené alternativy, míra jistoty a co by mělo vést k přezkoumání [14]. Náš doplněk: vratnost, kdo rozhodl, Úspěch, Stopka a datum kontroly [produkt].
- Vzor [produkt]:
  ```
  ADR 7: Rezervace přecházejí na jiný SaaS · Stav: přijato 2026-08-28 (majitel)
  Kontext: současný systém zdraží o 40 % od 1. 1.; výpověď do 30. 9.; export zákazníků a budoucích rezervací ověřen, historie hodnocení nejde.
  Rozhodnutí: přejdeme na systém B; integraci na fakturaci a nové funkce rezervací neděláme do konce souběhu.
  Alternativy: zůstat s vyjednanou cenou (dodavatel slevu odmítl); vlastní vývoj (TCO 2,8× dražší).
  Důsledky: úspora asi 29 tis. Kč za 3 roky; ztráta historie hodnocení; 2 týdny zaškolení v říjnu. Nevratné po 31. 12.
  Úspěch: do 30. 11. 0 ztracených rezervací a obsluha přepnutá. Stopka: víc než 3 chybějící rezervace za týden, pak zpět na starý systém do 15. 12.
  Přezkoumat: 2027-06-30, nebo když B zdraží či ruší export.
  ```
### Kontrola specialistů
- Skládání názorů a rozpory řeší sdílená kapitola `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`; CPTO u technických stanovisek navíc hledá tyto chyby [produkt]:
  - **úspora bez měření kvality**: „AI ušetří 20 hodin“ bez chybovosti na vlastních vzorcích (`what-and-for-how-much.md`, `ai-quality-and-safety.md`);
  - **čas „ušetřený“, který se neuvolní**: počítá se jen méně placených hodin nebo nepřijatý člověk (`what-and-for-how-much.md`);
  - **optimistický odhad**: průměrný přeběh IT projektů 27 %, každý šestý v průměru 200 % rozpočtu [15]; odhad bez rozpětí vrátit (`briefs-estimates-and-acceptance.md`);
  - **závěr z jednoho srovnání**: jedna nabídka, jedno demo, jedna studie z velké firmy; chtít aspoň tři varianty včetně „zůstat“ (`system-replacement.md`).
- Čísla (uživatelé, licence, objem, ceny) ověřit proti soupisu systémů a datovému balíku, ne proti slovům dodavatele. Hledat, co chybí: kdo to provozuje, když vývojář odejde; co se stane s daty při odchodu; které další rozhodnutí tohle zablokuje [produkt].
### Migrace a přechod z pohledu vedení
- Postup (export, kontrolní součty, dark launch) má `system-replacement.md`. Vedení hlídá čtyři věci:
  - **souběh**: postupný přechod dovoluje řídit tempo [8], starý systém běží, dokud nový neprokáže výsledky;
  - **den vypnutí** dohodnutý předem, jinak lidé přechod odkládají nebo prodlužují starou smlouvu [8];
  - **plán návratu** předem: do kdy, kdo rozhodne a podle jakého čísla (Stopka) [produkt];
  - **sezóna**: nespouštět ve špičce ani při uzávěrce, kdy chybí lidé na zaškolení a chyba stojí nejvíc [produkt].

## Jak to CPTO používá
- U každého návrhu napíše, zda je vratný; nevratný jde majiteli s ADR, premortemem a lhůtou, vratný rozhodne se specialistou a zapíše jedním řádkem [1] [produkt].
- U každého „postavíme“ se zeptá, jestli to firmu odlišuje; když ne, chce hotový produkt nebo službu [3][4][7].
- Než pustí požadavek dál, zkontroluje, na kterém otevřeném rozhodnutí závisí, a seřadí rozhodnutí podle kritické cesty a lhůt smluv [8][12].
- Nic nenasazuje, nekupuje ani nevypovídá; peníze schvaluje CFO a majitel.

## Časté chyby
- Brát výpověď, migraci nebo vlastní vývoj jako vratný krok, protože „jde jen o nástroj“ [1] [produkt].
- Stavět vlastní fakturaci nebo docházku, protože jsou kritické; kritické neznamená odlišující [3].
- Upravovat hotový produkt na zakázku, místo nastavení, a tím si zavřít aktualizace i odchod [7].
- Koupit doplněk nebo postavit integraci k systému, o jehož výměně se právě rozhoduje [produkt].
- Rozhodovat o systému až po konci výpovědní lhůty, přepínat těsně před koncem smlouvy nebo v sezóně bez plánu návratu [8] [produkt].
- Odkládat bez důvodu: čekání má hodnotu jen tehdy, když přinese informaci a lhůta nepropadne [9][10] [produkt].
- Zapsat jen rozhodnutí bez kontextu, alternativ a data přezkoumání; za rok ho někdo slepě zruší [13][14].
- Převzít úsporu nebo odhad specialisty bez kvality, rozpětí a srovnání s variantou „zůstat“ [15] [produkt].

## Zdroje
[1] Jeffrey P. Bezos, 2015 Letter to Shareholders (Exhibit 99.1), Amazon.com, Inc., U.S. Securities and Exchange Commission, 2016, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm, rozhodnutí typu 1 a 2 a chyba velkých organizací, staženo 2026-12-17
[2] Jeffrey P. Bezos, 2016 Letter to Shareholders, Amazon (aboutamazon.com), 2017, https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders, 70 % informací a rychlá oprava, staženo 2026-12-17
[3] Geoffrey Moore, When in doubt, look different (přednáška a přepis, Business of Software 2009), Business of Software, https://businessofsoftware.org/2011/09/when-in-doubt-look-different-geoffrey-moore-at-business-of-software-video-transcript/, definice core a context, mission critical, brát zdroje z kontextu (kniha Dealing with Darwin, 2005, neotevřena), staženo 2026-12-17
[4] Simon Wardley, vlákno o metodách a outsourcingu podle mapy, 2018-07-17, https://threadreaderapp.com/thread/1019264174332043266.html, metody závisí na kontextu, outsourcovat průmyslovou část, staženo 2026-12-17
[5] Susanne Kaiser, Architecture for Flow, kapitola Build-or-Buy Decisions with Subdomain Types and Evolution Stages, InformIT (Pearson), 2026-02-25, https://www.informit.com/articles/article.aspx?p=3222355&seqNum=4, Wardleyho pravidlo stavět, koupit, odebírat a jeho meze, staženo 2026-12-17
[6] Ben Mosior, Learn Wardley Mapping: Landscape (tabulka stádií vývoje podle knihy S. Wardleyho Wardley Maps, CC BY-SA 4.0), bez data, https://learnwardleymapping.com/landscape/, čtyři stádia a jejich vlastnosti (kapitoly knihy na Medium nešly stáhnout), staženo 2026-12-17
[7] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Define your purchasing strategy, aktualizováno 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy, kdy koupit, nastavovat místo upravovat, výpověď do 2 let, staženo 2026-12-17
[8] GOV.UK Service Manual (Government Digital Service), Moving away from legacy systems, 2016-08-04, https://www.gov.uk/service-manual/technology/moving-away-from-legacy-systems, postupný přechod, den vypnutí, nepřepínat u konce smlouvy, rezerva, staženo 2026-12-17
[9] Nalin Kulatilaka, Valuing a New Venture with Real Options Analysis, CFO Magazine, listopad 1999 (na webu autora, Boston University; podle kap. 10 knihy M. Amram, N. Kulatilaka, Real Options, HBS Press 1999), https://people.bu.edu/nalink/papers/CFO_nalin.htm, hodnota odložení a etap, staženo 2026-12-17
[10] Peter J. Williamson, Strategy as Options on the Future, MIT Sloan Management Review, jaro 1999, https://sloanreview.mit.edu/?p=3143, levné opce, cena vytvoření proti uplatnění, staženo 2026-12-17
[11] Timothy A. Luehrman, Strategy as a Portfolio of Real Options, Harvard Business Review, září–říjen 1998, https://hbr.org/1998/09/strategy-as-a-portfolio-of-real-options, DCF předpokládá pevný plán (jen úvod, paywall), staženo 2026-12-17
[12] Pete Croswell, GEOG 871 Geospatial Technology Project Management, Lesson 5: Task Sequencing and Network Diagrams, Penn State College of Earth and Mineral Sciences, bez data, https://courses.ems.psu.edu/geog871/node/1745, definice kritické cesty a rezervy, staženo 2026-12-17
[13] Michael Nygard, Documenting Architecture Decisions, Cognitect blog, 2011-11-15, https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions, formát ADR, stav, nahrazení, staženo 2026-12-17
[14] Martin Fowler, Architecture Decision Record, martinfowler.com, 2026-03-24, https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html, alternativy, míra jistoty, kdy přezkoumat, neměnnost, staženo 2026-12-17
[15] B. Flyvbjerg, A. Budzier, Why Your IT Project May Be Riskier Than You Think, Harvard Business Review, září 2011 (otevřená verze arXiv:1304.0265), https://arxiv.org/abs/1304.0265, přeběh 27 % a 1 ze 6 projektů 200 %, staženo 2026-12-17
