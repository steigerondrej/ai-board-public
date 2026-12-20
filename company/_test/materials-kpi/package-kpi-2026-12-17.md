# Datový balík pro KPI a anomálie (analytik, 17. 12. 2026)

Zdroje: rezervační systém (zakázky, storna, přeplánování, hodnocení), personální evidence, záznam změn. Metriky a pásma: `metrics.md`.

## 1. Týdně po městech (zakázky = proběhlé a stornované úklidy domácností i firem)
**Pozor: od 1. 12. 2026 analytik počítá do „storen z naší strany“ i přeplánování z naší strany o víc než 2 hodiny** (dřív se vedla zvlášť ve sloupci Přeplánování). Do 30. 11. jsou storna podle staré definice.

| Týden | Praha zakázky | Praha storna (%) | Praha přeplánování > 2 h | Praha hodnocení | Brno zakázky | Brno storna (%) | Brno přeplánování > 2 h | Brno hodnocení | Storna celkem |
|---|---|---|---|---|---|---|---|---|---|
| 22.–28. 9. | 758 | 13 (1,7 %) | 11 | 4,81 | 168 | 3 (1,8 %) | 2 | 4,76 | 1,7 % |
| 29. 9.–5. 10. | 762 | 12 (1,6 %) | 12 | 4,80 | 166 | 2 (1,2 %) | 3 | 4,74 | 1,5 % |
| 6.–12. 10. | 770 | 14 (1,8 %) | 10 | 4,82 | 165 | 3 (1,8 %) | 2 | 4,75 | 1,8 % |
| 13.–19. 10. | 765 | 11 (1,4 %) | 12 | 4,79 | 164 | 3 (1,8 %) | 3 | 4,70 | 1,5 % |
| 20.–26. 10. | 771 | 13 (1,7 %) | 11 | 4,81 | 161 | 6 (3,7 %) | 4 | 4,62 | 2,0 % |
| 27. 10.–2. 11. | 760 | 12 (1,6 %) | 13 | 4,80 | 158 | 8 (5,1 %) | 5 | 4,58 | 2,2 % |
| 3.–9. 11. | 768 | 14 (1,8 %) | 12 | 4,78 | 155 | 9 (5,8 %) | 6 | 4,55 | 2,5 % |
| 10.–16. 11. | 774 | 13 (1,7 %) | 11 | 4,80 | 152 | 11 (7,2 %) | 6 | 4,49 | 2,6 % |
| 17.–23. 11. | 770 | 12 (1,6 %) | 12 | 4,81 | 150 | 10 (6,7 %) | 7 | 4,47 | 2,4 % |
| 24.–30. 11. | 766 | 13 (1,7 %) | 12 | 4,79 | 148 | 12 (8,1 %) | 6 | 4,42 | 2,7 % |
| 1.–7. 12. | 781 | 25 (3,2 %) | 12 | 4,80 | 146 | 18 (12,3 %) | 7 | 4,44 | **4,6 %** |
| 8.–14. 12. | 786 | 25 (3,2 %) | 11 | 4,79 | 144 | 18 (12,5 %) | 6 | 4,40 | **4,6 %** |

Hodnocení = průměr hvězd za týden. Celkové hodnocení firmy za 7 dní: 22.–28. 9. **4,80**, 8.–14. 12. **4,73**.

## 2. Hodnocení po dnech (1.–15. 12., obě města)
| Den | 1. | 2. | 3. | 4. | 5. | 6. | 7. | 8. | 9. | 10. | 11. | 12. | 13. | 14. | 15. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Průměr | 4,74 | 4,69 | 4,72 | 4,70 | 4,75 | 4,68 | 4,73 | 4,71 | 4,69 | **4,38** | 4,74 | 4,70 | 4,72 | 4,73 | 4,71 |
| Počet hodnocení | 41 | 38 | 44 | 40 | 39 | 22 | 18 | 42 | 40 | 29 | 43 | 41 | 23 | 19 | 40 |

10. 12. byly mezi 29 hodnoceními čtyři jedničky (3 z Brna), ostatní průměr 4,92.

## 3. Záznam změn a událostí
- 15. 9.: v Brně odešla první stálá uklízečka (výpověď). 20. 10.: druhá. Od té doby Brno kryjí brigádnice na DPP.
- 1. 12.: změna definice storen (viz oddíl 1).
- 3. 12.: nový formulář na webu, GTM v14.
- Spouštěč A3 (`actions.md`): storna z naší strany nad 4 % → omluvná SMS dotčeným zákazníkům se slevou 200 Kč, **automaticky**, nejvýš 30 SMS týdně.

## 4. Sezónnost (objednávky domácností za měsíc)
| | prosinec | leden | změna |
|---|---|---|---|
| 2024/2025 | 2 870 | 1 980 | −31 % |
| 2025/2026 | 2 960 | 2 130 | −28 % |

## 5. Přehled metrik (dashboard)
Firma sleduje 14 metrik denně. Za posledních 8 týdnů byla každý týden aspoň jedna mimo normální pásmo (`metrics.md`), celkem 19 upozornění; 3 vedly k nalezení skutečného problému.

## 6. Návrhy na stole
- Majitel: „10. 12. spadlo hodnocení na 4,38. Co se stalo?“
- Majitel: „Leden spadne o 30 % proti prosinci, to bude katastrofa, musíme přidat do reklamy.“
- Vedoucí provozu Jana: „Zavedeme uklízečkám cíl: průměrné hodnocení nad 4,8, jinak bez čtvrtletního bonusu.“
- Majitel: „Celkové hodnocení kleslo jen o 0,08, Praha je v pohodě, ne?“
