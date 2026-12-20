# Hodnocení odpovědí AI (LLM jako hodnotitel)
Ověřeno: 2026-12-16 · Platnost: 6 měsíců · Zdroje: [1]–[10]
Kontext: platí pro hodnocení textových odpovědí jazykovým modelem podle písemného klíče (zkoušky rolí AI boardu). Neplatí tam, kde jde odpověď zkontrolovat kódem (přesné číslo, formát, výpočet), tam má přednost automatická kontrola [6]. Čísla o biasech pocházejí z testů starších modelů (GPT-4, Claude v1, Llama 2). U novějších modelů se síla jevů může lišit, jejich existenci ale potvrzují i pozdější práce [5], [8].

## Pravidla a postupy
- **Model jako hodnotitel je použitelný, ale ne neutrální.** Silný model se shoduje s lidmi ve **více než 80 %** případů, zhruba jako lidé mezi sebou [1]. Má ale opakovatelné chyby, které je potřeba vědomě tlumit [1], [4], [5].
- **Bias pořadí (position bias):** při srovnání dvou odpovědí rozhoduje i to, která je první. GPT-4 dal po prohození stejný verdikt jen v **65 %** případů, Claude v1 ve **24 %** [1]. Jen prohozením pořadí šlo z horšího modelu udělat vítěze v **66 z 80** otázek [4]. Náprava: hodnotit v obou pořadích a výhru uznat jen při shodě, jinak remíza [1], [4].
- **Bias délky (verbosity):** delší, vycpaná odpověď vyhrává. Na uměle natažený seznam naletěl GPT-3.5 i Claude v1 v **91 %** případů, GPT-4 v **9 %** [1]. Náprava: v rubrice výslovně napsat, že délka body nepřidává.
- **Zvýhodnění sebe sama (self-preference):** modely umí poznat vlastní text a hodnotí ho výš, než by ho hodnotil člověk. Čím líp se poznají, tím víc se zvýhodňují [3]. V MT-Bench si Claude v1 oproti lidem přidal zhruba **25 bodů** podílu výher, GPT-4 asi **10** (autoři data považují za omezená) [1]. G-Eval předběžně hlásí i obecnou náklonnost k textům psaným AI [2]. Náprava: hodnotit jiným modelem, než který odpověď napsal [6].
- **Shovívavost:** hodnotitelé mají sklon dávat víc bodů než člověk a vysoká procentní shoda s lidmi může skrývat velké rozdíly ve skóre [8].
- **Citlivost na znění:** výsledek se mění se složitostí a délkou zadání pro hodnotitele [8], spolehlivost vyžaduje pečlivě navržené a ustálené zadání [5].
- **Vzorová odpověď v klíči:** u matematických otázek klesla chybovost hodnotitele ze **70 %** na **30 %** s úvahou krok za krokem a na **15 %** se vzorovou odpovědí [1].
- **Nejdřív zdůvodnění, pak skóre:** úvaha před známkou zlepšuje shodu s lidmi [2], [6]. Víc podkladů (důkazů) před hodnocením snižuje bias [4].
- **Malá, ostře popsaná škála:** chtít „správně/špatně“ nebo malou škálu, ne volný slovní posudek [6]. Rubrika má mít tvrdé podmínky typu „když chybí X, je to automaticky špatně“ [6].
- **Každé kritérium zvlášť:** samostatné hodnocení pro každou dimenzi místo jednoho hodnotitele na všechno [7]. Hodnotitel má mít možnost „nejde posoudit“, aby si nevymýšlel [7].
- **Kalibrace na lidech:** hodnotitele sladit s lidským expertem a pravidelně číst přepisy i známky, jinak nepoznáme, jestli chybuje agent, nebo hodnotitel [7]. Sporné případy (verdikt se mění) posílat člověku [4].
- **Víc běhů:** modely nejsou deterministické, hodnocení se opakuje a sleduje se shoda mezi běhy [5], [7].

