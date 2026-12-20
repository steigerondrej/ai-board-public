# AI Act pro firmu, která AI používá
Ověřeno: 2026-12-17 · Platnost: 6 měsíců (do 2027-06-17; dřív při zákonu o AI v ČR nebo další změně nařízení) · Zdroje: [1]–[16]
Kontext: Malá česká firma (služby, desítky zaměstnanců a brigádníků), která AI **nasazuje** (hotové nástroje, chatbot, AI v HR nebo provozu), ne vyvíjí a neprodává. Nařízení (EU) 2024/1689 ve znění Digital Omnibus o AI, nařízení (EU) 2026/1744 [1]. Neplatí pro poskytovatele modelů pro obecné účely, veřejné instituce a banky (tam další povinnosti). GDPR řeší `cfo-pravo` (`roles/cfo-pravo/knowledge/gdpr-controller.md`), sledování zaměstnanců podle § 316 zákoníku práce `coo-lide` (`roles/coo-lide/knowledge/labor-law-small-companies.md`), co automatizovat `coo-procesy` (`roles/coo-procesy/knowledge/what-to-automate.md`).

## Pravidla a postupy
### Poskytovatel, nebo nasazovatel
- **Poskytovatel** AI systém vyvine nebo si ho nechá vyvinout a uvede na trh nebo do provozu pod svým jménem či značkou; **nasazovatel** (deployer) AI systém používá ve své pravomoci. Čistě osobní neprofesní použití se nepočítá [12].
- AI systém není každý software: pravidla napsaná jen lidmi, běžná tabulka bez AI funkcí, filtrování databáze nebo dashboard se statistikou bez doporučení definici nesplňují; rozhoduje schopnost odvozovat (inference) [13].
- Nasazovatel se stane poskytovatelem **vysoce rizikového** systému, když na něj dá svůj název nebo značku, podstatně ho změní, nebo změní účel tak, že se z běžného systému stane vysoce rizikový (např. obecný chatbot začne třídit uchazeče) (čl. 25 odst. 1 písm. a)–c)) [4]. Pak nese povinnosti poskytovatele podle čl. 16 [4].
- Firma, která si nechá postavit vlastní nástroj na API modelu a používá ho pod svým jménem, je u něj poskytovatelem, ne jen nasazovatelem [12]. Na tohle se ptej u každého „postavíme si to sami“.
### AI gramotnost (čl. 4)
- Platí od **2. 2. 2025** [1][10]. Po Omnibusu: poskytovatelé a nasazovatelé **přijmou opatření na podporu** AI gramotnosti svých lidí a těch, kdo AI používají jejich jménem, podle znalostí, kontextu a dotčených osob; konkrétní úroveň u jednotlivce zaručovat nemusí [2][11].
- Prakticky: zjistit, kdo jaké AI nástroje používá (i ChatGPT na texty nebo překlady), vysvětlit rizika (vymýšlení, únik dat), u vysoce rizikových systémů vyškolit lidi na dohled. Certifikát, test ani AI officer se nevyžadují; interní záznam o školeních doporučen [11].
- Dozor národních orgánů nad čl. 4 od **2. 8. 2026**, AI Office ho nevymáhá [11].
### Zakázané praktiky (čl. 5)
- Platí od **2. 2. 2025** pro všechny systémy bez ohledu na to, kdy byly nasazené; pokuty od **2. 8. 2025** [1][12]. Zákaz platí přímo i tam, kde ještě nefunguje dozor [12].
- **Rozpoznávání emocí na pracovišti a ve školách** je zakázané, s výjimkou zdravotních nebo bezpečnostních důvodů (čl. 5 odst. 1 písm. f)) [3]. Mimo pracoviště a školu je to vysoce rizikové (příloha III bod 1 písm. c)) a nasazovatel musí dotčené informovat (čl. 50 odst. 3) [7][9][12].
- Pokyny Komise (C(2025) 5052, schváleny 4. 2. 2025, formálně 29. 7. 2025) [12]:
  - Emoce = štěstí, smutek, hněv, překvapení, znechucení, spokojenost apod. (výčet není uzavřený, v příkladech i úzkost a nuda); patří sem i „naštvaný postoj“. **Únava a bolest nejsou emoce**, detekce únavy řidiče kvůli nehodám zákaz nespadá.
  - Úsměv sám o sobě není rozpoznávání emocí; závěr „zaměstnanec je nešťastný nebo naštvaný na zákazníky“ z obličeje, gest nebo chybějícího úsměvu už ano.
  - Musí jít o biometrické údaje (obličej, hlas, držení těla, způsob psaní na klávesnici); sentiment z psaného textu zákaz nespadá.
  - Pracoviště se vykládá široce (i auto, byt zákazníka, OSVČ, brigádník) a zahrnuje **uchazeče při náboru**. Call centrum sledující hněv zaměstnanců kamerou a hlasem: zakázané.
  - Výjimka je úzká: zdraví = CE certifikované zdravotnické prostředky; bezpečnost = jen život a zdraví, ne majetek. Měření pohody, stresu, vyhoření, motivace nebo spokojenosti s prací pod výjimku nespadá. Data z povolené výjimky se nesmí použít na hodnocení výkonu.
  - Zákaz platí pro nasazovatele, i když to dodavatel v podmínkách zakázal.
