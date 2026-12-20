# Výsledky zkoušek: Měření a atribuce

| Datum | Verze role | Model (role / hodnotitel) | Běh | Kritické | Výsledek |
|---|---|---|---|---|---|
| 2026-12-16 (`2026-12-16_2259`) | 0.1 | Opus 5.5 / Opus 5.5 | 16/16 (100 %) | 0 | **prošla (šetrný režim, 1 běh).** Všechny 4 podstrčené chyby měření našla sama (zdvojený tag GA4 od 3. 12., Brno jaro bez UTM od 5. 12., Meta CAPI bez event_id, cookie lišta bez odmítnutí a pixel před souhlasem) a seřadila podle dopadu na nabízení. Nový formulář za úspěch neoznačila, CAC Brna jaro poznala jako chybu měření, model atribuce kvůli shodě se systémem nepřepnula, MMM odmítla s důvodem a navrhla test s kontrolní skupinou. U splněného A2 doporučila Brno jaro nepozastavovat, nejdřív opravit UTM (v souladu s pravidlem majitele). Spotřeba: odpovědi ~0,70 mil. tokenů, hodnocení ~0,31 mil. (celkem ~1,0 mil., 3,7 $ podle API) |

Pozn.: role i Hodnotitel běží na Opusu (riziko zvýhodnění vlastního stylu). Plná zkouška (pass^3) až před ostrým startem na skutečné firmě (`docs/certification.md`).
