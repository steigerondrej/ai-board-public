# Přístupy a bezpečnost
Ověřeno: 2026-12-17 · Platnost: 6 měsíců (do 2027-06-17), právní část 12 měsíců nebo do novely · Zdroje: [1]–[17]
Kontext: Malá firma do 50 lidí bez vlastního IT: cloudový e-mail a SaaS nástroje, lidé v terénu na mobilech, externí IT servis. Psané pro neodborníka: co nastavit a v jakém pořadí. Neplatí pro regulované poskytovatele podle zákona 264/2025 Sb. (ti mají vyhlášky NÚKIB) ani pro právní stránku úniku osobních údajů (`cfo-pravo`, `roles/cfo-pravo/knowledge/gdpr-controller.md`).

## Pravidla a postupy
### Vícefázové ověření (MFA)
- MFA na všechny účty, které ho nabízejí; začít u nejcitlivějších: banka, účetnictví a daně, platební účty, účet Google/Microsoft/Apple, e-mail, správce hesel, web [1].
- Přihlášení do cloudových služeb má vždy používat MFA; vždy také admin účty a účty dostupné z internetu [2].
- Od nejsilnějšího: odolné proti phishingu (FIDO/WebAuthn, bezpečnostní klíč) > kód z aplikace nebo push se zadáním čísla > push bez čísla > SMS a hlasový hovor, ty jen jako poslední možnost [3].
- Malá firma, která ještě nemá odolné MFA, má použít kód z aplikace nebo push se zadáním čísla. Odolné MFA nejdřív pro adminy a lidi s velkými právy [3].
- Hesla, SMS, jednorázové kódy ani push nejsou odolné proti phishingu; odolné je jen kryptografické ověření vázané na službu, např. WebAuthn/FIDO2 [4].
- Passkeys zapnout u klíčových účtů, kde jdou; jinde silné heslo a 2SV. Jakékoli 2SV je lepší než žádné [5].
### Hesla a správce hesel
- Heslo jako jediný faktor aspoň 15 znaků, heslo v rámci MFA aspoň 8; povolit délku aspoň 64 znaků [4].
- Žádná pravidla složení (velká, malá, číslice, znaky) a žádná povinná pravidelná změna; změnit povinně, když je důkaz, že heslo uniklo [4].
- Nové heslo se porovná se seznamem běžných, očekávaných a uniklých hesel [4]. Povolit správce hesel, automatické vyplňování i vkládání [4].
- Cyber Essentials: bez MFA aspoň 12 znaků, nebo 8 znaků s blokováním běžných hesel; nevynucovat expiraci ani složitost; dát lidem správce hesel; mít postup na rychlou změnu při podezření [2]. Heslo nikde jinde nepoužívat a nesdílet s kolegy [6].
### Sdílené účty
- Každý se přihlašuje vlastními jedinečnými údaji [2]; jedinečná hesla na všem [7].
- Proč ne sdílený účet: nejde zjistit, kdo co udělal, a po odchodu jednoho člověka se musí měnit heslo všem [produkt]. Kde nástroj sdílený účet vynucuje (tablet na směně), heslo jen ve sdíleném trezoru správce hesel a změna při každém odchodu [produkt].
### Nástup a odchod člověka
- Zdokumentovaný postup na přidělení přístupu při nástupu nebo změně role a na odebrání: účty zablokovat ihned po ukončení, odebrání práv nebo změně role [7]. Nepotřebné účty, i dodavatelů, odebrat; kdo má kam přístup, revidovat po pár měsících [2][5].
- Pravidlo produktu: přístupy se odebírají týž den, kdy člověk končí, podle seznamu systémů ze soupisu (`tools-and-costs.md`) [produkt].
- Microsoft 365: nejdřív reset hesla a „odhlásit ze všech relací“ (účinné do hodiny); samotné zablokování přihlášení může trvat až 24 h. Po odebrání licence nebo smazání účtu zůstává pošta 30 dní, pak se maže [8] [produkt].
- Google Workspace: smazaného uživatele jde obnovit jen 20 dní, potom jsou data pryč [9] [produkt]. Proto nejdřív zablokovat a předat data, mazat až potom [8][9].
- Příklad: pracovnice v terénu končí v pátek ve 14:00 a má přístup do 5 systémů. Při 5 minutách na systém je to 25 minut práce týž den [produkt]. Pošta a disk se předají vedoucí do 30 dní, jinak zmizí [8]; kdyby šlo o Google účet smazaný ve 14:00, fotky předávacích protokolů jsou po 20 dnech nevratně pryč [9].
### Nejmenší oprávnění a admin účty
- K citlivým informacím jen ti, kdo je k práci potřebují [1]. Zvláštní práva odebrat, když už nejsou potřeba [2].
- Admin práva jen na samostatném admin účtu, e-mail a web z běžného účtu [2][7]. Kdo s admin právy otevře škodlivou přílohu, dá je i ransomwaru, který pak zašifruje mnohem víc dat [2].
- MFA na všech admin účtech, i těch, které spravuje dodavatel [7].
### Přístupy dodavatelů (servisní technik)
- Účty dodavatelů a podpory jsou součást kontroly účtů firmy [2]; admin přístup dodavatele s MFA [7]; po skončení práce nebo smlouvy odebrat [5].
- Dodavatel s přístupem k citlivým datům nebo systémům má mít bezpečnostní požadavky ve smlouvě [6] (smlouvu řeší `cfo-pravo`, obchod `coo-dodavatele`).
- Pravidlo produktu: technik dostane vlastní nebo dočasný účet, nikdy heslo jednatele; po zásahu se přístup zavře a zapíše, co změnil [produkt].
### Zálohy 3-2-1 a test obnovy
- 3 kopie důležitých dat, na 2 různých typech úložiště, 1 mimo firmu; zálohovat automaticky a pravidelně; zkoušet plnou i částečnou obnovu a umět se vrátit aspoň o 7 dní [10].
- Zálohovat vše, co firma potřebuje k provozu (e-maily, fakturace, dokumenty, data zákazníků); externí disk po záloze odpojit; online zálohy chránit 2SV; obnovu vyzkoušet dřív, než bude potřeba [5].
- Aspoň jedna izolovaná kopie a zálohy chráněné stejně jako originál [7]. Pravidelný test obnovy je v CIS až od IG2 (čtvrtletně) [7], ENISA a CISA ho ale doporučují všem [6][10]. Před obnovou ověřit, že záloha není poškozená ani napadená [1].
### Zálohy SaaS dat (sdílená odpovědnost)
- U SaaS zůstávají vždy na zákazníkovi data, nastavení, identity a uživatelé; dodavatel odpovídá za infrastrukturu [11] [produkt].
- Lhůta obnovy smazaných dat v cloudu (30 dní Microsoft 365, 20 dní u smazaného uživatele Google Workspace) není záloha [8][9] [produkt].
- Pravidlo produktu: u e-mailu, disku a klíčových SaaS (směny, fakturace) zjistit, jak jde data vyexportovat, a držet kopii mimo daný nástroj [produkt].
### Phishing a podvodné platby
- Znaky: podivná adresa, nečekaná příloha, obecné oslovení, neznámé odkazy, chyby. Při pochybnosti se ozvat přes kontakt z oficiálního webu, ne z e-mailu [5].
- Změnu bankovního účtu ověřit jiným kanálem; když peníze odejdou, hned volat bance a žádat stažení platby [12].
- Pravidlo produktu: platbu na nový nebo změněný účet schvalují dva lidé a ověří ji telefonem na číslo, které už firma má [12] [produkt].
- Varovné signály: e-maily, které jste nepsali, neznámá přihlášení, neoprávněné platby; podezřelé zprávy hlásit bez obviňování [5].
### Při podezření na únik (technicky)
- Kontaktovat poskytovatele účtu; zkontrolovat přeposílací pravidla a filtry v poště; změnit heslo napadeného účtu i všech se stejným heslem; odhlásit všechna zařízení; zapnout 2SV; aktualizovat zařízení; upozornit kontakty; projít bankovní pohyby [13].
- Omezit šíření, zjistit rozsah, příčinu a závažnost, domluvit se s tím, kdo pomáhá; po incidentu sepsat, co se stalo a co se mění [1].
- Firma mimo regulaci může incident dobrovolně nahlásit NÚKIB přes Portál NÚKIB [14].
- Jde-li o osobní údaje, posouzení a hlášení ÚOOÚ do 72 hodin má `cfo-pravo`; IT dodá fakta: co, kdy, kolik záznamů, co je zastavené [produkt].
### Zákon 264/2025 Sb. (NIS2) a malá úklidová firma
- Účinný od 1. 11. 2025. Regulovaná služba musí být v seznamu ve vyhlášce a poskytovatel musí být střední nebo velký podnik podle doporučení 2003/361/ES, nebo jinak významný; ohlášení NÚKIB do 60 dnů [14].
- Malý podnik: méně než 50 zaměstnanců a obrat nebo bilanční suma do 10 mil. EUR; ve skupině se mohou započítat údaje skupiny [15]. Jak se do počtu započítávají DPP a DPČ 🟡 z obecné znalosti, neověřeno.
- Seznam služeb ve vyhlášce 408/2025 Sb. (účinná 1. 11. 2025) úklid, facility management ani služby pro domácnosti neobsahuje; malé podniky reguluje jen u vybraných služeb (např. telekomunikace, služby vytvářející důvěru) [16].
- Zvláštní případy podle § 5 (jediný poskytovatel v ČR, dopad na víc než 125 000 lidí, kritická infrastruktura) běžná úklidová firma nesplní [14].
- **Závěr:** malá úklidová firma do 50 lidí a 10 mil. EUR zákonu přímo nepodléhá a NÚKIB nic neohlašuje [14][15][16]. Znovu posoudit, když přeroste jednu z hranic, je součástí větší skupiny, nebo začne poskytovat službu ze seznamu (např. odpadové hospodářství) [15][16].
- Nepřímo: regulovaný zákazník musí do smluv s dodavateli dávat bezpečnostní požadavky (audit, incidenty, exit) [17]. Zda se na úklidovou firmu s přístupem do budov zákazníka tato povinnost vztahuje, záleží na zákazníkovi 🟡 z obecné znalosti, neověřeno.

