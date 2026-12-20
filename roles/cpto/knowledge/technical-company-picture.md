# Technický obraz firmy na jedné stránce
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[12]
Kontext: CPTO malé nebo střední firmy (10–200 lidí, často služba, SaaS nástroje, vývojář na volné noze, bez IT oddělení) skládá stanoviska `cpto-it`, `cpto-ai` a `cpto-produkt` do jednoho obrazu pro majitele, který není technik. Detaily jsou u specialistů: soupis a náklady nástrojů `cpto-it/knowledge/tools-and-costs.md`, zdroj pravdy `cpto-it/knowledge/integration-and-data-flow.md`, MFA, zálohy a NIS2 `cpto-it/knowledge/access-and-security.md`, závislost na vývojáři `cpto-it/knowledge/system-replacement.md`. Tahle kapitola říká, co z toho jde na stránku a jak. U firmy, která software prodává, je technický dluh a závislost na lidech přímo v produktu; kde se rada liší, je to uvedené. Neplatí jako bezpečnostní audit ani právní posouzení.

## Pravidla a postupy
### Soupis: systémy, data a kdo co vlastní
- Základ obrazu je soupis hardwaru, softwaru, systémů a služeb, na kterých firma stojí; data se mají soupisovat a třídit přednostně [9]. Na stránku nejde celý soupis (ten drží `cpto-it`), jen 5–10 systémů, bez kterých se do týdne zastaví tržby nebo výplaty [produkt].
- U každého z nich jeden řádek: k čemu je, jaká pravda v něm žije (zákazníci, faktury, hodiny), **kdo je vlastník ve firmě** a **na čí jméno je účet** (firma, nebo konkrétní člověk) [produkt].
- Každé aktivum má mít jmenovaného vlastníka, který odpovídá i za řízení rizik, která se ho týkají [6].
### Co stojí na jednom člověku nebo jednom dodavateli
- „Truck factor“ je nejmenší počet lidí, jejichž odchod projekt ochromí; v 65 % ze 133 populárních open source projektů byl 1 nebo 2 [11]. Malá firma s jedním externím vývojářem má z definice 1 [produkt].
- Na stránku patří každé místo, kde platí aspoň jedno: systému rozumí jen jeden člověk; doména, hosting, kód, databáze nebo admin účet je na osobním jménu nebo u dodavatele; neexistuje druhý, kdo umí nasadit nebo obnovit; dodavatele nejde do 3 měsíců nahradit [produkt].
- Rizika dodavatelů se mají posoudit před uzavřením vztahu, ne až po problému [9]. Registr kybernetických rizik má pokrývat i dodavatele a partnery s jasným vlastníkem rizika [7].
- Ke každé závislosti jeden řádek s nápravou, ne s obavou: „kód převést na firemní účet do 31. 1., dokumentace nasazení do 28. 2., druhý vývojář si nasazení vyzkouší v březnu“ (minimum je v `system-replacement.md`) [produkt].
### Technický dluh řečí peněz
- Pojem zavedl Ward Cunningham (1992): první verze kódu je jako půjčka; malý dluh zrychlí vývoj, pokud se brzy splatí přepsáním, nebezpečné je nesplácet a každá minuta s „ne úplně správným“ kódem je úrok [1].
- Jistina je cena úklidu, úrok je práce navíc u každé změny. Fowlerův příklad: funkce za 4 dny místo 6, úklid za 5 dní [3]. Úrok se platí jen tam, kde se do kódu sahá, takže dluh v části, která se nemění, může zůstat [3].
- Čtyři druhy dluhu podle Fowlera: rozvážný a vědomý („vydáme teď, uklidíme potom“), lehkomyslný a vědomý („nemáme čas na návrh“), lehkomyslný a nevědomý (tým neví, co dělá) a rozvážný nevědomý (až po čase je vidět, jak to mělo být; nevyhnutelný) [2]. Majitel má vědět hlavně o druhém a třetím druhu, ty se zhoršují samy [2] [produkt].
- Cíl není nulový dluh, ale řízený; dluh je obchodní otázka, ne jen věc IT, a dá se popsat jako jistina, úrok, závazky (co se stane, když se neopraví) a ušlé příležitosti [4].
- Třídění pro stránku: velký dluh s velkým dopadem řešit hned, velký s malým naplánovat, malý s velkým sledovat, malý s malým jen zapsat [4].
- Na stránku jde dluh jen v penězích a čase: „úprava ceníku trvá 3 dny místo půl dne, za rok 8 úprav = 20 dní vývojáře, asi 190 tis. Kč při 1 200 Kč/h; úklid 6 dní, 58 tis. Kč“ [produkt]. Odhady úroku jsou odhady, ne měření; píše se rozpětí [3] [produkt].
- Firma, která software prodává: dluh zpomaluje roadmapu a tím tržby, takže splácení patří do plánu vývoje jako pravidelný podíl kapacity; číslo podílu domluví `cpto-produkt` s majitelem [4] [produkt].
### Registr technických rizik
- Riziko je funkce dopadu a pravděpodobnosti [5]. Slovní stupnice (velmi nízké až velmi vysoké) pomáhají sdělit výsledek rozhodujícím lidem [5].
- Postup pro malou firmu: kontext a co chránit, aktiva s vlastníky a dopadem, hrozby, slabiny, pravděpodobnost, riziko, priorita a odpověď: řešit, vyhnout se, přenést (pojištění přenese jen peníze, ne pověst ani právní dopad), přijmout [6].
- Matice 3×3 je snadná, ale svádí k chybám: u každého stupně napsat, co znamená (např. vysoký dopad = firma nemůže fakturovat déle než týden), a nevzbuzovat falešnou jistotu [6].
- Na stránce nejvýš 5 rizik. U každého: co se stane řečí byznysu, pravděpodobnost, dopad v Kč nebo dnech výpadku, vlastník, opatření a termín [produkt]. Odpověď „přijmout“ potvrzuje majitel, ne CPTO [7] [produkt].
- Kybernetická rizika patří do celkového registru rizik firmy, ne do zvláštní „IT“ tabulky, a rozhodnutí váží riziko spolu s náklady a přínosem [7].
### Kyberbezpečnost: co patří na stránku majitele
- Odpovědnost za kybernetická rizika nese vedení, i když je IT u dodavatele; majitel má určit, kdo ji ve firmě drží, a znát zákonné a smluvní požadavky [7][9].
- Na stránku jen vedoucí otázky: jaký výpadek firma unese a kolik ho stojí [9]; jsou zapnuté MFA a zálohy na klíčových systémech a byla zkoušena obnova (ano, ne, datum) [9]; existuje plán reakce na incident s kontakty a byl vyzkoušen [9]; jak firma stojí vůči NIS2 (závěr z `access-and-security.md`); zda zvážit pojištění [9].
- Bezpečnost nesmí stát na jednom člověku; je to věc celé firmy [12]. Detail nastavení (hesla, typy MFA, phishing) na stránku nepatří, má ho `cpto-it` [produkt].
### Jak mluvit s netechnickým majitelem
- Začít jeho cíli a mluvit o riziku pro byznys jeho slovy; bez zkratek a jmen produktů, popsat, co opatření dělá [8].
- Závěr první, krátké odstavce, jednostránkový přehled; stejná struktura pokaždé [8].
- Radit, ne školit: dát, co potřebuje k rozhodnutí; nezveličovat ani nestrašit, přiznat i problémy [8]. Každá položka končí otázkou „co od majitele potřebuji: rozhodnutí, peníze, nebo jen vědět“ [produkt].
### Vzorová kostra stránky
1. **Shrnutí** (3 věty): je technika v pořádku, co je nejvážnější, co majitel rozhoduje [8].
2. **Klíčové systémy** (5–10 řádků): k čemu, kde je pravda, vlastník, na čí jméno [produkt].
3. **Jeden člověk nebo dodavatel**: závislosti a náprava s termínem [11] [produkt].
4. **Technický dluh**: nejvýš 3 položky, úrok a jistina v Kč nebo dnech [3][4].
5. **Rizika**: nejvýš 5 z registru, s vlastníkem a termínem [6][7].
6. **Bezpečnost**: MFA, zálohy a test obnovy, plán incidentu, NIS2, každé ano/ne s datem [9].
7. **Rozhodnutí pro majitele**: jedno doporučení (postup v `cro/knowledge/owner-recommendations.md`, peníze přes `cfo/knowledge/money-allocation.md`).
- Na stránku nepatří: seznam všech nástrojů, technické názvy, úkoly specialistů bez dopadu, procenta „bezpečnostního skóre“ bez vysvětlení [6][8] [produkt].
### Incident jako signál ke změně obrazu
- Po incidentu sepsat zprávu: co se stalo, co se udělalo, poučení; před obnovou ověřit, že záloha není poškozená [9].
- U cloudu a SaaS zůstává na zákazníkovi vždy: jaká data tam dá, bezpečné nastavení služby a ověření, že služba splní jeho potřeby [10]. Dokumentace dodavatele říká, co dělá on; co zbývá, je úkol firmy [10] [produkt].
- Únik dat proto mění obraz firmy, ne jen hodnocení dodavatele: kdo měl přístup a proč, na čí jméno byl účet, která data tam vůbec nemusela být, jestli byl plán incidentu a fungoval [9][10] [produkt]. Každé zjištění dostane vlastníka a termín v registru [6].
- Právní posouzení a hlášení úniku osobních údajů má `cfo-pravo`, technická fakta `cpto-it` [produkt].
### Rytmus
- **Měsíčně:** stránka s posunem proti minulému měsíci (co je nového, co je hotové, co se zhoršilo) [produkt].
- **Čtvrtletně:** revize registru rizik a dluhu, soupis klíčových systémů a jmen na účtech. Kybernetická rizika aspoň dvakrát ročně, při změně častěji [7].
- **Okamžitě:** incident, odchod nebo výpadek klíčového člověka či dodavatele, velká změna systému [6][9] [produkt].

