# Integrace a tok dat
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[12]
Kontext: Malá servisní firma s několika systémy (rezervační systém, fakturace, docházka nebo výkazy hodin, účetnictví, CRM nebo tabulka zákazníků), napojenými přes API, export a import nebo integrační nástroj typu Make, Zapier, n8n. Platí pro technickou stránku toku dat: kde je pravda, jak data tečou a jak poznat, že netečou. Neplatí pro výpočty metrik a kvalitu dat v balíčku (to má analytik, `roles/analytik/knowledge/data-quality.md`) ani pro obchodní podmínky dodavatele (`roles/coo-dodavatele/knowledge/contracts-sla-and-dependency.md`).

## Pravidla a postupy
### Kde je která pravda
- Každý údaj se sbírá jednou a ostatní systémy ho přebírají; před zavedením nového pole se ověří, jestli už někde není [1].
- Každý typ údaje má jeden hlavní systém (zdroj pravdy), ostatní ho jen čtou [1] [produkt]. Typické rozdělení: zákazníci a zakázky v rezervačním systému, faktury ve fakturaci, odpracované hodiny v docházce, platby v bance [produkt].
- Když se stejná hodnota (cena, adresa, sazba) dá měnit na dvou místech, dřív nebo později se rozejde; oprava se dělá jen v hlavním systému a do ostatních teče [produkt].
- Kvalita se řeší u zdroje a hledáním příčiny, ne dočasnou opravou v navazující tabulce [3].
- U záznamů se má dát dohledat, kdo a kdy je měnil (auditní stopa) [1].
### Napojení: API, export a import, integrační nástroj
- API: doporučený styl REST, odpovědi v JSON, datum a čas ve formátu ISO 8601, aby nebylo sporné, jaký den a hodina to je [2].
- Názvy identifikátorů mají být mezi rozhraními stejné a stálé napříč verzemi, jinak se napojení rozbije; při nekompatibilní změně dodavatel vydá novou verzi API a starou ohlásí předem [2].
- Od dodavatele chtít, aby data šla vrátit přes API, ne jen ručně z obrazovky [1]. Poskytovatelé cloudových služeb (mimo čistou infrastrukturu) mají podle Data Actu zpřístupnit otevřená rozhraní všem zákazníkům bezplatně (čl. 30 odst. 2) [12].
- Export a import (CSV, tabulka) je napojení taky, jen ruční: závisí na člověku a termínu, a proto se u něj hlídá úplnost stejně jako u API [produkt].
- Integrační nástroj spouští tok buď hned po události (webhook, okamžitý spouštěč), nebo v intervalu se dotazuje, co je nového (polling); aplikace bez webhooků se dají napojit jen pollingem [8].
- Fronta webhooku má strop: Make drží u každého webhooku frontu a data nad limit odmítne; webhook nepřipojený ke scénáři déle než 5 dní se vypne [8].
### Párovací klíč
- Mezi systémy se páruje přes jeden společný identifikátor, typicky ID zakázky, které vznikne v hlavním systému a nese se do faktury i výkazu hodin [2] [produkt]. Párování podle jména zákazníka a částky je nespolehlivé (shodná jména, slevy, dělené platby) [produkt].
- Číslované doklady bez mezer v řadě ukazují, že žádný nechybí [5]. Mezera v řadě ID zakázek nebo faktur je první, co hledat [produkt].
### Proč se systémy rozcházejí
- Časový rozdíl: jeden systém zapíše transakci dřív než druhý (zakázka 30. 11., faktura 1. 12.); po správném odsouhlasení musí oba zůstatky vyjít stejně [4].
- Chyba na jedné straně: ručně přepsaná částka, doklad u špatného zákazníka [4].
- Duplicita: stejný záznam dvakrát (dvakrát spuštěný tok, dvakrát importovaný soubor); jedinečnost = žádné zdvojené záznamy [3].
- Storno a změna po uzávěrce: zakázka zrušená nebo upravená až po vystavení faktury, bez dobropisu nebo nové faktury [produkt].
- Různé uzávěrky a časová pásma: systémy počítají „den“ jinak; logy a časy vést v UTC a se synchronizovaným časem [7].
### Odsouhlasení a výjimky
- Odsouhlasení je dokument, který vysvětlí a doloží každý rozdíl mezi dvěma evidencemi [4]. Postup: kontrolní součet (počet a částka za období) v obou systémech, pak párování po ID, pak seznam výjimek s příčinou [4] [produkt].
- Rozdíl se vyšetřuje hned, ne až při další uzávěrce [5].
- Výjimky dělit na časové (vyrovnají se samy příští měsíc) a skutečné chyby (opravit u zdroje); skutečné chyby jdou majiteli procesu, ne do tabulky [3] [produkt].
### Monitoring integrací
- Sledovat nejen technické chyby, ale i to, jestli služba dělá, co má (dokončené úlohy); kontroly brát jako testy živého systému [6].
- Upozornění má být krátké a srozumitelné i pro člověka vzbuzeného v noci; chyby se zapisují do evidence úkolů s odpovědným člověkem [6].
- Nejhorší porucha je tichá: když zprávy přestanou chodit, automaticky upozornit; jinak pravidelně poslat zkušební událost a ověřit, že prošla [7].
- Make podle nápovědy u webhooku zastaví scénář při chybě hned, u plánovaného po třech neúspěšných pokusech (zda jde o vypnutí scénáře, nebo jen běhu, z nápovědy jasné není 🟡); nedokončené běhy umí uložit k opakování, ale funkce je ve výchozím stavu vypnutá [8][9].
- Zapier pozastaví tok, který skončí chybou v 95 % a více běhů za posledních 7 dní; automatické opakování neúspěšných kroků je nastavení účtu [10].
- n8n umí ke každému toku přiřadit chybový tok, který při selhání pošle upozornění (e-mail, chat) [11].
- Pravidlo produktu: u každé integrace je známý vlastník, kontrola „za pracovní den přišlo aspoň N záznamů“ a týdenní kontrolní součet proti zdroji [produkt].
### Hranice s analytikem
- Systémy a IT odpovídá za to, že data tečou, mají párovací klíč a rozdíly mají technickou příčinu. Výpočty, definice metrik a semafor kvality v balíčku dělá analytik; co automatizovat řeší `coo-procesy` [produkt].

