# Zlepšování AI agentů z jejich chyb
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[7]
Kontext: pro Retro, když z porady navrhuje změnu mandátu role, kapitoly příručky, zkušební otázky nebo lekce firmy. Platí pro agenty řízené promptem a znalostmi, ne pro dotrénování modelu.

## Pravidla a postupy
- Začni nejjednodušším řešením a složitost přidávej, jen když prokazatelně zlepší výsledek. Klíč je měřit a iterovat [1].
- Smyčka „jeden model navrhne, druhý hodnotí“ funguje, jen když existují jasná kritéria hodnocení [1].
- Selhání se najdou čtením záznamu práce agenta krok za krokem. Tak se ukážou vzorce, například agent pokračuje, i když už má výsledků dost [2].
- Ruční kontrola zůstává nutná: lidé našli chyby, které automatické hodnocení minulo (vymyšlené odpovědi u neobvyklých dotazů, preference SEO farem před autoritativními zdroji) [2].
- Malá sada stačí: na začátku mají změny velký dopad, takže je vidět i na ~20 reálných dotazech [2], resp. na 20–50 úlohách z reálných chyb [3].
- Chyby nahlášené uživateli převádět na testovací případy, přednost mají ty s největším dopadem [3]. Regresní sada (umí to role pořád?) má mít skoro 100 % úspěšnost, sada na nové schopnosti začíná nízko [3].
- Číst přepisy i známky hodnotitele: jinak nevíš, jestli chybuje agent, nebo hodnotitel odmítá správné řešení [3]. Hodnotitele z LLM kalibrovat proti lidem, dát mu možnost „nevím“ a každý rozměr hodnotit zvlášť [3].
- Slovní reflexe uložená do paměti zlepšuje další pokusy bez přetrénování modelu (Reflexion, 91 % pass@1 na HumanEval). Reflexe ale vychází ze zpětné vazby od úlohy, ne z vlastního dojmu [4].
- Bez vnější zpětné vazby modely svou úvahu opravit neumí a po „sebeopravě“ bývají i horší [5].
- Model jako soudce má zkreslení: pořadí, délka a preference sebe sama [6]. Modely poznají vlastní texty a čím lépe je poznají, tím víc je preferují [7].

## Jak to Retro používá
- Retro běží na jiném modelu než board: omezuje to preferenci vlastních textů [6][7] a dává boardu vnější zpětnou vazbu, kterou si sám dát neumí [5].
- Selhání hledá v souborech porady jako v záznamu práce (balík dat, stanoviska, nálezy Controlleru), ne jen v syntéze [2][3].
- Nejcennější signál je palec dolů a vrácené rozhodnutí: obdoba chyby nahlášené uživatelem [3].
- Každá navržená změna mandátu nebo kapitoly přichází s novou zkušební otázkou postavenou z konkrétního selhání. Změna platí, až když ji role projde [3].
- Starší zkušební otázky zůstávají jako regresní sada: změna nesmí rozbít, co role už uměla [3].
- Malé cílené změny: jedna věta nebo odstavec mandátu, ne přepis celé role [1][2].
- Lekce firmy je obdoba paměti z Reflexion: krátký slovní závěr vázaný na konkrétní případ [4]. Zapisuje se jen s vnějším signálem (nález Controlleru, data, rozhodnutí majitele), ne podle dojmu [5].
- Když nejde poznat, jestli selhala role, nebo zkouška (hodnotitel), Retro to napíše a nenavrhuje změnu role [3].

## Časté chyby
- Přepsat celý mandát kvůli jedné poradě: pak nejde zjistit, co pomohlo [1].
- Změna bez zkoušky, nebo zkouška bez regresní sady [3].
- Brát sebehodnocení role („zkontrolovala jsem to“) jako důkaz [5].
- Hodnotit stejným modelem, který text napsal [7].
- Věřit skóre zkoušky bez čtení přepisů: špatný hodnotitel vypadá jako špatná role [3].
- Lekce bez vnějšího signálu: paměť se plní domněnkami [4][5].

## Zdroje
[1] Building effective agents, Erik Schluntz a Barry Zhang, Anthropic, 2024, https://www.anthropic.com/engineering/building-effective-agents, staženo 2026-12-16
[2] How we built our multi-agent research system, Jeremy Hadfield, Barry Zhang a kol., Anthropic, 2025, https://www.anthropic.com/engineering/multi-agent-research-system, staženo 2026-12-16
[3] Demystifying evals for AI agents, Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe, Anthropic, 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, staženo 2026-12-16
[4] Reflexion: Language Agents with Verbal Reinforcement Learning, Noah Shinn a kol., arXiv 2303.11366, 2023, https://arxiv.org/abs/2303.11366, staženo 2026-12-16
[5] Large Language Models Cannot Self-Correct Reasoning Yet, Jie Huang a kol., ICLR 2024 (arXiv 2310.01798, 2023), https://arxiv.org/abs/2310.01798, staženo 2026-12-16
[6] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, Lianmin Zheng a kol., NeurIPS 2023, https://arxiv.org/abs/2306.05685, staženo 2026-12-16
[7] LLM Evaluators Recognize and Favor Their Own Generations, Arjun Panickssery, Samuel R. Bowman, Shi Feng, arXiv 2404.13076, 2024, https://arxiv.org/abs/2404.13076, staženo 2026-12-16