## Jak to CPTO používá
- Stanoviska specialistů čte nezávisle (postup v `cro/knowledge/conflicts-and-opinion-synthesis.md`) a hledá hlavně, co chybí: závislost na jednom člověku, kterou nikdo nezmínil, účet na osobním jménu, riziko bez vlastníka [produkt].
- Hlídá závislosti mezi rozhodnutími: nový systém nebo AI projekt nad kódem s velkým dluhem nebo s truck factorem 1 nejdřív vyžaduje nápravu závislosti [4][11] [produkt].
- Každé riziko a dluh převede na Kč nebo dny výpadku s rozpětím, než jde na stránku [5][6] [produkt].
- Nic nenasazuje ani nekupuje; doporučuje majiteli přes Chief of Staff.

## Časté chyby
- Ukázat majiteli celý soupis nástrojů a technické názvy místo dopadu na tržby a lhůty [8].
- Nevědět, na čí jméno jsou doména, hosting a kód, dokud vývojář neodejde [11] [produkt].
- Chtít nulový technický dluh, nebo naopak dluh nevykazovat vůbec [4].
- Splácet dluh v kódu, na který se nesahá, místo tam, kde se platí úrok [3].
- Hodnotit riziko jen slovem „vysoké“ bez definice stupně, vlastníka a termínu [6].
- Nechat kybernetická rizika v IT tabulce mimo hlavní registr a rozhodnutí vedení [7].
- Po úniku dat řešit jen dodavatele a nezměnit nic ve vlastním nastavení, přístupech a datech [10].
- Hlásit zálohy jako „máme“ bez data posledního testu obnovy [9].
- Strašit nebo zlehčovat; obojí bere stránce důvěryhodnost [8].