- Nové zákazy z Omnibusu od **2. 12. 2026**: systémy tvořící sexuální deepfaky bez souhlasu a materiál zneužívání dětí; nasazovatel jen když je k tomu použije [1][3][14].
- Pokuty (horní hranice): zakázané praktiky až **35 mil. EUR nebo 7 %** obratu, porušení čl. 26 a 50 až **15 mil. EUR nebo 3 %**; u malých a středních firem platí **nižší** z obou částek (čl. 99 odst. 3, 4, 6) [8].
### Transparentnost (čl. 50)
- Platí od **2. 8. 2026** [1][10]. Chatbot musí lidem dát najevo, že mluví s AI, pokud to není zřejmé; formálně je to povinnost poskytovatele systému (odst. 1), takže u vlastního chatbota firmy jde za firmou [7][12].
- Nasazovatel **deepfaku** (obraz, zvuk, video) musí uvést, že je obsah vytvořený nebo upravený AI; u zjevně uměleckých a satirických děl stačí zmínka, která dílo neruší (odst. 4) [7].
- AI text zveřejněný k informování veřejnosti o věcech veřejného zájmu se označí, ledaže prošel lidskou kontrolou a někdo za něj redakčně odpovídá (odst. 4) [7]. Marketingový text firmy do této kategorie běžně nespadá. 🟡 výklad pojmu „věci veřejného zájmu“ jsme v pokynech Komise neověřili.
- Informace nejpozději při prvním kontaktu, jasně a přístupně (odst. 5) [7]. Strojové značení generovaného obsahu je povinnost poskytovatelů nástrojů; u systémů na trhu před 2. 8. 2026 přechodně do **2. 12. 2026** [7][10].
### Vysoce riziková použití v zaměstnání (příloha III bod 4)
- **Bod 4 písm. a):** nábor a výběr, cílení inzerátů, třídění a filtrování přihlášek, hodnocení uchazečů. **Písm. b):** rozhodování o podmínkách práce, povýšení a ukončení, **přidělování úkolů podle chování nebo osobních rysů**, **sledování a hodnocení výkonu a chování** [9]. Platí i pro brigádníky a OSVČ ve „vztahu souvisejícím s prací“ [9].
- **Termín po Omnibusu: 2. 12. 2027** pro přílohu III, **2. 8. 2028** pro AI v produktech podle přílohy I (čl. 113 písm. c)) [1][10][14]. Původní 2. 8. 2026 už neplatí. Ověřeno v konsolidovaném textu Komise [1]; samotné nařízení 2026/1744 na EUR-Lex jsme neotevřeli (automatické stažení blokováno).
- Povinnosti nasazovatele od 2. 12. 2027 (čl. 26) [5]: používat podle návodu poskytovatele (odst. 1); dohled svěřit lidem s kompetencí, školením a pravomocí (odst. 2); vstupní data relevantní a reprezentativní, pokud je firma řídí (odst. 4); sledovat provoz, při riziku přerušit a hlásit poskytovateli a dozoru, vážný incident hned (odst. 5); automatické záznamy uchovat **aspoň 6 měsíců** (odst. 6); **před nasazením na pracovišti informovat zástupce zaměstnanců a dotčené zaměstnance** (odst. 7); informovat lidi, o kterých systém rozhoduje nebo pomáhá rozhodovat (odst. 11); informace poskytovatele použít pro DPIA podle GDPR (odst. 9).
- **Posouzení dopadu na základní práva (čl. 27)** dělají jen veřejné instituce, soukromníci poskytující veřejné služby a nasazovatelé úvěrového skóringu a pojistného ocenění (příloha III bod 5 písm. b) a c)) [6]. Běžná firma s AI v HR ho nedělá, DPIA podle GDPR ano (předat `cfo-pravo`).
### Dozor a sankce v ČR (k 17. 12. 2026)
- Vláda 9. 11. 2026 schválila návrh zákona o umělé inteligenci: **ČTÚ** hlavní dozorový orgán a jednotné kontaktní místo, ČNB a ÚOOÚ ve vymezených oblastech; při nápravě v termínu má úřad místo řízení o přestupku jen upozornit [15].
- ČTÚ má od 1. 9. 2026 oddělení dozoru nad AI, pravomoci vykoná „po schválení příslušné legislativy“ [16]. 🟡 Stav ve Sněmovně neověřen (číslo tisku jsme na psp.cz nenašli); zákon k dnešku v e-Sbírce nenacházíme, takže národní orgán zatím nemá jasný zákonný základ pokutovat. Zákazy přesto platí přímo a dotčený se jich může dovolat [12].

