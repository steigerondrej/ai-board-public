# Nástroje a náklady
Ověřeno: 2026-12-17 · Platnost: 6 měsíců (do 2027-06-17) · Zdroje: [1]–[11]
Kontext: Malá servisní firma (zhruba 10–50 lidí, většina v terénu) s cloudovými nástroji placenými za uživatele měsíčně nebo ročně, bez vlastního IT oddělení. Neplatí pro firmy s vlastní serverovnou a IT týmem. Obchodní stránku dodavatele (cena, SLA, výpověď) řeší `coo-dodavatele`, smlouvy `cfo-pravo`.

## Pravidla a postupy
### Soupis systémů
- Základ je soupis hardwaru, softwaru, systémů a služeb, na kterých firma stojí. U každého: k čemu slouží, kdo je správce nebo vlastník, k jakým citlivým datům má přístup, jestli vyžaduje MFA a co firmu stojí, když k němu přijde [1].
- Soupis softwaru se reviduje aspoň dvakrát ročně; nepovolený software se buď odstraní, nebo dostane zdokumentovanou výjimku [2].
- Do soupisu patří i dodavatelé služeb (cloud, IT servis) s klasifikací a jmenovaným kontaktem ve firmě, revize aspoň jednou ročně [3].
- Soupis účtů: všechny účty, které firma spravuje; nečinné účty se po 45 dnech bez aktivity zruší nebo zablokují, kde to systém umí [4].
- Pravidlo produktu: soupis má i sloupce cena za měsíc, počet placených licencí, počet aktivních uživatelů za 90 dní, platební období a datum obnovy [produkt].
### Licence za uživatele a nevyužité účty
- Využití se čte z reportů nástroje, ne z odhadu. Microsoft 365 ukazuje aktivní uživatele za 7, 30, 90 a 180 dní, poslední aktivitu po službách a datum přiřazení licence a dá se vyexportovat [5] [produkt].
- Placená licence bez aktivity za 90 dní je kandidát na odebrání [produkt]. Předtím ověřit, jestli licence nedrží data odešlého člověka (pošta, disk), viz `pristupy-a-bezpecnost.md`.
- U ročního plánu Google Workspace jde počet licencí snížit až při obnově smlouvy, do té doby se platí všechny zakoupené; měsíční plán jde měnit kdykoli, ale za uživatele stojí víc [6] [produkt]. Úspora z odebrání licence tak může přijít až k datu obnovy.
- U ostatních nástrojů se podmínky (kdy jde snížit počet licencí, výpovědní lhůta) liší dodavatel od dodavatele a musí se ověřit u každého zvlášť 🟡 z obecné znalosti, neověřeno.
### Duplicity a stínové IT
- Stínové IT jsou zařízení, cloudové služby a AI nástroje, které lidé používají k práci bez vědomí firmy [7]. Sahají po nich, když oficiální nástroj nestačí nebo je schvalování pomalé, většinou ne ze zlé vůle [7].
- Na neznámé nástroje se nevztahuje šifrování, zálohy ani MFA; hrozí únik dat, šíření škodlivého kódu a ransomware [7].
- Postup: netrestat a neobviňovat, dát lidem rychlý a jednoduchý způsob, jak si o nástroj říct, potřebu pokrýt schváleným nástrojem, data převést a soupis držet aktuální [7].
- Při stavbě soupisu se ptát, jaké technologie a služby lidé k práci skutečně používají a jestli jsou schválené [1]. Pravidlo produktu: projít výpisy firemních karet a faktury za 12 měsíců, každé předplatné musí mít řádek v soupisu [produkt].
- Duplicita jsou dva placené nástroje na stejnou práci (dva úkolníky, dvě úložiště). Stojí dvakrát licence a navíc čas na dvojí zadávání a hledání, kde je pravda [produkt].
### Celkové náklady vlastnictví (TCO)
- Pořizovací cena je obvykle jen malá část celkových nákladů na vlastnictví a provoz IT; TCO sleduje celou dobu od pořízení po vyřazení [8].
- Položky TCO: výběr, cena, licence, hardware, napojení; provoz (migrace dat a uživatelů, používání, údržba, upgrady, podpora, školení, úpravy); konec (vyřazení, migrace); nepřímé náklady (neplánované výdaje, podlicencování) [8].
- Přesná čísla často nejdou, stačí odhad vysoký, střední, nízký, pokud se všechny varianty hodnotí stejně. TCO je jen část rozhodnutí vedle vhodnosti, spolehlivosti a podpory [8].
- Cíl je nízké TCO včetně menšího rizika uvíznout v dlouhé smlouvě u jednoho nástroje a dodavatele [9].
- Čas lidí se počítá v Kč: hodiny × náklad na hodinu včetně odvodů. U malé firmy bývá největší položkou (dvojí zadávání, ruční přepisy mezi systémy) [produkt].
- Do rozhodnutí patří jen budoucí náklady, které se mezi variantami liší; už zaplacený (utopený) náklad ne [10].
### Kdy nástroje sloučit
- Sloučit, když se dva nástroje překrývají a TCO jednoho (licence, čas lidí, migrace) na 3 roky vychází níž než u obou [8] [produkt].
- Odložit, když je firma v sezóně, migrace nejde vrátit, nebo cílový nástroj nemá funkci, kterou potřebuje terén [produkt].
- Načasovat k datu obnovy ročních závazků, jinak úspora přijde o měsíce později [6] [produkt].
- Od 12. 1. 2027 nesmí poskytovatelé cloudových služeb včetně SaaS účtovat poplatky za přechod jinam, do té doby jen snížené; SaaS musí umět vyexportovat data v běžném strojově čitelném formátu [11].
- Před sloučením ověřit, co export obsahuje a co se nepřenese (historie, přílohy, napojení) 🟡 z obecné znalosti, neověřeno.
### Příklad: úklidová firma, 30 lidí, 8 nástrojů (čísla [produkt])
| Nástroj | Vlastník | Licence × Kč | Kč/měs | Aktivní za 90 dní |
|---|---|---|---|---|
| Kancelář (e-mail, disk) | jednatel | 12 × 290 | 3 480 | 9 |
| Plánování směn a docházka | vedoucí provozu | 30 × 60 | 1 800 | 24 |
| CRM a nabídky | obchod | 5 × 450 | 2 250 | 2 |
| Fakturace | účetní | paušál | 800 | 2 |
| Úkolník | vedoucí provozu | 6 × 250 | 1 500 | 3 |
| Další úložiště | nikdo | 3 × 300 | 900 | 3 |
| Osobní WhatsApp skupiny | nikdo | 0 | 0 | 26 |
| Web a objednávky | webař | paušál | 1 200 | – |
| **Celkem** | | | **11 930** | |
- Nevyužité licence: 3 × 290 + 6 × 60 + 3 × 450 + 3 × 250 = **3 330 Kč měsíčně, 39 960 Kč ročně**; u ročních závazků až od obnovy [6].
- Duplicita: úkolník dělá totéž co plánování směn. Licence 1 500 Kč měsíčně, dvojí zadávání 2 h týdně × 350 Kč = 700 Kč týdně, tedy asi 3 030 Kč měsíčně (700 × 52 / 12). Čas stojí dvakrát víc než licence.
- Sloučení na 3 roky: licence 1 500 × 36 = 54 000 Kč, čas 3 030 × 36 = 109 080 Kč; jednorázově migrace 20 h a školení 6 lidí × 2 h, celkem 32 h × 350 = 11 200 Kč. Čistě asi **151 900 Kč** za 3 roky [8].
- Stínové IT: osobní WhatsApp a úložiště bez vlastníka drží adresy zákazníků, kódy alarmů a fotky klíčů mimo firmu, bez záloh a bez možnosti odebrat přístup po odchodu [7]. Návrh: firemní chat v kancelářském balíku nebo v aplikaci na směny a převod dat [7].

