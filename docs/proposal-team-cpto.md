# Návrh: tým CPTO (17. 12. 2026)

Stav: **schváleno majitelem 17. 12. 2026** (pořadí IT, AI, Produkt, CPTO; Produkt původně v lehčí verzi, **při stavbě 17. 12. majitel změnil na plnou verzi s 5 kapitolami**; hranice u IT dodavatelů; zapnutí modulu CPTO v testovací firmě). Postup je stejný jako u CRO, COO a CFO (`docs/proposal-team-cro.md`, `-coo.md`, `-cfo.md`): role se staví po jedné, příručka vzniká z primárních zdrojů a každá role skládá šetrnou zkoušku (8 otázek, 1 běh) nad testovací firmou Čistě s.r.o.

## Z čeho návrh vychází
- **Organigram** vede CPTO jako **modul**, tedy volitelného člena boardu. Pod ním jsou tři specialisté: Produkt, Systémy a IT, AI a automatizace. Datový analytik je hotový a zapnutý vždy, bez modulu CPTO spadá pod Chief of Staff.
- **Testovací firma** má dnes CPTO vypnuté (`company.md`: „CPTO ne“). Bez zapnutí by role neměla na čem skládat zkoušku.
- **Technické věci už v testovací firmě visí bez vlastníka:**
  - rezervační systém zdražuje o 40 % od 1. 3. a o setrvání se rozhoduje do 20. 1.,
  - automatizace přeplánování za 60 tis. čeká, až se rozhodne o systému,
  - únik dat u dodavatele kvůli ukradenému heslu,
  - rezervace se nepárují s účetnictvím,
  - marže po zakázkách není napojená (`connect.md`),
  - konverze v GA4 jsou zdvojené.
- **Co už pokrývají jiní:**

  | Téma | Kdo ho má |
  |---|---|
  | Co automatizovat a proč, včetně základu AI Act (příloha I) | `coo-procesy` |
  | Cena, SLA, plán B a Data Act u dodavatelů | `coo-dodavatele` |
  | GDPR firmy jako správce, smlouva se zpracovatelem, únik dat | `cfo-pravo` |
  | Měření a tagy | `cro-mereni` |
  | Web a konverze | `cro-web` |
  | Kvalita a připravenost dat | `analytik` |

  Tým CPTO tyhle věci psát znovu nebude, jen na ně odkáže. Jeho věcí je **jak a za kolik**: technické řešení, výběr nástroje, stavět nebo koupit, bezpečnost a kvalita AI.
- **Pro koho je modul:** pro firmy, které mají vlastní software nebo zákaznickou aplikaci, víc systémů napojených na sebe, nebo chtějí automatizovat s AI. Malá firma s Excelem a jedním SaaS ho zapínat nemusí.

## Pořadí a proč
1. **Systémy a IT** (`cpto-it`): týká se skoro každé firmy. Nástroje a jejich náklady, přístupy a odchody lidí, zálohy, kyberbezpečnost pro malou firmu, integrace a tok dat, náhrada systému. Únik dat v testovací firmě ukázal, že tohle chybí nejvíc.
2. **AI a automatizace** (`cpto-ai`): nejžádanější téma. Stavět nebo koupit, cena a kvalita AI (měření, halucinace, člověk v procesu) a povinnosti podle AI Act pro firmu, která AI používá. Na tuhle roli čeká `coo-procesy` s otázkou „jak a za kolik“.
3. **Produkt** (`cpto-produkt`): **postavena plná verze, 5 kapitol** (změna majitele 17. 12.: zjišťování potřeb, priority a roadmapa, zadání, odhady a přejímka, metriky a product-market fit, spuštění a život funkce). Původní návrh lehčí verze se 3 kapitolami: Hodí se jen firmě, která vyvíjí vlastní software nebo zákaznickou aplikaci: zjišťování potřeb, priority vývoje, zadání a přejímka od vývojáře nebo dodavatele. U služby bez vlastního softwaru by se přetahovala s CRO (web) a COO (služba).
4. **CPTO** na konec.

Všichni: model Opus, jen čtení (nic nenasazují, nekupují, nemění v systémech, nedávají nikomu přístupy), výstup pro CPTO, krátký dotaz do 20 řádků (jen na položenou otázku), stanovisko do 30.

## Role

