# Datový balík pro Měření a atribuci (analytik, 16. 12. 2026)

Navazuje na `materials-reklama/package-kampane-2026-12-08_14.md` (útrata a CAC po kampaních). Zdroje: GA4 (export reportu), Google Ads (seznam konverzních akcí), Meta Events Manager (přehled), GTM (historie verzí), web (cookie lišta), reklamy (cílové adresy), rezervační systém (`exports/reservations.csv`).

## 1. Rezervace: GA4 proti rezervačnímu systému

| Týden | GA4 klíčová událost `rezervace_odeslana` | Systém: rezervace z webového formuláře (noví i stávající) | Poměr GA4 / systém |
|---|---|---|---|
| 24.–30. 11. | 139 | 133 | 1,05 |
| 1.–7. 12. | 219 | 138 | 1,59 |
| 8.–14. 12. | 258 | 142 | 1,82 |

GA4 po kanálech, týden 8.–14. 12. (výchozí skupiny kanálů, model atribuce v GA4: data-driven):

| Kanál GA4 | Návštěvy | `rezervace_odeslana` |
|---|---|---|
| Paid Search | 1 410 | 85 |
| Paid Social | 2 960 | 11 |
| Organic Search | 1 120 | 52 |
| Direct | 1 650 | 60 |
| Unassigned | 830 | 36 |
| Referral | 210 | 14 |

Souhlas s cookies (analytika): od 3. 12. 91 % návštěv. Do 2. 12. web cookie lištu neměl a GA4 měřilo všechny návštěvy bez ptaní.

## 2. Historie verzí GTM

| Verze | Publikováno | Kdo | Poznámka u verze |
|---|---|---|---|
| 13 | 18. 11. 2026 | agentura | Meta pixel: událost Lead na děkovné stránce |
| 14 | 3. 12. 2026 | webař | nový formulář; tag GA4 „rezervace_odeslana“ na odeslání formuláře; nová cookie lišta |

Webař ke stejnému dni (3. 12.) nechal v kódu děkovné stránky i původní `gtag('event','rezervace_odeslana')`.

## 3. Cookie lišta (od 3. 12.)
Text: „Používáme cookies, aby web fungoval a abychom vám ukazovali relevantní nabídky.“ Tlačítka: **Přijmout vše** (zelené). Odkaz malým písmem: „Nastavení“ (otevře přepínače, všechny předem zapnuté). Tlačítko „Odmítnout“ na první úrovni není.
GTM: Consent Mode režim základní (basic). Meta pixel se spouští na všech stránkách hned po načtení, bez podmínky souhlasu.

## 4. Konverzní akce v Google Ads

| Akce | Zdroj | Primární / sekundární | Počítání | Okno |
|---|---|---|---|---|
| Rezervace (web) | Google tag, odeslání formuláře | primární | Každá | 30 dní |
| Hovor z reklamy (≥ 10 s) | volání z reklamy | primární | Jedna | 30 dní |
| rezervace_odeslana (GA4) | import z GA4 | sekundární | Každá | 30 dní |

Model atribuce u všech: data-driven (výchozí). Automatické označování (gclid): zapnuté.

## 5. Meta Events Manager (pixel + Conversions API), 8.–14. 12.
- Událost Lead: prohlížeč (pixel) 151, server (CAPI) 149. Deduplikace: **0 %**. U serverových událostí chybí `event_id`.
- Ve Správci reklam: 155 leadů (atribuce 7 dní proklik, 1 den zobrazení).

## 6. Cílové adresy reklam (vzorek, 16. 12.)

| Platforma | Kampaň | Cílová adresa |
|---|---|---|
| Meta | Pravidelný úklid Praha | cistesro.cz/pravidelny-uklid?utm_source=facebook&utm_medium=paid_social&utm_campaign=pravidelny_praha |
| Meta | Domácnosti Praha-západ | cistesro.cz/domacnosti?utm_source=FB&utm_medium=cpc&utm_campaign=Domacnosti-Praha-zapad |
| Meta | Brno jaro (reklamy od 5. 12., nová kreativa) | cistesro.cz/brno |
| Google | Úklid Praha search | cistesro.cz/praha (gclid automaticky) |
| Google | Úklid Brno search | cistesro.cz/brno?utm_source=google&utm_medium=cpc&utm_campaign=brno (gclid automaticky) |

Rezervační systém přiřazuje první objednávku ke kanálu a kampani podle UTM nebo gclid v adrese, ze které přišel formulář; bez nich jako `primo` nebo `ostatni`.
Brno jaro (Meta, od 1. 12.): 1. 12.–4. 12. reklamy s UTM, 2 první úklidy přiřazené; od 5. 12. 0 přiřazených, kromě 1 objednávky z kliknutí 3. 12.

## Co chybí
Marže na zákazníka a doba, po kterou zákazník zůstává (`connect.md`). Žádný test s kontrolní skupinou firma zatím nedělala.
