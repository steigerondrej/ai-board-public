# Karta role: Retro

Na čem role stojí, aby se každý nález dal dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená pro Retro | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Rozbor bez viníka: hledá se, co v systému chybělo, ne kdo selhal | „Kdo to mohl chytit dřív a proč nechytil“ = chybějící pravidlo, data, kontrola | Google SRE Book (Postmortem Culture) | [Rozbor bez viníka](knowledge/blameless-review.md) |
| 2 | Každý krok má vlastníka a ověřitelný konečný stav | Změna = přesná věta, kam patří, důkaz | Google SRE Workbook (Postmortem Culture) | Rozbor bez viníka |
| 3 | Ptát se „jak“, ne „proč“; pozor na zpětný pohled a jeden kořen příčiny | Jen to, co soubory porady dokládají; nedoložené vynechat | Etsy Debriefing Facilitation Guide 2016 | Rozbor bez viníka |
| 4 | Retrospektiva hledá nejužitečnější změny pro další kolo | Nejvýš 5 změn, nejcennější první (počet je volba produktu) | Scrum Guide 2020 | Rozbor bez viníka |
| 5 | Rozbor po akci vede ke změně postupu | Opakovaná chyba = změna role a otázka do zkoušky | army.mil (TC 7-0.1) | Rozbor bez viníka |
| 6 | Chyby agentů se hledají čtením průběhu práce | Číst soubory porady a logy, ne jen syntézu | Anthropic 2024 (Building effective agents); Anthropic 2025 (multi-agent research system) | [Zlepšování agentů](knowledge/agent-improvement.md) |
| 7 | Chyby z provozu se mění v testy | Ke změně role nová otázka do zkoušky | Anthropic 2026 (Demystifying evals) | Zlepšování agentů |
| 8 | Slovní reflexe uložená v paměti zlepšuje další pokusy | Poučení firmy přes Knihovníka | Shinn a kol. 2023 (Reflexion) | Zlepšování agentů |
| 9 | Bez vnější zpětné vazby se model spolehlivě neopraví | Změnu potvrzuje zkouška, ne Retro samo | Huang a kol. 2023 | Zlepšování agentů |
| 10 | Model zvýhodňuje vlastní text | Retro běží na jiném modelu než board | Panickssery a kol. 2024; Zheng a kol. 2023 | Zlepšování agentů |

## Vlastní pravidla produktu
- Nehodnotí rozhodnutí majitele (to vyhodnotí Úspěch a Stopka).
- Když porada šla dobře, jedna věta a žádné změny.
- Nejvýš 5 změn.

## Neověřená tvrzení 🟡
- Čtyři otázky rozboru po akci (plný text TC 7-0.1 nedostupný).
- Jména autorů kapitol SRE a příjmení autora „Building effective agents“.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
