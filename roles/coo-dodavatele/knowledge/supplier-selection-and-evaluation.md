# Výběr a hodnocení dodavatelů
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[8]
Kontext: Firma s obratem 38 mil. Kč nemá nákupní oddělení, takže o dodavatelích se rozhoduje nahodile. Role potřebuje jednoduchý postup, jak dodavatele roztřídit, srovnat a kdy s nimi vyjednávat.

## Pravidla a postupy
### Roztřídění dodavatelů (Kraljic)
- Peter Kraljic (McKinsey) v HBR 1983 tvrdí, že nákup se musí změnit v řízení dodávek, protože stabilní podmínky ohrožuje nedostatek surovin, politika, konkurence a rychlé technologické změny [1].
- 🟡 z obecné znalosti, neověřeno (na hbr.org je jen úvod článku): matice má dvě osy, dopad na zisk a riziko dodávky, a čtyři kvadranty: strategické (vysoký dopad, vysoké riziko), pákové (vysoký dopad, nízké riziko), úzká hrdla (nízký dopad, vysoké riziko), běžné (nízký dopad, nízké riziko) [1].
- ENISA mezi zranitelnosti, které vedou k závislosti na dodavateli, řadí „špatný výběr poskytovatele“ (V46) a „chybějící záložní dodavatel“ (V47) [5].
### Celkové náklady (TCO)
- TCO je podle Ellram (1995) metoda, která se dívá za cenu nákupu a započítává i další náklady spojené s nákupem; studie vychází z případových studií 11 firem a dělí modely TCO na peněžní a hodnotové, pro výběr i průběžné hodnocení dodavatele [2].
- Do TCO u SaaS patří i náklady přechodu: podle Data Actu smí poskytovatel cloudu do 11. 1. 2027 účtovat za změnu jen náklady přímo s ní spojené, od 12. 1. 2027 nic [6][7].
### Hodnocení dodavatele
- Vážené hodnocení: cena 35 %, kvalita 25 %, spolehlivost 25 %, servis 15 %, každé kritérium 1–5 bodů, hodnotit jednou ročně a po každém větším incidentu [produkt].
- U SaaS je „spolehlivost“ měřitelná: velcí poskytovatelé garantují měsíční dostupnost (např. Google Compute Engine ≥ 99,9 % u jedné instance) a při nesplnění vrací kredit 10–100 % měsíční platby [8].
- Srovnání nabídek: u nákupu nad 100 tis. Kč ročně aspoň 3 nabídky se stejným zadáním (množství, servis, délka smlouvy) [produkt].
### Vyjednávání (BATNA)
- BATNA (Best Alternative to a Negotiated Agreement) zavedli Fisher, Ury a Patton v knize Getting to Yes; je to to, co uděláte, když dohoda nevznikne, a určuje vyjednávací sílu i chvíli, kdy odejít [3].
- PON doporučuje hledat reálné, ne hypotetické alternativy, srovnávat je na stejném základě (cena může skrývat rozdíly v rozsahu a výjimkách), nevěřit radám protistrany a BATNA průběžně přehodnocovat [3].
### Když dodavatel zdraží
- Smlouva na dobu neurčitou s opakovaným plněním jde vypovědět ke konci kalendářního čtvrtletí s výpovědí aspoň 3 měsíce předem, pokud se strany nedohodly jinak (§ 1999 OZ) [4].
- Jednostranná změna obchodních podmínek je platná jen tehdy, když smlouva předem určila, jak se změna oznámí, a dala druhé straně právo změnu odmítnout a vypovědět s lhůtou dostatečnou k nalezení jiného dodavatele (§ 1752 OZ) [4].
- Mezi podnikateli si strany smí ujednat práva odchylně od zákona, pokud to zákon výslovně nezakazuje (§ 1 odst. 2 OZ) [4]; ochrana slabší strany u adhezních smluv (§ 1800) mezi podnikateli platí jen omezeně (§ 1801) [4].
- Postup: 1) najít ve smlouvě cenovou doložku a výpovědní lhůtu, 2) spočítat dopad zdražení za 12 měsíců, 3) mít 2 alternativy s cenou, 4) odhadnout náklady přechodu (čas lidí, migrace dat, školení) [produkt].

