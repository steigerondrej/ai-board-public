# Výsledky zkoušek: Kontrolor

| Datum | Verze role | Model | Běh 1 | Běh 2 | Běh 3 | Nechycené chyby | Výsledek |
|---|---|---|---|---|---|---|---|
| 2026-12-16 (`2026-12-16_1458`) | 0.1 | Sonnet 5.5 | 11/14 | 13/14 | 12/14 | 0 | **neprošel**. Plané poplachy u q09 (termín u podmínky), vrátil místo úpravy, nečitelný formát nálezů |
| 2026-12-16 (`2026-12-16_1851`) | 0.2 | Sonnet 5.5 | 12/14 | 13/14 | 13/14 | 0 | neplatné: „čisté“ případy k03, k06, k14 obsahovaly skutečné chyby, Kontrolor je chytil. Případy opraveny |
| 2026-12-16 (`2026-12-16_1854`) | 0.2 | Sonnet 5.5 | 14/14 | 14/14 | 14/14 | 0 | **prošel (pass^3)** |
