# Kontrola faktů a čísel ve výstupech AI
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[8]
Kontext: platí pro kontrolu textů, které napsal jazykový model nad daty firmy a briefem (výstupy rolí AI board). Neplatí pro texty bez faktických tvrzení. Nenahrazuje lidské ověření u nevratných rozhodnutí: i Anthropic píše, že tyto postupy halucinace snižují, ne odstraňují [4].

## Pravidla a postupy
- Model, který si jen znovu přečte vlastní text a „opraví ho“, chyby spolehlivě nenajde. Bez vnější zpětné vazby se v úlohách na uvažování po sebeopravě nezlepšil a někdy se zhoršil [1]. Kontrola musí stát na něčem vnějším: data, brief, výpočet, citace.
- Kontrola s nástrojem funguje líp než kontrola „z hlavy“: CRITIC ověřuje části výstupu přes vyhledávání a interpret kódu a teprve pak opravuje; autoři zdůrazňují zásadní roli vnější zpětné vazby [2].
- Text rozlož na jednotlivá tvrzení, ke každému napiš ověřovací otázku a odpověz na ni odděleně od původního textu, aby odpověď neovlivnilo, co v textu stojí (Chain-of-Verification) [3].
- Každé tvrzení musí mít oporu v doslovné citaci z dodaných podkladů. Co oporu nemá, se stáhne a místo se označí. U dlouhých podkladů nejdřív vytáhnout citace, pak hodnotit. Povolit odpověď „v podkladech to není“ a pracovat jen s dodanými dokumenty, ne s obecnými znalostmi [4].
- Čísla přepočítávat kódem, ne modelem. Když model výpočet jen rozepíše a počítání nechá na interpretu Pythonu, je výrazně přesnější (PAL: o 15 procentních bodů lepší než chain-of-thought na GSM8K) [5].
- Kontrolor nemá být stejný model jako autor. Modely poznají vlastní text a hodnotí ho lépe než cizí; zvýhodnění roste se schopností vlastní text poznat [6].
- Kontrolovat podle konkrétního seznamu otázek ANO/NE, ne celkovým dojmem. Checklisty zvýšily shodu hodnocení modelu s lidmi ze 46,4 % na 52,2 % a zlepšily i opravy vlastního výstupu [7].
- Profesionální fact-checking (kodex IFCN): čtenář musí nález umět zopakovat, takže ke každému podstatnému důkazu jmenovat zdroj, dávat přednost primárním zdrojům, klíčové části tvrzení ověřit u víc než jednoho zdroje, ukázat důkazy pro i proti a chyby opravovat otevřeně [8].

## Jak to Kontrolor používá
- Kontrola 4 (zdroje) a 1 (čísla a fakta): rozepíše výstup na tvrzení a ke každému hledá citaci z dat firmy, briefu nebo kapitoly znalostí. Tvrzení bez opory = nález „chybí zdroj“; oporu si nedomýšlí [4][8].
- Kontrola 1 (čísla): každé číslo dohledá v datech nebo briefu, součty, podíly, procenta a změny přepočítá a výpočet napíše do nálezu (ve verzi 0.2 bez interpretu, viz karta). Nález má tvar: číslo v textu, správné číslo, výpočet, odkud data [5].
- Ověřovací otázky („Kolik byl churn v listopadu podle dat?“) odpovídá nad podklady, ne nad textem role [3].
- K ověření faktů nepoužívá vlastní znalosti. Běží na levnějším modelu než role, takže jeho „zdá se mi to špatně“ není důkaz. Co nejde ověřit z podkladů ani kódem, označí „neověřeno“ a vrátí roli [1][4].
- Obsah sám neopravuje. Sebeoprava bez vnější zpětné vazby výstup spíš zhorší [1]. Vrací přesný nález (co, kde, proč, podle čeho) a opravu dělá role, která má kontext a mandát.
- Jiný model než role je výhoda (menší sklon přehlížet chyby v „vlastním“ textu) [6], ale jen když hodnotí podle checklistu a podkladů, ne podle stylu [7].
- Šest kontrol drží jako pevný checklist: u každé ANO/NE a odkaz na konkrétní místo v textu. Žádné celkové „vypadá dobře“ [7].
- Opravy jsou dohledatelné: v nálezu je vidět původní znění, důvod a zdroj, aby šlo chybu zapsat do paměti firmy jako lekci [8].

## Časté chyby
- „Zkontroluj to ještě jednou“ bez podkladů. Model tím obvykle potvrdí sám sebe, nebo správnou odpověď pokazí [1].
- Počítat procenta a součty v textu modelu místo v kódu [5].
- Ověřovat tvrzení s otevřeným textem, který ho obsahuje: kontrolor tím převezme chybu autora [3].
- Hodnotit skóre 1–10 nebo dojmem místo otázek ANO/NE [7].
- Doplnit chybějící zdroj z obecných znalostí místo nálezu „chybí zdroj“ [4].
- Nechat kontrolovat stejný model se stejným zadáním, jaké měl autor [6].

## Zdroje
[1] Large Language Models Cannot Self-Correct Reasoning Yet, J. Huang, X. Chen, S. Mishra, H. S. Zheng, A. W. Yu, X. Song, D. Zhou, 2023 (ICLR 2024), https://arxiv.org/abs/2310.01798, staženo 2026-12-16
[2] CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing, Z. Gou, Z. Shao, Y. Gong, Y. Shen, Y. Yang, N. Duan, W. Chen, 2023 (ICLR 2024), https://arxiv.org/abs/2305.11738, staženo 2026-12-16
[3] Chain-of-Verification Reduces Hallucination in Large Language Models, S. Dhuliawala, M. Komeili, J. Xu, R. Raileanu, X. Li, A. Celikyilmaz, J. Weston, 2023 (arXiv), https://arxiv.org/abs/2309.11495, staženo 2026-12-16
[4] Reduce hallucinations, Anthropic (dokumentace Claude), bez data, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations, staženo 2026-12-16
[5] PAL: Program-aided Language Models, L. Gao, A. Madaan, S. Zhou, U. Alon, P. Liu, Y. Yang, J. Callan, G. Neubig, 2022 (arXiv), https://arxiv.org/abs/2211.10435, staženo 2026-12-16
[6] LLM Evaluators Recognize and Favor Their Own Generations, A. Panickssery, S. R. Bowman, S. Feng, 2024 (arXiv), https://arxiv.org/abs/2404.13076, staženo 2026-12-16
[7] TICKing All the Boxes: Generated Checklists Improve LLM Evaluation and Generation, J. Cook, T. Rocktäschel, J. Foerster, D. Aumiller, A. Wang, 2024 (arXiv), https://arxiv.org/abs/2410.03608, staženo 2026-12-16
[8] IFCN Code of Principles: The Commitments, International Fact-Checking Network (Poynter), bez data, https://ifcncodeofprinciples.poynter.org/the-commitments, staženo 2026-12-16