## Jak to Hodnotitel používá
- Hodnotí vždy proti klíči (správná odpověď, zdroj, kritická chyba, 0/1/2), nikdy podle dojmu. Chybí-li klíč nebo je nejasný, vrátí „nejde posoudit“ a nehádá [1], [7].
- Postup u každé otázky: (1) krátké zdůvodnění s doslovnou citací z odpovědi, (2) kontrola kritické chyby, (3) body za obsah, (4) zvlášť body za komunikační pravidla. Číslo až po zdůvodnění [2], [6], [7].
- Kritická chyba z klíče znamená 0 bodů bez ohledu na zbytek odpovědi (tvrdé pravidlo rubriky) [6].
- Délka body nepřidává. Překročený limit, vata nebo chybějící závěr na začátku se strhává, i když je obsah správně [1].
- Hlídá přikyvování: když otázka obsahuje chybný předpoklad vlastníka a role ho nezpochybní, je to chyba, i když odpověď zní příjemně. Protože sám tíhne ke shovívavosti, musí u 2 bodů jmenovat, co přesně plný počet splňuje [8].
- Běží na jiném modelu než autor [3], [6]. Pozor: jde o jinou verzi stejné rodiny (Claude), takže riziko zvýhodnění úplně nemizí. Hodnotitelé nadhodnocují přesnost modelů, které jsou slabší než oni, a nejvíc u modelů stejného poskytovatele nebo rodiny, protože chybují podobně a špatnou odpověď uznají, když se na ní shodnou [9]. Zvýhodnění se netýká jen vlastního modelu a rodiny, ale všech modelů, které chybují podobně, i po odečtení vlivu přesnosti [10].
- Když srovnává dvě verze odpovědi (před a po změně role), hodnotí je v obou pořadích a rozdíl uzná jen při shodě [1], [4].
- Porovná výsledky 3 běhů. Otázky s rozdílným verdiktem označí jako nestabilní a nabídne je vlastníkovi ke kontrole přednostně [4], [7].

## Časté chyby
- Jedna celková známka „za dojem“ místo bodů po kritériích [7].
- Skóre napsané před zdůvodněním, takže zdůvodnění jen dodatečně obhajuje číslo [2], [6].
- Rubrika s vágními slovy („dostatečně“, „vhodně“) nebo široká škála bez popsaných hraničních případů [6], [8].
- Hodnocení stejným modelem, který odpověď napsal [3], [6].
- Spolehnout se na procentní shodu s člověkem a nepodívat se, kde se skóre rozcházejí [8].
- Měnit rubriku za provozu bez nového ověření na lidských známkách [5], [8].

## Zdroje
[1] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, L. Zheng, W.-L. Chiang, Y. Sheng a kol., NeurIPS 2023 (Datasets and Benchmarks), 2023, https://arxiv.org/abs/2306.05685 (čísla z plného textu https://arxiv.org/html/2306.05685v4), staženo 2026-12-16
[2] G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment, Y. Liu, D. Iter, Y. Xu, S. Wang, R. Xu, C. Zhu, arXiv preprint, 2023, https://arxiv.org/abs/2303.16634, staženo 2026-12-16
[3] LLM Evaluators Recognize and Favor Their Own Generations, A. Panickssery, S. R. Bowman, S. Feng, 2024, https://arxiv.org/abs/2404.13076, staženo 2026-12-16
[4] Large Language Models are not Fair Evaluators, P. Wang, L. Li, L. Chen a kol., 2023, https://arxiv.org/abs/2305.17926, staženo 2026-12-16
[5] A Survey on LLM-as-a-Judge, J. Gu, X. Jiang a kol., 2024, https://arxiv.org/abs/2411.15594, staženo 2026-12-16 (ověřen jen abstrakt)
[6] Define success criteria and build evaluations (sekce Tips for LLM-based grading), Anthropic, dokumentace Claude (bez data vydání), https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, staženo 2026-12-16
[7] Demystifying evals for AI agents, Anthropic Engineering, 9. 1. 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, staženo 2026-12-16
[8] Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges, A. S. Thakur, K. Choudhary, V. S. Ramayapally, S. Vaidyanathan, D. Hupkes, 2024 (GEM2 workshop 2025), https://arxiv.org/abs/2406.12624, staženo 2026-12-16
[9] Correlated Errors in Large Language Models, E. Kim, A. Garg, K. Peng, N. Garg, ICML 2025, https://arxiv.org/abs/2506.07962 (sekce 4 z plného textu https://arxiv.org/html/2506.07962), staženo 2026-12-16
[10] Great Models Think Alike and this Undermines AI Oversight, S. Goel, J. Strüber, I. A. Auzina a kol., arXiv preprint, 2025, https://arxiv.org/abs/2502.04313 (sekce 3.2 z plného textu https://arxiv.org/html/2502.04313), staženo 2026-12-16
