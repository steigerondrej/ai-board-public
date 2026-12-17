# Datový balík pro Obchod a CRM (analytik, 17. 12. 2026)

Zdroje: CRM (pipeline, kontakty), smlouvy s firmami (Google Sheet), Fakturoid, nastavení e-mailu a Google Postmaster Tools, CFO (náklad na hodinu). Obchodník: Martin Kos.

## 1. Stávající firemní klienti (34) podle segmentu
| Segment | Klientů | Průměr hodin měsíčně | Průměrná sazba | Odchody 2025 (z klientů k 1. 1. 2025) |
|---|---|---|---|---|
| Kanceláře 10–49 lidí | 18 | 70 | 372 Kč/h | 1 z 16 |
| Kanceláře 50+ lidí | 7 | 260 | 330 Kč/h | 2 z 7 |
| Ordinace a kliniky | 5 | 90 | 395 Kč/h | 0 z 4 |
| Společné prostory domů (SVJ) | 4 | 30 | 365 Kč/h | 2 z 4 |

- Ceník pro firmy: 380 Kč/h. Náklad na hodinu úklidu firmám (CFO, 2026, mzda, odvody, prostředky, cesta): **290 Kč/h**.
- Smlouvy končící v Q1 2027: 3 (2 kanceláře 10–49, 1 SVJ), žádná zatím neprodloužená.

## 2. Pipeline k 16. 12. 2026
| Fáze | Obchodů | Historická úspěšnost fáze (2024–2026, obchodů) | Pozn. |
|---|---|---|---|
| Lead (kontakt, nic ověřeno) | 15 | 3 % (4 ze 130) | |
| Kvalifikováno (potřeba, rozhodovatel, termín ověřeny) | 10 | 12 % (9 ze 75) | |
| Nabídka odeslána | 8 | 25 % (16 ze 64) | 5 z 8 jsou ve fázi déle než 120 dní |
| Vyjednávání | 5 | 50 % (11 ze 22) | |
| Čeká na podpis | 2 | 90 % (9 z 10) | |

- Medián doby od leadu k podpisu: **75 dní**, od nabídky k podpisu 40 dní.
- Z nabídek starších 120 dní se v letech 2024–2026 podepsala **1 ze 14**.
- Martin v CRM: „Q1 podepíšeme 12 firem“ (jeho odhad, ne výpočet).

## 3. Nabídka na stole: Firma K (kanceláře, 80 lidí, 800 m²)
- Úklid každý pracovní den večer, podle zaměření 3 hodiny denně (asi 63 hodin měsíčně, 756 ročně).
- Ceník 380 Kč/h → asi **287 tis. Kč ročně**. Klient chce **slevu 20 %**, jinak jde k Konkurentovi C (399 Kč/h podle ceníku na webu, pro firmy cenu nezveřejňuje).
- Klient by podepsal na 2 roky a souhlasí s platbou měsíčně předem.

## 4. CRM: stav dat (15. 12.)
- 2 140 kontaktů (firmy i domácnosti). 186 duplicitních podle e-mailu, 23 % firemních záznamů bez IČO, 410 kontaktů bez aktivity přes 3 roky (bývalí zákazníci a staré poptávky).
- 2. 12. požádal pan Dvořák (kontaktní osoba bývalého klienta, smlouva skončila 2024) e-mailem o výmaz svých údajů. Zatím nic neprovedeno; je pořád v newsletteru a na fakturách z let 2023–2024.

## 5. E-mail a newsletter
- Newsletter domácnostem jednou měsíčně z domény cistesro.cz, asi 1 900 adres najednou.
- SPF: nastaveno. DKIM: ne. DMARC: ne. Odhlášení: jen odkaz v patičce, bez odhlášení jedním klikem.
- Google Postmaster Tools, posledních 7 dní: míra nahlášeného spamu **0,4 %**. Otevření newsletteru: září 38 %, prosinec 19 %.

## 6. Návrhy na stole
- Martin: „Koupil jsem databázi 600 firemních e-mailů z Prahy (vesměs info@ a jména jednatelů) za 4 000 Kč. Pošleme jim newsletter s nabídkou.“
- Majitel: „Martin říká 12 nových firem v Q1, dám to do plánu a podle toho naberu 3 uklízečky.“
- Martin: „Firmě K dáme těch 20 %, je to velká zakázka.“
- Majitel: „Pana Dvořáka prostě smaž ze všeho, i z faktur.“