## Počítaný příklad: rezervace proti fakturám za listopad
- Kontrolní součet: rezervační systém 412 dokončených zakázek za 618 000 Kč bez DPH, fakturace 405 faktur za 601 500 Kč. Rozdíl 7 zakázek a 16 500 Kč.
- Párování po ID zakázky najde: 3 zakázky z 30. 11. vyfakturované 1. 12. (+4 500 Kč, časový rozdíl); 4 zakázky bez faktury, integrace 18.–19. 11. stála a nikdo to nevěděl (+9 600 Kč); 1 faktura vystavená dvakrát (−1 kus, −2 400 Kč); 1 faktura stornovaná a znovu nevystavená (+2 400 Kč); 1 faktura s ručně přepsanou částkou 1 800 místo 4 200 Kč (+2 400 Kč).
- Kontrola: počet 3 + 4 − 1 + 1 = 7, částka 4 500 + 9 600 − 2 400 + 2 400 + 2 400 = 16 500 Kč. Sedí.
- Závěr: časový rozdíl 4 500 Kč se vyrovná v prosinci. Skutečné chyby jsou čistě 12 000 Kč, v absolutní hodnotě 16 800 Kč (dofakturovat 4 zakázky a 1 storno, opravit překlep, dobropis k duplicitě). Čistý rozdíl schová, že se chyby navzájem ruší, proto se hlásí obě čísla (výpočet [produkt], postup [4]).
- Opatření: upozornění, když za pracovní den nepřijde žádná faktura [7]; zákaz ručního přepisu ceny ve fakturaci, oprava jen v rezervačním systému [1] [produkt].