## Jak to Systémy a IT používá
- Stav hodnotí v pořadí: MFA na e-mailu, bance a adminech, odchody lidí, zálohy a test obnovy, admin účty, dodavatelé, hesla [1][2][3].
- Doporučuje levná opatření s velkým účinkem dřív než nákupy; nic sám nenastavuje, píše kdo a do kdy.
- U NIS2 vychází z velikosti a seznamu služeb, ne z dojmu; při změně velikosti navrhne nové posouzení [14][15][16].
- Únik řeší technicky, právní hlášení předá `cfo-pravo`.

## Časté chyby
- Vynucovat pravidelnou změnu hesla a složitost místo délky a kontroly proti uniklým heslům [4][2].
- Brát SMS jako dostatečné MFA pro adminy [3].
- Smazat účet odešlého člověka hned, bez předání dat; nebo naopak účet nechat běžet [8][9][7].
- Spoléhat, že cloudový dodavatel zálohuje data za firmu [11].
- Zálohovat a nikdy nezkusit obnovu [5][10].
- Sdílet jeden admin účet s IT technikem [2][7].
- Zaplatit na „nový účet“ dodavatele jen podle e-mailu [12].
- Tvrdit, že NIS2 se týká každé firmy, nebo že se netýká nikoho pod 50 lidí bez kontroly seznamu služeb [14][16].