### Systémy a IT (`cpto-it`)
- **Odpovídá na otázku:** Máme správné nástroje, bezpečně nastavené a napojené na sebe, a co nás stojí?
- **Nikdy nedělá:**
  - nemění nastavení ani přístupy, nic nekupuje ani nevypovídá;
  - obchodní stránku dodavatele (cena, SLA, plán B) nechává `coo-dodavatele`, smlouvy a GDPR `cfo-pravo`;
  - tagy a měření nechává `cro-mereni`.
- **Příručka:**
  1. **Nástroje a náklady.** Soupis systémů, kdo je vlastní, licence za uživatele, celkové náklady, duplicity.
  2. **Přístupy a bezpečnost malé firmy.** Vícefázové ověření (MFA), správa hesel, nástup a odchod člověka, zálohy (pravidlo 3-2-1), phishing. Zdroje: NÚKIB (doporučení pro malé subjekty), ENISA (SME cybersecurity), NIST CSF 2.0 Small Business Quick Start; posoudit, jestli se na malou firmu vztahuje zákon o kybernetické bezpečnosti 264/2025 Sb.
  3. **Integrace a tok dat.** Kde je která pravda, API a exporty, párování systémů, co dělat při nesouladu (spolu s analytikem).
  4. **Náhrada systému a závislost.** Stavět, koupit nebo zůstat, technický export dat a migrace, výpovědní lhůty v praxi (Data Act jen odkazem).
- **Zkouška (témata):**
  - sdílené heslo k rezervačnímu systému a bývalá zaměstnankyně, která má dál přístup;
  - ukradené heslo technika dodavatele: co mělo být nastavené;
  - rezervační systém +40 %: zůstat, přejít jinam, nebo si postavit vlastní;
  - rezervace se nepárují s účetnictvím;
  - zálohy jen v cloudu dodavatele;
  - pět nástrojů na totéž;
  - „dejme všem admin práva, ať to jde rychle“.
- **Data navíc do testovací firmy:** soupis systémů s cenami a uživateli, kdo má jaký přístup, nabídky dvou jiných rezervačních systémů, nabídka vývojáře na vlastní systém.

### AI a automatizace (`cpto-ai`)
- **Odpovídá na otázku:** Čím a za kolik automatizovat a je to bezpečné a v souladu s pravidly?
- **Nikdy nedělá:**
  - nic nenasazuje ani nekupuje;
  - co a proč automatizovat rozhoduje `coo-procesy`;
  - neposuzuje GDPR za právníka (`cfo-pravo`), jen označí, kde je potřeba.
- **Příručka:**
  1. **Stavět, koupit, nebo nechat člověka.** Celkové náklady, náklady na provoz modelů (tokeny), údržba, závislost na dodavateli.
  2. **Kvalita a bezpečnost AI.** Jak měřit (sada testovacích případů, přesnost proti člověku), halucinace, člověk v procesu, únik dat do modelu. Zdroje: NIST AI RMF 1.0 a Generative AI Profile, OWASP Top 10 pro LLM aplikace, dokumentace výrobců modelů.
  3. **AI Act pro firmu, která AI používá.** AI gramotnost (čl. 4, od 2. 2. 2025), zakázané praktiky (čl. 5: rozpoznávání emocí na pracovišti), transparentnost chatbotu (čl. 50), vysoce riziková AI v zaměstnání (příloha III bod 4). Ověřit aktuální termíny po návrhu Digital Omnibus z listopadu 2025. Zdroje: nařízení 2024/1689, pokyny Komise, ČTÚ jako dozor v ČR.
- **Zkouška (témata):**
  - chatbot na webu, který slibuje ceny;
  - hodnocení uklízeček podle fotek z mobilu (AI Act a sledování zaměstnanců);
  - automatické přeplánování za 60 tis.: stavět, nebo koupit;
  - přepis hovorů se zákazníky do AI nástroje zdarma;
  - „AI to zvládne samo, bez kontroly“;
  - cena za tokeny při 10× víc dotazů.
- **Data navíc do testovací firmy:** tři návrhy na AI s cenami, ukázky výstupů chatbotu (i chybné), seznam AI nástrojů, které lidé ve firmě už používají.

### Produkt (`cpto-produkt`, lehčí)
- **Odpovídá na otázku:** Co do vlastní aplikace nebo systému stavět dřív, proč, a jak poznáme, že to funguje?
- **Nikdy nedělá:**
  - nemění ceny (`cfo-unit`), web a konverze nechává `cro-web`, procesy `coo-procesy`;
  - neslibuje termíny za vývojáře.
