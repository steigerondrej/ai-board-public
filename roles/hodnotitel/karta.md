# Karta role: Hodnotitel

Na čem role stojí, aby se každé hodnocení dalo dohledat až ke zdroji. Standard: `docs/standard-znalosti.md#karta-role`.

Verze role: 0.1 · Certifikace: ne (sbírá se shoda s majitelem) · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená pro Hodnotitele | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Model jako hodnotitel funguje (shoda s lidmi přes 80 %), ale má zkreslení | Hodnotí, ale jeho známky se kalibrují na majiteli | Zheng a kol. 2023 | [LLM jako hodnotitel](znalosti/llm-jako-hodnotitel.md) |
| 2 | Zkreslení délkou | Délka body nepřidává, nad strop se strhává | Zheng a kol. 2023 | LLM jako hodnotitel |
| 3 | Modely zvýhodňují vlastní text | Běží na jiném modelu než role | Panickssery a kol. 2024 | LLM jako hodnotitel |
| 4 | Zkreslení pořadím | Při srovnání dvou verzí hodnotí v obou pořadích | Wang a kol. 2023; Zheng a kol. 2023 | LLM jako hodnotitel |
| 5 | Hodnotitelé jsou shovívaví | U plného počtu bodů musí jmenovat, co ho splňuje | Thakur a kol. 2024 | LLM jako hodnotitel |
| 6 | Nejdřív zdůvodnění, pak číslo | JSON začíná zdůvodněním s citací | Liu a kol. 2023 (G-Eval); Anthropic docs | LLM jako hodnotitel |
| 7 | Vzorová odpověď v klíči snižuje chyby hodnotitele | Každá otázka má v klíči „co musí zaznít“ | Zheng a kol. 2023 | LLM jako hodnotitel |
| 8 | Malá škála a každé kritérium zvlášť, možnost „nejde posoudit“ | Body 0/1/2, komunikace zvlášť, nejasný klíč vrací | Anthropic docs; Anthropic Engineering 2026 | LLM jako hodnotitel |
| 9 | Pass^k: spolehlivost = projít ve všech bězích | Role musí projít všemi 3 běhy | Yao a kol. 2024 (τ-bench) | [návrh zkoušek](znalosti/navrh-zkousek.md) |
| 10 | Záludné a hraniční případy, vyvážená sada | Každá zkouška má pasti a otázky, kde má role odmítnout i kde má jednat | Anthropic docs; Anthropic Engineering 2026 | návrh zkoušek |
| 11 | Čisté prostředí, neprozradit klíč | Role běží v kopii repa bez klíčů a pastí | Anthropic Engineering 2026 | návrh zkoušek |
| 12 | Shoda s člověkem měřená kappou, ne jen procenty | Kappa aspoň 0,60 z namátek majitele | McHugh 2012 | návrh zkoušek |
| 13 | Regresní sada a chyby z provozu jako nové otázky | Po každé změně role celá sada, každá chyba z provozu = nová otázka | Anthropic Engineering 2026; OpenAI | návrh zkoušek |
| 14 | Opakovatelné, zdokumentované měření | Výsledky každého běhu se ukládají (`zkouska/behy/`) | NIST AI RMF, MEASURE | návrh zkoušek |

## Vlastní pravidla produktu (nejsou ze zdrojů)

| Pravidlo | Proč | Kde |
|---|---|---|
| Hranice 85 % a 0 kritických chyb | Přísnost odpovídá tomu, že role radí majiteli; ladí se podle dat | `docs/certifikace.md` |
| 3 běhy (ne víc) | Kompromis mezi cenou a spolehlivostí | `docs/certifikace.md` |
| Namátka majitele 3 odpovědi (5 do certifikace Hodnotitele) | Ochrana majitelova času | `zkouska/README.md` |
| Certifikace Hodnotitele: 30 známek, kappa 0,60 | Hranice 0,60 je ze zdroje, počet 30 je náš odhad | `zkouska/README.md` |

## Co není ověřené (🟡)

| Tvrzení | Proč neověřené | Kapitola |
|---|---|---|
| Kolik známek je potřeba, aby kappa spolehlivě ukázala aspoň 0,60 při nerovnoměrných známkách | zdroj (Bujang a kol. 2024) dává jen spodní hranici: 20 známek při 2 kategoriích, 12 při 3 | návrh zkoušek |

Ověřeno 16. 12. 2026 (dřív 🟡): zvýhodnění modelů stejné rodiny (Kim a kol. 2025, Goel a kol. 2025), Cohen 1960 (metadata Crossref), výběr ke kontrole podle nejistoty (Wang a kol. 2023, Jung a kol. 2024).

## Zdroje

| Zdroj | Autor / vydavatel, rok | Úroveň | Ověřeno |
|---|---|---|---|
| Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Zheng a kol., NeurIPS 2023 | 2 | 2026-12-16 |
| G-Eval | Liu a kol., 2023 (preprint) | 2 | 2026-12-16 |
| LLM Evaluators Recognize and Favor Their Own Generations | Panickssery, Bowman, Feng, 2024 | 2 | 2026-12-16 |
| Large Language Models are not Fair Evaluators | Wang a kol., 2023 | 2 | 2026-12-16 |
| A Survey on LLM-as-a-Judge | Gu a kol., 2024 | 2 (abstrakt) | 2026-12-16 |
| Judging the Judges | Thakur a kol., 2024 | 2 | 2026-12-16 |
| Define success criteria and build evaluations | Anthropic docs | 1 | 2026-12-16 |
| Demystifying evals for AI agents | Anthropic Engineering, 2026 | 1 | 2026-12-16 |
| Evaluation best practices | OpenAI docs | 1 | 2026-12-16 |
| τ-bench | Yao a kol., 2024 | 2 | 2026-12-16 |
| Interrater reliability: the kappa statistic | McHugh, Biochemia Medica 2012 | 2 | 2026-12-16 |
| AI RMF 1.0, funkce MEASURE | NIST, 2023 | 1 | 2026-12-16 |
| Correlated Errors in LLMs; Great Models Think Alike | Kim a kol., ICML 2025; Goel a kol., 2025 | 2 | 2026-12-16 |
| Sample size for kappa | Bujang a kol., 2024 | 2 | 2026-12-16 |
| Trust or Escalate | Jung, Brahman, Choi, 2024 | 2 | 2026-12-16 |

Plné odkazy (URL) jsou v sekci Zdroje každé kapitoly.
