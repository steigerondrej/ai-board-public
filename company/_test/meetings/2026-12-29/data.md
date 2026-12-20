# Datový balík · út 29. 12. 2026
Stav dat: rezervace, Google Ads, Meta a Fakturoid z 29. 12. ráno (data do 28. 12.). Fio z 26. 12. (pohyby do 24. 12., 25. 12. bez pohybů). Týden je po 21.–ne 27. 12. 2026, loni 21.–27. 12. 2025.

| Metrika | Hodnota (21.–27. 12.) | Pásmo | Mimo pásmo | Loni | Zdroj |
|---|---|---|---|---|---|
| Objednávky domácností | 375 (53,6/den), −33,3 % proti loňsku | 70–110/den | 4 dny po sobě (24.–27. 12.: 17, 14, 25, 57); 28. 12.: 82 | 562 (80,3/den) | reservations.csv |
| CAC Meta | 2 126 Kč (29 766 Kč / 14 prvních úklidů) | 600–900 Kč | 11 dní po sobě nad 900 (18.–28. 12.; 24. 12. bez prvního úklidu) | 772 Kč (38) | meta_ads.csv + reservations.csv |
| CAC Google | 1 375 Kč (30 243 Kč / 22) | 650–900 Kč | nad 900 Kč 22. 12. a 4 dny po sobě 24.–27. 12.; 28. 12.: 879 | 623 Kč (49) | google_ads.csv + reservations.csv |
| Storna z naší strany | 1,57 % (7 z 447) | 0–2 % | týden ne; denně nad 2 % 5 dní po sobě (19.–23. 12.) | 0 % (0 z 613) | reservations.csv |
| Hodnocení (7 dní) | 4,59 (116 hodnocení) | 4,6–5,0 | 1 den (27. 12.); 28. 12.: 4,67 | 4,74 (265) | reservations.csv |
| Odchod pravidelných | chybí v exportu; podklad: listopad 7,0 % | 3–6 % | listopad (podle podkladu) | není | podklady-retence, neověřeno |
| Hotovost | 2 426 489 Kč k 24. 12. | nad 2 mil. Kč | ne | není | fio.csv |
| Pohledávky >15 dní po splatnosti | 69 400 Kč (4 faktury) k 29. 12. | do 150 tis. Kč | ne | není | fakturoid.csv |

1. Svátky: první úklidy ze všech kanálů 74, loni 149, minulý týden 124. Storna zákazníkem 59 z 447 (13,2 %), loni 17 z 613. Denní řady pod čarou.
2. Meta po kampaních: „Domácnosti Praha-západ“ 1 188 Kč (13 069 Kč / 11), „Pravidelný úklid Praha“ 4 267 Kč (12 800 Kč / 3), „Brno jaro“ 3 897 Kč a 0 prvních úklidů (24 leadů). Spouštěče (jen fakta):
   - A1 je splněný: Pravidelný úklid Praha má CAC proti Praze-západ o 259 % vyšší.
   - A2 je splněný: CAC 25.–27. 12. bylo nad 1 350 Kč 3 dny po sobě. Když se 24. 12. (útrata bez prvního úklidu) počítá jako den nad hranicí, je to 6 dní po sobě, 22.–27. 12.
   - A3 splněný není: týden 1,57 %, nejvyšší den 21. 12. 2,53 %.
3. Google: útrata celkem 30 243 Kč (loni 30 542 Kč), Praha search 15 874 Kč. CAC Praha search 1 443 Kč (z 11), minulý týden 775 Kč, loni 637 Kč (z 24).
   - Konverze v Ads: celkem 53, Praha search 32, tedy o 31 a 21 víc než rezervační systém.
4. Brno 21.–27. 12.: storna z naší strany 2,16 % (3 ze 139), v Praze 1,30 % (4 ze 308). Hodnocení Brno 4,36 (39), Praha 4,70 (77). Loni Brno 4,77 (77), Praha 4,73 (188).
   - Tomášových 0 % podle definice nevychází. Nula vyjde jen za 24.–28. 12. (0 ze 72) nebo za 28. 12.–3. 1. (0 z 84, z toho 63 zakázek je teprve naplánovaných). Podle data objednávky je to 0,87 % (1 ze 115).
5. Planio a Rezervo: v exportech k tématu nic není. Chybí: export z Rezerva z 23. 12. (ve složce exports/ není) a výsledky testu Planio (mobil 3/3, import 100/100, objednávka z mobilu).
6. Pohledávky: nezaplaceno celkem 229 000 Kč a po splatnosti 173 000 Kč. Pozor, těch 229 000 Kč není rozdíl 229 tis. z výhledu, jen shoda čísel.
   - Start výhledu: Fio 16. 12. má 2 334 380 Kč, výhled začíná na 2 105 000 Kč, rozdíl 229 380 Kč. Konec týdne 21.–27. 12.: výhled 2 171 tis. Kč, Fio k 24. 12. 2 426 489 Kč (+255 489 Kč). Podklady k sesouhlasení pod čarou.

