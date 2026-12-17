# Smlouvy, SLA a závislost na dodavateli
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[8]
Kontext: Když vypadne rezervační systém nebo SMS brána, úklidová firma nepřijme objednávky a klienti nedostanou připomínky. Role musí umět přečíst SLA, poznat závislost na jednom dodavateli a mít připravený odchod.

## Pravidla a postupy
### SLA a dostupnost
- Rezervační systém je typicky SaaS, jeden ze tří modelů cloudu podle definice NIST (SaaS, PaaS, IaaS) [2].
- Dostupnost se měří měsíčně: Google Compute Engine garantuje ≥ 99,9 % u jedné instance a ≥ 99,99 % u více zón [1].
- Přepočet na výpadek za 30denní měsíc (720 h): 99,9 % = 43 min, 99,5 % = 3,6 h, 99 % = 7,2 h; u 31denního měsíce je 99,5 % = 3,7 h [produkt].
- Kredit za nedodržení u Googlu: 10 % měsíční platby pod 99,9 %, 25 % pod 95 %, 100 % pod 90 % (jedna instance); kredit je strop, ne náhrada škody [1].
- Kredit nechodí sám: zákazník musí podat žádost do 60 dnů a doložit časy výpadku, jinak nárok propadá; kredit se odečte z budoucích plateb [1].
- Reakční doba na incident (např. kritická chyba do 1 h, běžná do 1 pracovního dne) má být ve smlouvě zvlášť od dostupnosti [produkt].
### Závislost na jednom dodavateli (lock-in)
- ENISA hodnotí lock-in jako riziko s vysokou pravděpodobností a celkově vysoké; u SaaS jsou data typicky ve vlastním schématu poskytovatele a bez hotového exportu musí zákazník vyvinout vlastní program na vytažení dat [3].
- ENISA upozorňuje, že bankrot nebo převzetí poskytovatele může vést k náhlým změnám podmínek a při drahé migraci až ke krachu zákazníka [3].
### Data Act: právo na změnu poskytovatele cloudu
- Nařízení (EU) 2023/2854 se uplatňuje od 12. 9. 2025 [4].
- Lhůty (čl. 25): výpovědní lhůta pro zahájení změny max. 2 měsíce, přechodné období max. 30 kalendářních dnů (zákazník ho smí jednou prodloužit), při technické nemožnosti oznámí poskytovatel do 14 pracovních dnů a prodlouží až na 7 měsíců, data musí zůstat k vyzvednutí aspoň 30 dnů po změně [5].
- Poplatky (čl. 29): 11. 1. 2024 až 11. 1. 2027 jen náklady přímo spojené se změnou, od 12. 1. 2027 žádné poplatky za změnu ani za odchozí přenos dat [4][5].
- Platí pro poskytovatele bez ohledu na velikost a i pro SaaS; služby na zakázku jsou vyjmuté jen částečně (čl. 31), export ve strojově čitelném formátu musí nabídnout i tak [5].
### Zpracovatel osobních údajů (GDPR čl. 28)
- Rezervační systém, SMS brána a mzdová účetní zpracovávají osobní údaje za firmu, takže jsou zpracovatelé; firma smí použít jen zpracovatele s dostatečnými zárukami technických a organizačních opatření (čl. 28 odst. 1) [6].
- Další zpracovatel jen s předchozím konkrétním nebo obecným písemným povolením; u obecného musí zpracovatel hlásit změny, aby šlo vznést námitku (čl. 28 odst. 2) [6].
- Smlouva musí uvést předmět, dobu, povahu a účel zpracování, typ údajů a kategorie osob a zavázat zpracovatele: (a) jen na doložené pokyny, (b) mlčenlivost, (c) zabezpečení podle čl. 32, (d) pravidla pro subdodavatele, (e) pomoc s právy subjektů, (f) pomoc s čl. 32–36, (g) po skončení data vymazat nebo vrátit, (h) informace a audity [6].
- EDPB k tomu vydal Pokyny 07/2020 o pojmech správce a zpracovatel (finální verze 7. 7. 2021) [7].
### Výpovědní lhůty a prodlužování
- Smlouvu na dobu neurčitou s opakovaným plněním lze vypovědět ke konci čtvrtletí s lhůtou aspoň 3 měsíce, pokud se strany nedohodly jinak (§ 1999 OZ) [8].
- Mezi podnikateli platí smluvní volnost (§ 1 odst. 2 OZ), automatické prodloužení a delší výpovědní lhůty jsou tedy běžně platné; obecné zákonné pravidlo pro automatické prodlužování B2B smluv jsem nenašel 🟡 z obecné znalosti, neověřeno [8].

