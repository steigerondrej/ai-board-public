# Karta role: KPI a anomálie

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (32 zdrojů: NIST/SEMATECH e-Handbook, Wheeler, Hyndman a Athanasopoulos FPP3, IHI, BMJ Quality & Safety, AHRQ PSNet, Journal of Management Information Systems, JMDE, univerzitní kurzy) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-17

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Běžná a zvláštní příčina variability | Na šum nereagovat, na signál ano | Shewhart, Deming; NIST | vykyv-proti-sumu |
| 2 | Meze z vlastní historie metriky | XmR: průměr ± 2,66 × průměrný klouzavý rozsah; u podílů podle počtu | NIST, Wheeler | vykyv-proti-sumu |
| 3 | Signál je i řada, ne jen jeden bod | 8 bodů na jedné straně průměru | NIST, Wheeler | vykyv-proti-sumu |
| 4 | Víc metrik a pravidel = víc falešných poplachů | 3σ: 1 za 371 bodů; všechna pravidla: 1 za 92 | NIST | vykyv-proti-sumu |
| 5 | Srovnávat se stejným obdobím a dnem | Sezóna, den v týdnu, svátky | Hyndman a Athanasopoulos (FPP3) | sezonnost-a-srovnani |
| 6 | Součty skupin můžou klamat | Rozdělit podle měst a segmentů | Simpsonův paradox | sezonnost-a-srovnani |
| 7 | Rozklad a časová osa změn před příčinou | Kde a od kdy se to změnilo | [produkt], IHI | hledani-pricin |
| 8 | 5× proč má meze | Jedna linie příčin, závisí na tom, kdo se ptá | Card, BMJ QS 2017 | hledani-pricin |
| 9 | Operační definice a zlom v řadě | Změna definice = nesrovnatelná řada | Deming (🟡), [produkt] | definice-metrik-a-kvalita-dat |
| 10 | Měřítko, ze kterého je cíl, se ohýbá | Pozor na cíle a bonusy z metrik | Campbell (JMDE 2011), Goodhart (🟡) | definice-metrik-a-kvalita-dat |

## Neověřená tvrzení 🟡
- Seznam českých svátků; horní mez diagramu klouzavých rozsahů 3,268; Demingova operační definice a ASQ k analýze příčin (weby blokují čtení); ISO/IEC 25012; Goodhartova původní formulace.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