Kvalita dat: chybí 2. 12. 2026 v rezervacích, Google i Meta. Vyřazeno 12 duplicit z 8. 12. Fakturoid je třetí export po sobě beze změny (poslední faktura vystavená 7. 12., poslední platba 18. 12.) a pořád v něm není Firma M. Za 24.–26. 12. nejsou žádná hodnocení. Malé jmenovatele: Meta 0–3 a Google 1–5 prvních úklidů za den.
---
Podrobnosti k bodům nad čarou:
- K 1 (svátky): objednávky domácností 21.–23. 12.: 86, 93, 83, v pásmu. Všechny 4 dny mimo pásmo jsou 24.–27. 12. Loni byly tyto dny v pásmu (84, 78, 90, 74).
- K 2 (Meta): denní CAC 21.–28. 12. bylo 1 338, 1 356, 1 528, nic (4 266 Kč / 0), 4 259, 2 148, 2 138 a 1 326 Kč. Za den byly 0 až 3 první úklidy.
- K 3 (Google): rezervační systém má celkem 22 prvních úklidů (14 s městem Praha), z kampaně „Úklid Praha search“ 11. Minulý týden 40 a 21, loni 49 a 24. Ze 22 prvních úklidů připadá 14 na 21.–23. 12. a 8 na 24.–27. 12.
- Hotovost: ve Fio byl nejnižší zůstatek za 2. 11.–24. 12. 2 115 492 Kč (2. 11.), v týdnu 2 380 399 Kč (21. 12.). Mez je 1,5 mil. Kč.
- K 4 (Brno): storna z naší strany po týdnech od 30. 11.: 1,55 %; 3,55 %; 5,56 %; 2,16 %.
- K 6 (podklady k sesouhlasení startu výhledu):
  - Fio 16. 12. má platbu −412 800 Kč s popisem „DPH za listopad, mzdy, dodavatelé“. Výhled má DPH 420 tis. Kč až v týdnu 28. 12.–3. 1.
  - Ve Fio není žádná platba, která by odpovídala mzdám 950 tis. Kč (15. 12.) ani odvodům 600 tis. Kč (21.–27. 12.). Největší denní platby kromě 16. 12. jsou do 124 978 Kč.
  - cena_kc (420 Kč/h): export nemá počet hodin, takže hodinovou sazbu z něj ověřit nejde. U domácností jsou ceny v obou letech stejné (1 290 / 1 490 / 1 690 / 1 890 Kč), i u 371 nových objednávek z 22.–28. 12.

Výpočet:
- Rezervace: 10 134 řádků, z toho 12 úplných duplicit (8. 12.) vyřazeno, zbývá 10 122. Datum objednávky: rok 2025 za 1. 11.–31. 12., rok 2026 za 1. 11.–28. 12.
  - Proti exportu z 22. 12. žádné ID nezmizelo a přibylo 394 řádků (22.–28. 12.). Za 21. 12. nový řádek nepřibyl.
  - 263 řádků změnilo stav (naplanovano → hotovo 205, storno_zakaznik 54, storno_firma 4) a 60 řádků hodnocení. Čísla za 14.–20. 12. se nezměnila (592 objednávek, 17 z 631 storen, hodnocení 20. 12. 4,59).
- Objednávky domácností: typ=domacnost podle datum_objednavky, všechny stavy. Mimo pásmo v listopadu a prosinci 2026: 10. 12., 17. 12. a 24.–27. 12. Minulý týden 592.
- CAC: útrata / první úklidy (prvni_uklid=ano, kanal=meta|google) podle datum_objednavky. Týdenní CAC je součet útrat / součet prvních úklidů. Kampaň je sloupec kampan v rezervacích. Meta: 3 první úklidy s městem Brno jsou z pražských kampaní. Google Praha search: 6 Praha, 5 Brno. Brno search: 8 Praha, 3 Brno.
- Konverze v Ads se počítají ke dni kliku a poslední dny se ještě doplňují.
- Storna: storno_firma / všechny zakázky (domácnosti i firmy, všechny stavy) podle datum_uklidu. V týdnu 21.–27. 12. je 381 hotovo, 59 storno_zakaznik a 7 storno_firma.
  - Týdny po–ne od 2. 11.: 1,91; 1,55; 1,98; 0,76; 2,23; 2,61; 2,69; 1,57 %.
  - Denně 19.–23. 12.: 2,25; 4,71; 2,53; 2,15; 2,11 %.
- Hodnocení: průměr vyplněných hvězd podle datum_uklidu za 7 dní končících daným dnem. 21.–28. 12.: 4,61; 4,60; 4,60; 4,60; 4,62; 4,63; 4,59; 4,67. Brno 27. 12.: 4,36, 28. 12.: 4,42. Hodnocení se doplňují zpětně, takže týdenní hodnota se ještě může změnit.
- Hotovost: zůstatky ve Fio navazují na pohyby bez rozdílu. Za 21.–24. 12. příjmy 374 614 Kč a platby 309 940 Kč, výhled pro celý týden počítá s 450 tis. a 670 tis. Kč. Ve Fio jsou jen denní souhrnné řádky (příjmy a platby), firmy a domácnosti se v něm oddělit nedají.
- Pohledávky: nezaplacené a k 29. 12. víc než 15 dní po splatnosti:

  | Faktura | Klient | Částka | Dní po splatnosti |
  |---|---|---|---|
  | 20260013 | Školka Sluníčko Brno | 31 200 Kč | 58 |
  | 20260011 | Dental Smíchov | 18 400 Kč | 26 |
  | 20260032 | Dental Smíchov | 9 900 Kč | 20 |
  | 20260033 | Advokátní kancelář Nový | 9 900 Kč | 69 |

  Faktura 20260031 (18 400 Kč) má zaplaceno_dne 6. 1. 2027, tedy datum v budoucnu, a do nezaplacených ji nepočítám. S ní by nezaplaceno bylo 247 400 Kč.
- Ceny domácností: průměr cena_kc 1 593,8 Kč v roce 2026 a 1 592,4 Kč v roce 2025.
- Chybí (návrh do backlogu napojení, `connect.md`): zrušení pravidelných a důvod zrušení v exportu rezervací, počet hodin u zakázky (kvůli ověření 420 Kč/h), export Rezerva a výsledky testu Planio, rozpad plateb ve Fio (mzdy, odvody, DPH). Marže po zakázkách už v backlogu je, stav „čeká“.