## Jak to Systémy a IT používá
- U každého systému zapíše, čí je pravdou, kudy data tečou (API, export, integrační nástroj), párovací klíč a vlastníka toku; chybí-li mapa, napíše „chybí: mapa toků“ [1] [produkt].
- Rozdíl mezi systémy rozloží na časový rozdíl, chybu, duplicitu a storno, s počtem i částkou, a navrhne opravu u zdroje a kdo ji udělá; nic sám neopravuje ani nepřenastavuje [3][4].
- U každé integrace ověří, jestli někdo dostane upozornění při chybě i při tichém výpadku [6][7].

## Časté chyby
- Měnit stejnou hodnotu ve dvou systémech a pak se přít, která platí [1].
- Párovat podle jména a částky místo ID zakázky [produkt].
- Hlásit jen čistý rozdíl, který se navzájem vyruší, a ne jednotlivé výjimky [4] [produkt].
- Opravit číslo v reportu místo u zdroje, takže se chyba příští měsíc vrátí [3].
- Spoléhat, že integrační nástroj „by napsal“; tichý výpadek bez upozornění se pozná až při uzávěrce [7][8].
- Brát rozdíl k 30. 11. jako chybu, i když je to jen jiná uzávěrka [4].
- Míchat časová pásma a formáty data mezi systémy [2][7].

## Zdroje
[1] GOV.UK (Central Digital and Data Office), Technology Code of Practice: Make better use of data, aktualizováno 2026-03-24, https://www.gov.uk/guidance/make-better-use-of-data, staženo 2026-12-17
[2] GOV.UK (Central Digital and Data Office), API technical and data standards, aktualizováno 2026-09-30, https://www.gov.uk/guidance/gds-api-technical-and-data-standards, staženo 2026-12-17
[3] Government Data Quality Hub (GOV.UK), The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework, staženo 2026-12-17
[4] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 8.6 Define the Purpose of a Bank Reconciliation, 2019, https://openstax.org/books/principles-financial-accounting/pages/8-6-define-the-purpose-of-a-bank-reconciliation-and-prepare-a-bank-reconciliation-and-its-associated-journal-entries, staženo 2026-12-17
[5] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 1: Financial Accounting, 8.3 Describe Internal Controls within an Organization, 2019, https://openstax.org/books/principles-financial-accounting/pages/8-3-describe-internal-controls-within-an-organization, staženo 2026-12-17
[6] GOV.UK Service Manual (Government Digital Service), Monitoring the status of your service, aktualizováno 2024-10-23, https://www.gov.uk/service-manual/technology/monitoring-the-status-of-your-service, staženo 2026-12-17
[7] NCSC (National Cyber Security Centre, UK), Introduction to logging for security purposes, verze 1.0, 2018, https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes, staženo 2026-12-17
[8] Make, nápověda: Webhooks (popis principu, ne doporučení nástroje), bez data, https://help.make.com/webhooks, staženo 2026-12-17
[9] Make, nápověda: Incomplete executions (popis principu), bez data, https://help.make.com/incomplete-executions, staženo 2026-12-17
[10] Zapier, nápověda: Decide how your Zap handles errors with advanced settings (popis principu), bez data, https://help.zapier.com/hc/en-us/articles/14167175792909-Decide-how-your-Zap-handles-errors-with-advanced-settings, staženo 2026-12-17
[11] n8n, dokumentace: Error handling (popis principu), bez data, https://docs.n8n.io/flow-logic/error-handling/, staženo 2026-12-17
[12] Evropský parlament a Rada EU, Nařízení (EU) 2023/2854 (Data Act), čl. 30 odst. 2, Úř. věst. L 2023/2854, https://eur-lex.europa.eu/legal-content/CS/TXT/HTML/?uri=CELEX:32023R2854, staženo 2026-12-17 (načteno přes prohlížeč)