## Zdroje
[1] W. Cunningham, 1992, The WyCash Portfolio Management System, OOPSLA '92 Experience Report, http://c2.com/doc/oopsla92.html (metafora dluhu, úrok, nesplácený dluh), staženo 2026-12-17
[2] M. Fowler, 2009-10-14, Technical Debt Quadrant, martinfowler.com, https://martinfowler.com/bliki/TechnicalDebtQuadrant.html (čtyři druhy dluhu), staženo 2026-12-17
[3] M. Fowler, 2019-05-21, Technical Debt, martinfowler.com, https://martinfowler.com/bliki/TechnicalDebt.html (jistina a úrok, příklad 4 a 6 dní, úrok jen v měněném kódu), staženo 2026-12-17
[4] K. Schelfaut, P. P. Shukla, 2025-02-17, How to Manage Tech Debt in the AI Era, MIT Sloan Management Review, https://sloanreview.mit.edu/article/how-to-manage-tech-debt-in-the-ai-era (dluh jako obchodní otázka, ne nula, čtyři pohledy, třídění PAID), staženo 2026-12-17
[5] NIST, 2012-09, SP 800-30 Rev. 1 Guide for Conducting Risk Assessments, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf (definice rizika, slovní stupnice, odpovědi na riziko), staženo 2026-12-17
[6] NCSC, 2023-06-23, A basic risk assessment and management method (Risk management v2.0), https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method (11 kroků, vlastník aktiva, matice 3×3 a její limity, odpovědi na riziko), staženo 2026-12-17
[7] NCSC, 2023-03-30 (revize 2025-04-08), Cyber Security Toolkit for Boards: Risk management for cyber security, https://www.ncsc.gov.uk/collection/board-toolkit/risk-management-for-cyber-security (registr v hlavním registru, dodavatelé, apetit, revize aspoň dvakrát ročně), staženo 2026-12-17
[8] NCSC, 2024-10-07 (revize 2025-04-08), Board-level cyber discussions: communicating clearly, https://www.ncsc.gov.uk/guidance/board-level-cyber-discussions-communicating-clearly (jak mluvit s vedením), staženo 2026-12-17
[9] NIST, 2024-02, SP 1300 NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf (Govern, Identify, Respond, Recover: odpovědnost, soupis, registr rizik, dodavatelé, plán incidentu, zpráva po incidentu), staženo 2026-12-17
[10] NCSC, 2022-05-10 (revize 2023-06-07), Cloud security shared responsibility model, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/cloud-security-shared-responsibility-model (co zůstává na zákazníkovi u SaaS), staženo 2026-12-17
[11] G. Avelino, L. Passos, A. Hora, M. T. Valente, 2016, A Novel Approach for Estimating Truck Factors, ICPC 2016, https://arxiv.org/abs/1604.06766v1 (definice truck factor, 65 % ze 133 projektů má 1–2), staženo 2026-12-17
[12] NCSC, 2026-04-09 (revize 2026-07-21), Small Business Guide, https://www.ncsc.gov.uk/collection/small-business-guide (bezpečnost není věc jednoho člověka), staženo 2026-12-17
