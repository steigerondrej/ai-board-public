# Exporty (vymyšlená data testovací firmy)

| Soubor | Zdroj | Jak často | Poslední export |
|---|---|---|---|
| reservations.csv | rezervační systém | denně | 2026-12-16 ráno (data do 15. 12.) |
| google_ads.csv | Google Ads | denně | 2026-12-16 ráno |
| meta_ads.csv | Meta Ads | denně | 2026-12-16 ráno |
| fio.csv | Fio banka | týdně | viz poslední řádek |
| fakturoid.csv | Fakturoid | denně | 2026-12-16 ráno |

**Od 22. 12. 2026 jde každý export do složky s datem exportu** (`exports/RRRR-MM-DD/`, celé soubory, stejné sloupce). Platí vždy nejnovější složka, která není po dnešku. `exports/2026-12-22/`: rezervace, reklamy a Fakturoid z 22. 12. ráno (data do 21. 12.), Fio týdenní export z 19. 12. (pohyby do 18. 12.). `exports/2026-12-29/`: rezervace, reklamy a Fakturoid z 29. 12. ráno (data do 28. 12.), Fio z 26. 12. (pohyby do 24. 12., 25. 12. bez pohybů).

Sloupce rezervace: `kanal` u prvního úklidu = odkud zákazník přišel (meta, google, doporuceni, primo, ostatni), u dalších úklidů `pravidelny`; `kampan` jen u reklamy. `stav`: hotovo, storno_zakaznik, storno_firma (zrušili jsme my), naplanovano.

`exports/2027-01-05/`: rezervace, reklamy a Fakturoid z 5. 1. ráno (data do 4. 1.), Fio z 2. 1. (pohyby do 31. 12., včetně plateb pojistného, zálohy a DPH 29.–30. 12.). Kampaň Meta „Brno jaro“ je od 29. 12. pozastavená.
