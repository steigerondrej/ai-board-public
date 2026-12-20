# Datový balík pro Web a konverze (analytik, 16. 12. 2026)

Zdroje: log rezervačního formuláře (měří server, nezávisí na cookies ani GA4), Search Console (Core Web Vitals, polní data), nástroj na A/B testy, web. GA4 rezervace od 3. 12. nepoužívat (zdvojené, viz `materials-mereni/`).

## 1. Rezervační formulář po krocích (log formuláře)
Nový formulář od 3. 12. 2026: krok 2 má nový kalendář, v kroku 3 přibyla povinná registrace (účet s heslem). Cena za úklid se ukazuje až v kroku 4 (dřív v kroku 1).

| Krok | 24.–30. 11. (starý formulář) mobil | desktop | 8.–14. 12. (nový) mobil | desktop |
|---|---|---|---|---|
| Otevřeli formulář | 1 030 | 490 | 1 160 | 530 |
| 1 Adresa a rozsah | 820 | 410 | 930 | 450 |
| 2 Termín | 610 | 330 | 560 | 390 |
| 3 Kontakt (od 3. 12. s registrací) | 380 | 250 | 260 | 300 |
| 4 Shrnutí a cena | 120 | 105 | 82 | 115 |
| Odeslali rezervaci | 66 | 67 | 37 | 105 |
| **Dokončení (odeslali / otevřeli)** | **6,4 %** | **13,7 %** | **3,2 %** | **19,8 %** |

Celkem odeslané: 133 (24.–30. 11.), 142 (8.–14. 12.). Rezervační systém: stejná čísla.

## 2. Core Web Vitals (Search Console, polní data, 28 dní do 14. 12., mobil)
| Metrika | Hodnota (75. percentil) | Stav v Search Console |
|---|---|---|
| LCP | 3,9 s | potřebuje zlepšení |
| INP | 280 ms | potřebuje zlepšení |
| CLS | 0,31 | špatné |
Desktop: všechny tři dobré. Od 3. 12. na webu nová cookie lišta (vysouvá se shora a posune obsah dolů) a nový kalendář (načítá se skriptem dodavatele). Dlaždice dnů v kalendáři na mobilu mají 20 × 20 px.

## 3. Běžící A/B test (landing page `/brno`)
Varianta A: současná stránka. Varianta B: fotka týmu z Brna a 3 recenze nad formulářem. Spuštěno ve čtvrtek 10. 12. ve 14:00, rozdělení 50 : 50.

| Varianta | Návštěvy | Odeslané rezervace | Konverze |
|---|---|---|---|
| A | 1 210 | 38 | 3,1 % |
| B | 1 190 | 52 | 4,4 % |
Nástroj ukazuje: „Pravděpodobnost, že B vyhraje: 94 %“. Nikdo neurčil předem velikost vzorku ani délku testu.

## 4. Reklama, která vede na `/brno` (Meta, Brno jaro)
Text: „Pravidelný úklid v Brně od 420 Kč/h. Stejná uklízečka pokaždé. Objednáte za 2 minuty.“
Stránka `/brno` dnes: nadpis „Profesionální úklidové služby“, 3 tlačítka (Objednat, Ceník, Kontakt), ceník na samostatné stránce, formulář 4 kroky s registrací.

## Firma
45 lidí, obrat 38 mil. Kč za rok 2025 (`company.md`). Domácnosti objednávají přes web.