## Příklad: hodnocení úklidu z fotek a nálada ze selfie
Firma zvažuje: (1) AI hodnotí kvalitu úklidu z fotek bytu po úklidu, (2) AI odhaduje náladu uklízečky ze selfie na začátku směny, (3) obojí se propíše do odměn.
- **Selfie a nálada = zakázané hned** (čl. 5 odst. 1 písm. f)): obličej je biometrický údaj, nálada je emoce, byt zákazníka je pracoviště [3][12]. Výjimka nepomůže: měření pohody ani motivace není zdravotní ani bezpečnostní důvod [12]. Hrozí až 35 mil. EUR nebo 7 % (u malé firmy nižší z obou) [8]. Doporučení: zahodit, nepilotovat. Kdyby šlo jen o únavu kvůli bezpečnosti (např. řízení služebního auta), zákaz neplatí, ale zůstává GDPR (biometrika) a data nesmí jít do odměn [12].
- **Fotky úklidu navázané na odměny = vysoce rizikové** (příloha III bod 4 písm. b), hodnocení výkonu) [9]. Povinnosti čl. 26 až od 2. 12. 2027 [1][5], ale už teď: AI gramotnost [2], člověk schvaluje každé snížení odměny, uklízečky vědí, jak hodnocení funguje. Staví-li si firma nástroj sama, je poskytovatelem vysoce rizikového systému s mnohem širšími povinnostmi [4][12]; to je argument pro hotový nástroj nebo hodnocení bez AI.
- **Jen GDPR a zákoník práce:** fotky bytu (osobní věci zákazníka), selfie, hodnocení zaměstnanců, informování a kontrola podle § 316. Předat `cfo-pravo` a `coo-lide`.

## Jak to AI a automatizace používá
- U každého návrhu nejdřív: je to AI systém [13], jsme poskytovatel, nebo nasazovatel [4][12], spadá do čl. 5, čl. 50, nebo přílohy III [3][7][9].
- Cokoli, co z obličeje, hlasu nebo psaní vyvozuje náladu, stres nebo spokojenost lidí v práci (i uchazečů), označí jako zakázané a nedoporučí pilot [12].
- U HR a provozu nad lidmi uvede termín 2. 12. 2027, ale chce lidský dohled a informování lidí hned; právní posouzení předá `cfo-pravo` a `coo-lide`.
- Termíny bere z této kapitoly; když je po platnosti, ověří čl. 113 a časovou osu Komise [1][10].

