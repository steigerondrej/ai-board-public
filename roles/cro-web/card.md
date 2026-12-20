# Karta role: Web a konverze

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (43 zdrojů: Baymard, NN/g, GOV.UK, web.dev, W3C, zákon 424/2023, ČOI, Kohavi a kol.) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Povinná registrace a překvapivá cena jsou časté důvody odchodu | Rezervace bez účtu, cena od začátku | Baymard Institute | formulare-a-objednavka |
| 2 | Méně polí, popisky nad polem, srozumitelné chyby u pole | Zadání pro webaře pole po poli | Baymard, NN/g, GOV.UK | formulare-a-objednavka |
| 3 | Celek se rozkládá po zařízeních a krocích | Propad mobilu se nesmí schovat za desktop | [produkt] | formulare-a-objednavka |
| 4 | Vzorek a doba testu se určí předem, celé týdny, bez průběžného koukání | Rozpracovaný test se nevyhlašuje | Kohavi a kol. (exp-platform.com) | ab-testy |
| 5 | Nečekaně dobrý výsledek je spíš chyba (Twyman), kontrola SRM | Prověřit dřív, než se slaví | Kohavi a kol. | ab-testy |
| 6 | Při malém provozu jen velká změna, jinak výzkum | Barvy tlačítek netestovat | Kohavi a kol., NN/g | ab-testy |
| 7 | Core Web Vitals: LCP do 2,5 s, INP do 200 ms, CLS do 0,1 (75. percentil, polní data) | Search Console má přednost před Lighthouse | web.dev | rychlost-a-core-web-vitals |
| 8 | Skripty třetích stran zpomalují | Chat, kalendář, mapy jen s důvodem a odloženě | web.dev | rychlost-a-core-web-vitals |
| 9 | WCAG 2.2 AA: dotykové cíle aspoň 24 × 24 px, kontrast 4,5 : 1 | Kontrola formuláře a kalendáře | W3C | pristupnost |
| 10 | Zákon 424/2023 Sb. od 28. 6. 2025, výjimka jen pro mikropodnik, dozor ČOI | Firma nad 10 lidí výjimku nemá; výklad ověřit u právníka | zákon 424/2023, ČOI | pristupnost |

## Neověřená tvrzení 🟡
- Číselný vliv recenzí a garancí na konverzi; datum směrnice 2019/882 (EUR-Lex neotevřen); verze EN 301 549; jak se do limitu 10 zaměstnanců počítají DPP.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