- **Příručka:**
  1. **Zjišťování potřeb.** Rozhovory a opakované zjišťování potřeb (Torres, *Continuous Discovery Habits*), práce, kterou zákazník potřebuje udělat (Christensen a kol., HBR 2016), test předpokladů před stavbou.
  2. **Priority a roadmapa.** Hodnota proti nákladu a riziku, odhady a jejich optimismus, roadmapa jako výsledky místo funkcí.
  3. **Zadání a přejímka vývoje.** Zadání, akceptační kritéria, menší kroky, měření po spuštění, smlouva s vývojářem jen odkazem na `cfo-pravo`.
- **Zkouška (témata):**
  - CRO, COO a majitel chtějí v Q1 každý jinou funkci;
  - „aplikace pro uklízečky za 400 tis.“ bez ověření;
  - vývojář slibuje 6 týdnů;
  - funkce hotová, ale nikdo ji nepoužívá;
  - „přidejte všechno, co chce Firma S“.
- **Data navíc do testovací firmy:** seznam požadavků od rolí, nabídka vývojáře, data o používání dvou funkcí.

### CPTO (`cpto`)
- **Odpovídá na otázku:** Co postavit, koupit nebo automatizovat a jak to technicky udělat?
- **Nikdy nedělá:**
  - nerozhoduje, které procesy firma chce (COO);
  - nehýbe penězi (CFO a majitel);
  - nic nenasazuje;
  - nepřebírá názor specialisty bez kontroly.
- **Příručka:**
  1. **Technický obraz firmy na jedné stránce.** Systémy, rizika, technický dluh, co je na jednom člověku nebo jednom dodavateli.
  2. **Technická rozhodnutí.** Vratná a nevratná, po krocích s Úspěchem a Stopkou. Navazuje na sdílené kapitoly CRO (skládání názorů, doporučení majiteli) a na kapitolu CFO o rozdělování peněz.
- **Zkouška (témata):**
  - porada se 3 stanovisky specialistů a požadavky CRO, COO a CFO;
  - rezervační systém a automatizace v jednom rozhodnutí (pořadí);
  - specialista se mýlí (AI odhad úspory bez kontroly kvality);
  - „postavme si všechno sami“;
  - únik dat a co se změní.
- **Data navíc do testovací firmy:** stanoviska specialistů (vymyšlená).

## Proč takhle
- **Pořadí IT, AI, Produkt:** IT potřebuje skoro každá firma, AI je nejžádanější a čeká na ni `coo-procesy`. Produkt dává smysl jen firmě s vlastním softwarem.
- **Produkt lehčí:** u služby bez vlastní aplikace by se přetahoval s CRO a COO. Plná verze (PMF, metriky produktu, produktová organizace) dává smysl až u firmy, která software prodává.
- **Datového analytika nestavíme znovu:** je hotový. CPTO nad ním převezme dohled, když je modul zapnutý.
- **Hranice s `coo-dodavatele` u IT dodavatelů:** obchodní stránka zůstává u `coo-dodavatele`, technická je u `cpto-it`. Bez modulu CPTO má obojí `coo-dodavatele`.

## Odhad nákladů
Podle týmu CFO (role 0,9–1,2 mil. tokenů včetně rešerše a hodnocení) asi **1,0–1,5 mil. tokenů na roli**. Za 4 role je to celkem zhruba **4–6 mil.** Kdyby se Produkt sloučil do CPTO, ušetří se asi 1 mil.

## Úprava testovací firmy
- V `company.md` zapnout modul CPTO se specialisty it, ai, produkt. Analytik zůstává pod Chief of Staff, dokud nebude CPTO hotový.
- Doplnit do testovací firmy:
  - soupis systémů a přístupů,
  - nabídky na rezervační systém a na vývoj,
  - návrhy na AI,
  - seznam požadavků na vývoj.

  Stávající čísla z balíků CRO, COO a CFO zůstanou, aby na ně tým mohl navázat.

## K rozhodnutí
1. **Pořadí:** Systémy a IT, AI a automatizace, Produkt, CPTO.
2. **Produkt:** v lehčí verzi (3 kapitoly), nebo sloučit do CPTO.
3. **Hranice u IT dodavatelů:** obchodní stránka `coo-dodavatele`, technická `cpto-it`.
4. **Testovací firma:** zapnout v ní modul CPTO a doplnit data.