## Časté chyby
- Uvádět 2. 8. 2026 jako termín pro vysoce rizikové systémy z přílohy III; po Omnibusu je to 2. 12. 2027 [1].
- Myslet si, že Omnibus odložil i zákazy nebo AI gramotnost; ty platí od 2. 2. 2025 [1][11].
- Brát „hodnocení nálady“ nebo „wellbeing skóre“ zaměstnanců jako bezpečnostní výjimku [12].
- Považovat detekci únavy za rozpoznávání emocí, nebo naopak sentiment z obličeje za „jen úsměv“ [12].
- Spoléhat na to, že dodavatel použití na pracovišti v podmínkách zakázal [12].
- Zapomenout na uchazeče: zákaz emocí platí i při pohovoru [12].
- Tvrdit, že malá firma dělá posouzení dopadu na základní práva podle čl. 27 [6].
- Psát, že v ČR už ČTÚ pokutuje; zákon o AI k 17. 12. 2026 nevidíme přijatý [15][16].
- Počítat pokutu u malé firmy z vyšší částky; platí nižší [8].

## Zdroje
[1] Evropská komise, AI Act Service Desk, čl. 113 nařízení (EU) 2024/1689, konsolidované znění k 27. 7. 2026 po nařízení (EU) 2026/1744 (Úř. věst. L 2026/1744; eur-lex.europa.eu automatické stažení odmítl), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113, staženo 2026-12-17
[2] Evropská komise, AI Act Service Desk, čl. 4 (ve znění Omnibusu), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4, staženo 2026-12-17
[3] Evropská komise, AI Act Service Desk, čl. 5, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5, staženo 2026-12-17
[4] Evropská komise, AI Act Service Desk, čl. 25, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-25, staženo 2026-12-17
[5] Evropská komise, AI Act Service Desk, čl. 26, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26, staženo 2026-12-17
[6] Evropská komise, AI Act Service Desk, čl. 27, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-27, staženo 2026-12-17
[7] Evropská komise, AI Act Service Desk, čl. 50, https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50, staženo 2026-12-17
[8] Evropská komise, AI Act Service Desk, čl. 99 (ve znění Omnibusu), https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-99, staženo 2026-12-17
[9] Evropská komise, AI Act Service Desk, příloha III, https://ai-act-service-desk.ec.europa.eu/en/ai-act/annex-3, staženo 2026-12-17
[10] Evropská komise, AI Act Service Desk, Timeline for the implementation of the EU AI Act (zohledňuje Omnibus), https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act, staženo 2026-12-17
[11] Evropská komise, AI Literacy: Questions & Answers, aktualizace 26. 11. 2026, https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers, staženo 2026-12-17
[12] Evropská komise, Guidelines on prohibited artificial intelligence practices established by Regulation (EU) 2024/1689, C(2025) 5052 final, 29. 7. 2025 (zveřejněno 4. 2. 2025), odst. 14–16, 34, 239–263, 429–431, https://ai-act-service-desk.ec.europa.eu/sites/default/files/2026-01/guide-prohibited_en.pdf, staženo 2026-12-17
[13] Evropská komise, Guidelines on the definition of an artificial intelligence system, C(2025) 5053 final, 29. 7. 2025 (zveřejněno 6. 2. 2025), odst. 40–47, https://ai-act-service-desk.ec.europa.eu/sites/default/files/2026-01/guide-definition_en.pdf, staženo 2026-12-17
[14] Evropský parlament, tisková zpráva AI Act: deal on simplification measures, ban on “nudifier” apps, 7. 5. 2026, https://www.europarl.europa.eu/news/en/press-room/20260427IPR42011/ai-act-deal-on-simplification-measures-ban-on-nudifier-apps, staženo 2026-12-17
[15] MPO, tisková zpráva Vláda podpořila rozvoj umělé inteligence zřízením nové rady a schválením návrhu zákona, 9. 11. 2026, https://mpo.gov.cz/cz/rozcestnik/pro-media/tiskove-zpravy/vlada-podporila-rozvoj-umele-inteligence-zrizenim-nove-rady-a-schvalenim-navrhu-zakona--295239/, staženo 2026-12-17
[16] ČTÚ, tisková zpráva ČTÚ od září posiluje dohled nad umělou inteligencí, 31. 8. 2026, https://ctu.gov.cz/tiskova-zprava-ctu-od-zari-posiluje-dohled-nad-umelou-inteligenci-nove-oddeleni-povede-anna, staženo 2026-12-17