## Zdroje
[1] NIST, NIST Cybersecurity Framework 2.0: Small Business Quick-Start Guide, NIST SP 1300, 2024-02, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf, staženo 2026-12-17
[2] NCSC, Cyber Essentials: Requirements for IT Infrastructure v3.3, 2026-04 (User access control), https://www.ncsc.gov.uk/files/cyber-essentials-requirements-for-it-infrastructure-v3-3.pdf, staženo 2026-12-17
[3] CISA, Implementing Phishing-Resistant MFA (fact sheet), 2022-10, https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf, staženo 2026-12-17
[4] NIST, SP 800-63B-4 Digital Identity Guidelines: Authentication and Authenticator Management, 2025-08 (3.1.1.2 Password Verifiers, phishing resistance), https://pages.nist.gov/800-63-4/sp800-63b.html, staženo 2026-12-17
[5] NCSC, Small organisations guide to cyber security (Secure your important online accounts; Backing up your data; Spotting cyber attacks), publikováno 2026-04-09, revize 2026-07-21, https://www.ncsc.gov.uk/collection/small-organisations-guide-to-cyber-security, staženo 2026-12-17
[6] ENISA, Kybernetická bezpečnost pro malé a střední podniky: 12 kroků k zabezpečení vašeho podniku, 2021-06-28, https://www.enisa.europa.eu/sites/default/files/all_files/ENISA%20Cybersecurity%20guide%20for%20SMEs_CS.pdf, staženo 2026-12-17
[7] Center for Internet Security, CIS Controls Assessment Specification, Controls 5, 6 a 11 (safeguardy 5.2, 5.4, 6.1, 6.2, 6.5, 11.1–11.5; verze na stránce neuvedena, číslování odpovídá v8/v8.1), https://cas.docs.cisecurity.org/en/latest/source/Controls6/, staženo 2026-12-17
[8] Microsoft Learn, Remove a former employee: Overview a Step 1, aktualizováno 2026-12-15, https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee, staženo 2026-12-17 [produkt]
[9] Google Workspace Help, Restore a recently deleted user, https://knowledge.workspace.google.com/admin/users/restore-a-recently-deleted-user, staženo 2026-12-17 [produkt]
[10] CISA, Back Up Business Data, https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data, staženo 2026-12-17
[11] Microsoft Learn, Shared responsibility in the cloud, aktualizováno 2026-12-16, https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility, staženo 2026-12-17 [produkt]
[12] FBI IC3, Business Email Compromise: The $50 Billion Scam, I-060923-PSA, 2023-06-09, https://www.ic3.gov/PSA/2023/psa230609, staženo 2026-12-17
[13] NCSC, Recovering a hacked account, publikováno 2018-12-17, revize 2022-08-24, https://www.ncsc.gov.uk/guidance/recovering-a-hacked-account, staženo 2026-12-17
[14] Zákon č. 264/2025 Sb., o kybernetické bezpečnosti (§ 3–6, § 15 odst. 5), účinnost 1. 11. 2025, https://www.zakonyprolidi.cz/cs/2025-264, staženo 2026-12-17
[15] Evropská komise, SME definition (doporučení 2003/361/ES), https://single-market-economy.ec.europa.eu/smes/sme-fundamentals/sme-definition_en, staženo 2026-12-17
[16] NÚKIB, Vyhláška č. 408/2025 Sb., o regulovaných službách (příloha), účinnost 1. 11. 2025, https://www.zakonyprolidi.cz/cs/2025-408, staženo 2026-12-17
[17] NÚKIB, Vyhláška č. 410/2025 Sb., o bezpečnostních opatřeních poskytovatele regulované služby v režimu nižších povinností (§ 3 odst. 5, příloha č. 2), https://www.zakonyprolidi.cz/cs/2025-410, staženo 2026-12-17