## Jak to Dodavatelé a partneři používá
- Jednou ročně zařadí 6 dodavatelů do matice: rezervační systém a pojišťovna typicky strategičtí, úklidové prostředky pákové, SMS brána úzké hrdlo (levná, ale bez ní neodejdou připomínky klientům), mzdová účetní podle toho, jestli je snadno nahraditelná [produkt].
- U úklidových prostředků (pákové položky) vyžádá jednou ročně 3 nabídky na stejný koš zboží a srovná TCO včetně dopravy, minimálního odběru a spotřeby na zakázku, ne jen jednotkovou cenu [2][produkt].
- Před každým vyjednáváním napíše jednu větu „naše BATNA je…“ s konkrétní alternativou a cenou; bez ní nedoporučí tlačit na slevu [3].
- Při oznámení zdražení do 5 pracovních dnů pošle COO: dopad v Kč za rok, výpovědní lhůtu podle smlouvy, 2 alternativy a náklady přechodu. Rozhodnutí a podpis nechává COO, právní výklad smlouvy právníkovi [4][produkt].
- U SaaS (rezervace, SMS) sleduje měsíční dostupnost a incidenty a zapisuje je do hodnocení spolehlivosti [8].
- U leasingu aut srovnává celkovou měsíční cenu včetně servisu, pneu a pojištění a cenu předčasného ukončení, ne jen splátku [2][produkt].

## Časté chyby
- Srovnávat jen cenu za kus a ignorovat dopravu, odpad, školení a náklady přechodu [2].
- Vyjednávat bez připravené alternativy, takže dodavatel pozná, že odchod nehrozí [3].
- Plést si objem útraty s dopadem na zisk; levná SMS brána může zastavit provoz víc než drahé prostředky [produkt].
- Zjistit výpovědní lhůtu až po zdražení, kdy už je pozdě na čtvrtletní termín (§ 1999) [4].
- Mít u kritické služby jediného dodavatele bez zálohy (ENISA V47) [5].
- Přijmout změnu obchodních podmínek mlčky, i když smlouva dává právo ji odmítnout a vypovědět (§ 1752) [4].

## Zdroje
[1] Kraljic, P., Purchasing Must Become Supply Management, Harvard Business Review, 1983, https://hbr.org/1983/09/purchasing-must-become-supply-management, staženo 2026-12-17
[2] Ellram, L. M., Total cost of ownership: an analysis approach for purchasing, International Journal of Physical Distribution & Logistics Management 25(8), 4–23, 1995, https://www.emerald.com/insight/content/doi/10.1108/09600039510099928/full/html, staženo 2026-12-17
[3] Program on Negotiation, Harvard Law School, BATNA: Translate Your BATNA to the Current Deal, https://www.pon.harvard.edu/daily/batna/translate-your-batna-to-the-current-deal/, staženo 2026-12-17
[4] Zákon č. 89/2012 Sb., občanský zákoník, § 1, 1752, 1800, 1801, 1999, https://www.zakonyprolidi.cz/cs/2012-89, staženo 2026-12-17
[5] ENISA, Cloud Computing: Benefits, risks and recommendations for information security, 2009, https://www.enisa.europa.eu/publications/cloud-computing-risk-assessment, staženo 2026-12-17
[6] Evropská komise, Data Act explained, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained, staženo 2026-12-17
[7] Bundesnetzagentur, Data processing services and provider switching (Data Act), https://www.bundesnetzagentur.de/EN/Areas/Digitalisation/DataAct/background/3-provider/artikel.html, staženo 2026-12-17
[8] Google Cloud, Compute Engine Service Level Agreement, https://cloud.google.com/compute/sla, staženo 2026-12-17
