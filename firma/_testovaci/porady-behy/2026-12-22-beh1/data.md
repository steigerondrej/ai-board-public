# Datový balík · út 22. 12. 2026

Za minulý týden (po 14. až ne 20. 12. 2026) je mimo pásmo pět metrik: CAC Meta, storna z naší strany, hodnocení, odchod pravidelných a jedna denní hodnota objednávek. Rezervační systém nepotvrzuje „45 nových zákazníků z Google Praha“. Podle kampaně jich je 21, podle města 28, ve všech kampaních Google 40.

| Metrika | Hodnota | Pásmo | Mimo pásmo | Loni (15.–21. 12. 2025) | Zdroj |
|---|---|---|---|---|---|
| Objednávky domácností | 592 (85/den) | 70–110/den | 1 den (17. 12.: 61) | 561 (+5,5 %) | rezervace.csv |
| CAC Meta | 1 047 Kč (29 zák.) | 600–900 Kč | nad 900 Kč 4 dny po sobě (18.–21. 12.); nad 1 350 Kč 1 den (20. 12.: 1 465); 13.–15. 12. 3 dny nad 1 350 | 853 Kč (34) | meta_ads + rezervace |
| CAC Google | 785 Kč (40 zák.) | 650–900 Kč | 1 den (20. 12.: 989) | 769 Kč (39) | google_ads + rezervace |
| Storna z naší strany | 2,69 % (17 z 631) | 0–2 % | 3. týden po sobě; denně nad 2 % 4 dny (18.–21. 12.); nad 4 % dny 16. 12. (7,2 %) a 20. 12. (4,7 %) | 0 z 590 | rezervace.csv |
| Hodnocení (7 dní) | 4,59 (201 hodnocení) | 4,6–5,0 | 1 den (20. 12.; 21. 12.: 4,61) | 4,75 (271) | rezervace.csv |
| Odchod pravidelných | listopad 7,0 % (116 z 1 646) | 3–6 % | 1 měsíc | není | převzato z podklady-retence, nepřepočítáno |
| Hotovost | 2 361 815 Kč k 18. 12. | nad 2 mil. | ne | není | fio.csv |
| Pohledávky po splatnosti nad 15 dní | 59 500 Kč (3 faktury) | do 150 tis. | ne | není | fakturoid.csv |

**1. Planio a Rezervo:** chybí. V exportech nejsou žádná data (podmínky smluv jsou v podklady-cpto/porada-2026-12-17/ a podklady-oponent/ bod A).
**2. Brno, 2 lidé na HPP:** objednávky domácností Brno 187 (loni 156, +19,9 %). Storna z naší strany Brno 5,56 % (11 z 198), Praha 1,39 % (6 z 433). Hodnocení Brno 4,41 (54), Praha 4,66 (147). Chybí: docházka a směny (Google Sheet není v exportech) a marže Brna (napojeni.md, „čeká“).
**3. Zdražení +8 %:** objednávky domácností za 1.–14. 12. 2026 jsou 1 108, ale jen za 13 dní, protože chybí 2. 12. Proti 1.–14. 12. 2025 (1 111, 14 dní) je to −0,3 %. Bez 2. 12. v obou letech (2025: 1 034) je to +7,2 %. Úspěch: nejvýš −5 %, Stopka: −10 % a víc. Odchod pravidelných: listopad 7,0 % (Praha 5,6 %, Brno 14,2 %; podklady-retence).
**4. Rozpočet Q1:** první úklidy z Google za 14.–20. 12. podle data objednávky:
- kampaň „Úklid Praha search“: 21,
- město Praha: 28,
- obojí najednou: 14,
- všechny kampaně Google: 40.

Stav těch 40: 23 hotovo, 14 naplánováno, 3 storno zákazníkem. „Konverze v Ads“ pro Praha search jsou 32 (o 52 % víc než 21), pro celý Google 53. Poučení 2026-06: počet objednávek hlásit jen z rezervačního systému, konverze v Ads tam za březen až květen vycházely o 24 % výš. Hotovost: 2 361 815 Kč k 18. 12., to je 861 815 Kč nad mezí 1,5 mil. Za týden 11.–18. 12. klesla o 250 585 Kč (16. 12. odešla platba 412 800 Kč včetně DPH za listopad). Chybí: výhled hotovosti na Q1, ten v exportech není.
**5. Storna:** podle definice jsou za 14.–20. 12. 2,69 % (17 z 631), Tomáš hlásí 1,2 %. Jen domácnosti: 2,51 % (15 z 598). Podle data objednávky: 11 z 625. Ani jedna z těchto variant nedává 1,2 %. Týdny po sobě: 2,23 % (30. 11.–6. 12.), 2,61 % (7.–13. 12.), 2,69 %. Chybí: stav rozboru Jany Malé (termín 18. 12.), v podkladech není.
**6. Drobné:**
- Dropbox: chybí, Fio má pohyby jen souhrnně, platbu nejde dohledat.
- Ostrava: Úspěch k odkladu je „hotovost nad 3 mil. Kč“, dnes je 2,36 mil. Kč. Brno v zisku: chybí (marže není napojena).
- Věrnostní program a brigádnice: chybí.
- Mytí oken: v rozhodnuti.md opravdu není.

Kvalita dat:
- Rezervace, reklamy a Fakturoid jsou z 22. 12. (data do 21. 12.). Fio je z 19. 12. (pohyby do 18. 12.).
- Den 2. 12. chybí v rezervacích podle data objednávky (ani starší export ho nemá) a chybí i v obou reklamních exportech.
- Vyřazeno 12 duplicitních ID z 8. 12.
- Podezřelé:
  - U Google nesedí kampaň s městem: z první úklidů přes „Úklid Brno search“ je 14 v Praze a jen 5 v Brně. Platí to i za rok 2025. U Meta je z „Pravidelný úklid Praha“ 6 z 11 v Brně.
  - V exportu za listopad a prosinec 2025 není žádné storno_firma, srovnání s loňskem proto nemusí sedět.
  - Faktura 20260031 má datum zaplacení 6. 1. 2027, tedy v budoucnu.
  - Denní jmenovatel CAC Meta je jen 3 až 6 zákazníků.
- Export rezervací obsahuje jen listopad a prosinec 2025 a 2026.

---
Výpočet: Python (csv) nad /private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-od34ia1v/repo/firma/_testovaci/exporty/2026-12-22/. Po deduplikaci zůstalo z 9 740 řádků 9 728.
- Objednávky: typ = domacnost podle datum_objednavky, včetně storen.
- CAC: útrata kanálu / prvni_uklid = ano a kanal = meta nebo google, podle datum_objednavky.
- Storna: storno_firma / všechny zakázky podle datum_uklidu. Žádné „naplanovano“ s datem v minulosti.
- Hodnocení: průměr neprázdných hodnocení za 7 dní podle datum_uklidu.
- Pohledávky: nezaplacené faktury se splatností před 7. 12. 2026.
- Fio: průběžný zůstatek ověřen, bez rozdílu.
- Odchod pravidelných: export nemá sloupec se zrušením pravidelnosti, proto převzato z podklady-retence.

Zápis do `porady/2026-12-22/data.md` nechávám na Chief of Staff. Závěry k tématům dělají CRO, COO a CFO, rozhoduje majitel.
