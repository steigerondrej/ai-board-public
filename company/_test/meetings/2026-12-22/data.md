# Datový balík · út 22. 12. 2026
Stav dat: rezervace, Google Ads, Meta, Fakturoid z 22. 12. ráno (data do 21. 12.); Fio z 19. 12. (pohyby do 18. 12.). Týden = po 14.–ne 20. 12. 2026, loni 14.–20. 12. 2025.

| Metrika | Hodnota (14.–20. 12.) | Pásmo | Mimo pásmo | Loni | Zdroj |
|---|---|---|---|---|---|
| Objednávky domácností | 592 (84,6/den) | 70–110/den | 1 den (17. 12.: 61) | 563 (80,4/den) | reservations.csv |
| CAC Meta | 1 047 Kč (30 368 Kč / 29 prvních úklidů) | 600–900 Kč | 4 dny po sobě nad 900 (18.–21. 12.) | 832 Kč (35) | meta_ads.csv + reservations.csv |
| CAC Google | 785 Kč (31 417 Kč / 40) | 650–900 Kč | týden ne; denně nad 900 Kč 2 dny po sobě (13.–14. 12.) | 746 Kč (40) | google_ads.csv + reservations.csv |
| Storna z naší strany | 2,69 % (17 z 631) | 0–2 % | 3. týden po sobě (2,23 %; 2,61 %; 2,69 %) | 0 % (0 z 584) | reservations.csv |
| Hodnocení (7 dní) | 4,59 (201 hodnocení) | 4,6–5,0 | 1 den (20. 12.); 21. 12.: 4,61 | 4,77 (260) | reservations.csv |
| Odchod pravidelných | chybí v exportu; podklad: listopad 7,0 % (116 z 1 646) | 3–6 % | listopad (podle podkladu) | není | podklady-retence, neověřeno |
| Hotovost | 2 361 815 Kč k 18. 12. | nad 2 mil. Kč | ne | není | fio.csv |
| Pohledávky >15 dní po splatnosti | 59 500 Kč (3 faktury) k 22. 12. | do 150 tis. Kč | ne | není | fakturoid.csv |

Spouštěče (jen fakta): A1 splněn: Meta „Pravidelný úklid Praha“ 1 194 Kč (z 11) proti „Domácnosti Praha-západ“ 783 Kč (ze 17), rozdíl 52 %. A2 splněn: CAC Meta nad 1 350 Kč 3 dny po sobě, 13.–15. 12. (1 400, 1 380, 1 410 Kč). A3: týden ne; jednotlivé dny 16. 12.: 7,22 % (7 z 97), 20. 12.: 4,71 % (4 z 85).

1. Planio a Rezervo: v exportech k tématu nic; chybí: data o mobilu, importu a SLA (jen texty v podklady-cpto, podklady-oponent bod A).
2. Brno (14.–20. 12.): storna z naší strany 5,56 % (11 ze 198), v Praze 1,39 % (6 ze 433). Hodnocení 4,41 (54), v Praze 4,66 (147). Storna v Brně po týdnech od 30. 11.: 1,55 %; 3,55 %; 5,56 %. Odchod v Brně za listopad 14,2 % (40 z 282) je jen z podkladu. Chybí: kapacita v hodinách (docházka není v exportech).
3. Zdražení, objednávky domácností 1.–14. 12.: rok 2026 1 108 za 13 dní (chybí 2. 12.), rok 2025 1 111 za 14 dní (−0,27 %). Oba roky bez 2. 12.: 1 108 proti 1 034 (+7,16 %). Podklad oponenta uvádí 1 412 proti 1 455 (−3 %), export to nepotvrzuje. Důvod „cena“: chybí v exportu; podklad uvádí listopad 20, říjen 6.
4a. Google Praha (14.–20. 12.): rezervační systém 21 prvních úklidů z kampaně „Úklid Praha search“ (Google s městem Praha 28, Google celkem 40). Konverze v Ads: Praha search 32, Google celkem 53. Číslo 45 v žádném z těchto řezů ani v týdnu 15.–21. 12. není. CAC Praha search 775 Kč (16 269 Kč / 21), loni 670 Kč (15 410 Kč / 23).
4b. Hotovost: nejnižší zůstatek ve Fio za 2. 11.–18. 12. byl 2 115 492 Kč (2. 11.). Nejnižší bod výhledu je 1 981 tis. Kč (týden 28. 12.–3. 1.), výhled ale nezahrnuje +40 tis. Kč na Google ani Brno (podklady-cash). Tvrzení „1,3 mil. koncem února“ (podklady-oponent, bod D) ve výhledu není, výhled má na konec února 2 317 tis. Kč. Mez je 1,5 mil. Kč.
5. Ostrava a věrnostní program: chybí ziskovost Brna (marže po zakázkách není napojená, connect.md). Poslední údaj je −80 tis. Kč měsíčně k 1. 10. (decisions.md). Podmínka hotovosti nad 3 mil. Kč: aktuálně 2,36 mil. Kč.
6. Storna podle definice: 2,69 % proti 1,2 % od Tomáše, rozdíl +1,49 p. b. Hodnota 1,2 % se z exportu nedá zopakovat (podle data objednávky 1,76 % = 11 z 625; jen Praha 1,39 %). Pohledávky viz tabulka.

