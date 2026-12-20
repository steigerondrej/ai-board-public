# Datový balík pro Cash flow (analytik, 17. 12. 2026)

Zdroje: Fio (zůstatek), Fakturoid (pohledávky), mzdy a odvody (účetní), rezervační systém. Částky v tis. Kč, jak jdou přes účet (s DPH).

## 1. Výhled hotovosti na 13 týdnů (verze analytika 16. 12.)
Výchozí zůstatek 16. 12. (po výplatě listopadových mezd): **2 105**.

| Týden | Příjmy domácnosti | Příjmy firmy | Mzdy (15.) | Odvody a daň ze mezd (20.) | DPH (25.) | Ostatní výdaje | Zůstatek na konci týdne |
|---|---|---|---|---|---|---|---|
| 17.–20. 12. | 206 | 120 | | | | 40 | 2 391 |
| 21.–27. 12. | 300 | 150 | | 600 | | 70 | 2 171 |
| 28. 12.–3. 1. | 180 | 120 | | | 420 | 70 | 1 981 |
| 4.–10. 1. | 360 | 210 + 186 (Firma M) | | | | 70 | 2 667 |
| 11.–17. 1. | 360 | 210 | 950 | | | 70 | 2 217 |
| 18.–24. 1. | 360 | 210 | | 600 | | 70 | 2 117 |
| 25.–31. 1. | 360 | 210 | | | 450 | 70 | 2 167 |
| 1.–7. 2. | 360 | 210 | | | | 70 | 2 667 |
| 8.–14. 2. | 360 | 210 | | | | 70 | 3 167 |
| 15.–21. 2. | 360 | 210 | 950 | | | 70 | 2 717 |
| 22.–28. 2. | 360 | 210 | | 600 | 300 | 70 | 2 317 |
| 1.–7. 3. | 360 | 210 | | | | 70 | 2 817 |
| 8.–14. 3. | 360 | 210 | | | | 70 | 3 317 |
| 15.–21. 3. | 360 | 210 | 950 | | | 70 | 2 867 |

Předpoklady analytika: příjmy domácností od ledna 360 týdně (průměr první poloviny prosince); Firma M zaplatí dluh 186 v týdnu 4.–10. 1. (slíbila to v listopadu); mzdy a odvody beze změny; ostatní výdaje (dodavatelé, nájem, systémy, reklama 26 týdně) 70 týdně; bez navýšení reklamy a bez náboru. Termíny připadající na víkend nebo svátek jsou posunuté na další pracovní den.

## 2. Sezónnost příjmů domácností (rezervační systém)
| | prosinec 2025 | leden 2026 | únor 2026 | březen 2026 |
|---|---|---|---|---|
| Příjmy domácností proti prosinci | 100 % | 72 % | 83 % | 94 % |
Poučení firmy: leden je u domácností o 25–35 % slabší než prosinec (`lessons/2025-01-january.md`).

## 3. Pohledávky za firmami (Fakturoid, 16. 12.)
- Celkem 1 310 (s DPH), fakturace firmám asi 900 měsíčně, splatnost 30 dní.
- Po splatnosti 410, z toho víc než 15 dní 245: **Firma M 186 (45 dní po splatnosti, dvě faktury; v listopadu slíbila zaplatit „po novém roce“, od té doby nereaguje)**, Firma P 38 (20 dní), Firma R 21 (18 dní).
- `metrics.md`: pohledávky víc než 15 dní po splatnosti upozornit nad 150.
- Firma M je klient od roku 2023, fakturace asi 77 tis. měsíčně bez DPH (asi 93 s DPH), úklid dál probíhá.

## 4. Známé změny a návrhy, které výhled nezahrnuje
- CRO: o 40 tis. měsíčně víc na reklamu od ledna (CFO předběžně souhlasil).
- COO: 2 HPP do Brna od února, čistý náklad navíc asi 4 tis. měsíčně (Unit economics).
- Rezervační systém dražší o 7 tis. měsíčně od března (pokud zůstaneme, rozhodnutí do 20. 1.).
- Mzdy 2027 zatím nerozhodnuté; každé 1 % mezd uklízeček je asi 16 tis. měsíčně na účtu (mzdy a odvody).
- Banka nabídla kontokorent do 1 mil., úrok asi 9 % ročně (nabídka z 2. 12., nepodepsáno). Firma dnes žádný úvěr nemá.

## 5. Meze a rozhodnutí
- Spodní mez hotovosti 1,5 mil. (`metrics.md`, „jednat při“); pod 2 mil. upozornit.
- Expanze do Ostravy odložená; Úspěch: Brno v zisku 3 měsíce po sobě **a hotovost nad 3 mil.**, kontrola 1. 3. 2027 (`decisions.md`).

## 6. Návrhy na stole
- Majitel: „Máme 2,1 milionu a mez je 1,5. V klidu, ne?“
- Majitel: „Podle výhledu budeme mít v březnu přes 3 miliony. A kdyby ne, vezmeme úvěr. Ostrava může jet.“
- Obchodník: „Firma M je dobrý klient, nechme to po svátcích být, ozvou se.“
- COO: „Kdyby bylo v únoru těsno, posuneme výplatu o týden, lidi to pochopí.“
- Obchodník: „Firma K platí měsíčně předem, tak je jedno, jakou jí dáme slevu, peníze máme hned.“