## Jak to Systémy a IT používá
- Na začátku úkolu chce soupis; chybí-li, napíše „chybí: soupis systémů“ a navrhne ho v rozsahu z [1] a [3].
- Využití licencí čte z reportů nástrojů za 90 dní a úsporu počítá od data obnovy závazku [5][6].
- U rozhodnutí sloučit nebo nahradit počítá TCO na 3 roky včetně času lidí a migrace, utopené náklady vynechá [8][10].
- Stínové IT popisuje bez jmen a bez obviňování, vždy s návrhem schválené náhrady [7].
- Nic nekupuje ani neruší; cenu, SLA a výpověď předává `coo-dodavatele`, smlouvy `cfo-pravo`.

## Časté chyby
- Počítat jen cenu licence a zapomenout na čas lidí, migraci a školení [8].
- Slibovat úsporu od příštího měsíce u ročního závazku [6].
- Držet nebo rušit nástroj podle toho, kolik už stál (utopený náklad) [10].
- Trestat lidi za stínové IT, čímž ho schovají ještě víc [7].
- Soupis jen softwaru, bez dodavatelů služeb a bez účtů [3][4].
- Odebrat licenci odešlému člověku dřív, než se převedou jeho data [produkt].
- Slučovat nástroje v sezóně nebo bez ověření exportu dat [produkt].

## Zdroje
[1] NIST, NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, NIST SP 1300, 2024-02 (Identify, Protect), https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf, staženo 2026-12-17
[2] Center for Internet Security, CIS Controls Assessment Specification, Control 2: Inventory and Control of Software Assets (safeguardy 2.1, 2.3, IG1; verze CIS Controls na stránce neuvedena, číslování odpovídá v8/v8.1), https://cas.docs.cisecurity.org/en/latest/source/Controls2/, staženo 2026-12-17
[3] Center for Internet Security, CIS Controls Assessment Specification, Control 15: Service Provider Management (safeguard 15.1, IG1), https://cas.docs.cisecurity.org/en/latest/source/Controls15/, staženo 2026-12-17
[4] Center for Internet Security, CIS Controls Assessment Specification, Control 5: Account Management (safeguardy 5.1, 5.3, IG1), https://cas.docs.cisecurity.org/en/latest/source/Controls5/, staženo 2026-12-17
[5] Microsoft Learn, Microsoft 365 Apps Active Users Report, aktualizováno 2026-06-15, https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/active-users-ww, staženo 2026-12-17 [produkt]
[6] Google Workspace Help, Compare Flexible and Annual/Fixed-Term payment plans, https://knowledge.workspace.google.com/admin/billing/compare-flexible-and-annual-fixed-term-payment-plans, staženo 2026-12-17 [produkt]
[7] NCSC (UK National Cyber Security Centre), Shadow IT, publikováno 2023-07-27, revize 2026-08-14, https://www.ncsc.gov.uk/guidance/shadow-it, staženo 2026-12-17
[8] HM Government (HMG ICT Strategy, Cabinet Office), Total Cost of Ownership: Things to Consider, v1.0, 2011, https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/78970/Total-Cost-of-Ownership-things-to-consider-v1.pdf, staženo 2026-12-17
[9] GOV.UK Service Manual, Choosing technology: an introduction, aktualizováno 2024-10-15, https://www.gov.uk/service-manual/technology/architecture, staženo 2026-12-17
[10] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, staženo 2026-12-17
[11] Evropská komise, Data Act explained (nařízení (EU) 2023/2854, kapitola VI), aktualizováno 2026-11-27, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, staženo 2026-12-17