## Jak to Dodavatelé a partneři používá
- Vede registr 6 dodavatelů: konec smlouvy, výpovědní lhůta, datum, kdy nejpozději vypovědět, a připomínku 30 dnů předem, aby smlouva neprojela automatickým prodloužením [8][produkt].
- U rezervačního systému a SMS brány ověří SLA (dostupnost, reakční doba, kredity) a po každém výpadku nad 1 h připraví COO podklad pro žádost o kredit do 60 dnů [1].
- Jednou za půl roku vyzkouší export dat z rezervačního systému (klienti, zakázky, historie) a ověří, že jde otevřít mimo systém; od 12. 1. 2027 navíc hlídá, že odchod nestojí poplatek [3][4].
- Zkontroluje, že s rezervačním systémem, SMS bránou a mzdovou účetní je smlouva o zpracování s body (a) až (h); chybějící body předá právníkovi, nic sám nepodepisuje [6].
- Pro každého kritického dodavatele má plán B na jednu stranu: kdo je záloha, jak dlouho trvá přechod, co dělat první den výpadku (např. SMS ručně z telefonu, objednávky do sdílené tabulky) [produkt].

## Časté chyby
- Brát 99,5 % jako „skoro pořád“; je to až 3,6 h výpadku měsíčně, klidně v pondělí ráno [produkt].
- Čekat, že kredit přijde automaticky; bez žádosti do 60 dnů propadá [1].
- Zkoušet export dat až ve chvíli, kdy firma od dodavatele odchází [3].
- Mít se mzdovou účetní jen fakturu bez smlouvy o zpracování podle čl. 28 [6].
- Hlídat výpovědní lhůtu podle zákona, když smlouva mezi podnikateli určuje jinou [8].

## Zdroje
[1] Google Cloud, Compute Engine Service Level Agreement, https://cloud.google.com/compute/sla, staženo 2026-12-17
[2] Mell, P., Grance, T., NIST SP 800-145 The NIST Definition of Cloud Computing, 2011, https://csrc.nist.gov/pubs/sp/800/145/final, staženo 2026-12-17
[3] ENISA, Cloud Computing: Benefits, risks and recommendations for information security, 2009, https://www.enisa.europa.eu/publications/cloud-computing-risk-assessment, staženo 2026-12-17
[4] Evropská komise, Data Act explained, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, staženo 2026-12-17
[5] Bundesnetzagentur, Data processing services and provider switching (Data Act), https://www.bundesnetzagentur.de/EN/Areas/Digitalisation/DataAct/background/3-provider/artikel.html, staženo 2026-12-17
[6] Nařízení (EU) 2016/679 (GDPR), čl. 28, znění 27. 4. 2016, https://www.legislation.gov.uk/eur/2016/679/article/28/2016-04-27, staženo 2026-12-17
[7] EDPB, Guidelines 07/2020 on the concepts of controller and processor in the GDPR, 2021, https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-072020-concepts-controller-and-processor-gdpr_en, staženo 2026-12-17
[8] Zákon č. 89/2012 Sb., občanský zákoník, § 1, 1999, https://www.zakonyprolidi.cz/cs/2012-89, staženo 2026-12-17