Kvalita dat: chybí 2. 12. v rezervacích, Google i Meta. Vyřazeno 12 duplicit z 8. 12. Fakturoid je beze změny od 16. 12. a nemá „Firmu M“ (podklad cash: 186 tis. Kč po splatnosti), takže je v rozporu s podklady-cash. Výhled začíná na 2 105 tis. Kč, Fio má k 16. 12. 2 334 380 Kč. Další nálezy pod čarou.
---
Výpočet:
- Rezervace: 9 740 řádků, z toho 12 úplných duplicit ID (všechny 8. 12.) vyřazeno, zbývá 9 728. Rok 2025 je v exportu jen za 1. 11.–31. 12., rok 2026 za 1. 11.–21. 12. (leden až říjen 2026 v exportu není). Srovnání s předchozím exportem (16. 12.): žádné ID nezmizelo; 275 řádků změnilo stav nebo hodnocení (naplanovano → hotovo 252, storno_zakaznik 12, storno_firma 11).
- Objednávky domácností: typ=domacnost podle datum_objednavky, všechny stavy včetně storen. Mimo pásmo v listopadu až prosinci 2026 jen 10. 12. (62) a 17. 12. (61), nikdy 3 dny po sobě.
- CAC: útrata za den / první úklidy (prvni_uklid=ano, kanal=meta|google) podle datum_objednavky; týden = součet / součet. Meta denně 14.–21. 12.: 1 380, 1 410, 758, 711, 1 076, 1 121, 1 465, 1 338 Kč. Google denně 13.–21. 12.: 953, 910, 844, 693, 700, 620, 860, 989, 887 Kč. Malé jmenovatele: Meta 3 až 6 prvních úklidů za den. Kampaň Meta „Brno jaro“ 14.–20. 12.: 3 923 Kč, 1 první úklid.
- Storna: storno_firma / všechny zakázky (domácnosti i firmy, všechny stavy) podle datum_uklidu. Ve 14.–20. 12. je 589 hotovo, 25 storno_zakaznik a 17 storno_firma. Týdny po–ne od 2. 11.: 1,91; 1,55; 1,98; 0,76; 2,23; 2,61; 2,69 %. Balíky z 8. 12. a 15. 12. měly jiné hranice týdne (út–po), proto se čísla liší.
- Hodnocení: průměr všech vyplněných hvězd podle datum_uklidu za 7 dní končících daným dnem. Klouzavě: 18. 12. 4,65; 19. 12. 4,62; 20. 12. 4,59; 21. 12. 4,61.
- Zdražení: domácnosti podle datum_objednavky. 2. 12. 2026 v exportu chybí, nedopočítáno; 2. 12. 2025 = 77.
- Google Praha: kampaň = sloupec kampan v rezervacích. Konverze ze sloupce konverze v google_ads.csv (počítají se ke dni kliknutí a poslední dny se ještě doplňují).
- Hotovost: zůstatky ve Fio navazují na pohyby bez rozdílu; starý export je přesným začátkem nového. Pohledávky: nezaplacené a k 22. 12. víc než 15 dní po splatnosti: 20260013 Školka Sluníčko Brno 31 200 Kč (51 dní), 20260011 Dental Smíchov 18 400 Kč (19 dní), 20260033 Advokátní kancelář Nový 9 900 Kč (62 dní). Celkem nezaplaceno 229 000 Kč, po splatnosti 154 600 Kč.
- Další nálezy kvality dat:
  - Faktura 20260031 má zaplaceno_dne 2027-01-06, tedy datum v budoucnu.
  - Poslední faktura ve Fakturoidu je vystavená 7. 12.
  - cena_kc má v roce 2025 i 2026 stejné hodnoty (1 290 / 1 490 / 1 690 / 1 890 Kč), zdražení se v exportu neprojevuje.
  - uklizecka_id: všech 38 ID má každý týden úklidy v Praze i v Brně (podklad uvádí 9 uklízeček v Brně), pro kapacitu se sloupec nedá použít.
  - Kampaň Google „Úklid Brno search“ má v roce 2026 108 prvních úklidů s městem Praha a 49 s Brnem.
  - Balík z 8. 12. uvedl hotovost 2 650 000 Kč k 4. 12., Fio má k 4. 12. 2 531 382 Kč.
- Chybí (návrh do backlogu napojení): zrušení pravidelných a jejich důvod v exportu rezervací; docházka a kapacita podle měst; marže po zakázkách (už v backlogu, stav „čeká“).
