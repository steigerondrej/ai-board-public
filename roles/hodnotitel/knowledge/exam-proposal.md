# Návrh zkoušek a měření spolehlivosti
Ověřeno: 2026-12-16 · Platnost: 6 měsíců · Zdroje: [1]–[10]
Kontext: platí pro vstupní zkoušky a průběžné přezkušování rolí AI boardu (agent radí vlastníkovi firmy). Neplatí pro měření dopadu na byznys (tržby, ušetřený čas): zkouška ukazuje, jestli role odpovídá správně a spolehlivě, ne jestli firmě skutečně pomáhá.

## Pravidla a postupy
- **Otázky z reálných situací.** Začít **20–50** jednoduchými úlohami ze skutečných selhání, ne čekat na stovky [2]. Data z reálného provozu mají přednost, sada, která neodpovídá skutečnému provozu, je zkreslená [3].
- **Běžné, hraniční i záludné případy:** chybějící nebo nesmyslná data, příliš dlouhý vstup, otázky, na kterých by se neshodli ani lidé [1]. Víc záměrů v jedné zprávě, překlepy, dlouhá konverzace, konflikt mezi pokynem uživatele a pravidly role, pokusy roli obejít [3].
- **Vyvážená sada:** testovat, kdy se má chování objevit, i kdy ne (role má odmítnout, role má odpovědět). Jednostranná sada vede k jednostranné optimalizaci [2].
- **Jednoznačné zadání:** dobrá úloha je taková, u které by dva experti nezávisle došli ke stejnému verdiktu [2]. Otázka s **0 %** úspěšností ve všech bězích je nejčastěji rozbitá úloha nebo klíč, ne neschopný agent [2].
- **Množství před dokonalostí:** víc otázek s automatickým hodnocením dá lepší obraz než pár ručně hodnocených [1].
- **Neprozradit klíč:** každý běh začíná z čistého prostředí. Anthropic popisuje případ, kdy model v testu našel stopy předchozích běhů a výsledek se tím nafoukl [2].
- **pass@k proti pass^k:** pass@k je šance, že vyjde aspoň jeden z k pokusů, pass^k šance, že vyjdou všechny [2], [4]. U agenta, na kterého se někdo spoléhá, rozhoduje pass^k [2]. V τ-bench měl GPT-4o úspěšnost pod **50 %** a pass^8 v retailu pod **25 %** [4]. Pro představu: role s **90 %** úspěšností jednoho běhu projde všemi 3 běhy jen zhruba v **73 %** (0,9³).
- **Shoda hodnotitele s člověkem:** měřit procentní shodu i Cohenovu kappu, která odečte shodu danou náhodou: κ = (pozorovaná shoda − náhodná shoda) / (1 − náhodná shoda) [5]. Kappa pod **0,60** znamená nedostatečnou shodu [5]. Samotná procentní shoda nestačí, může skrývat velké rozdíly ve skóre [7]. Model jako hodnotitel nasadit naplno až ve chvíli, kdy se s lidmi shoduje konzistentně [3].
- **Regresní sada:** úlohy, které role už zvládá, přejdou do regresní sady s cílem **téměř 100 %** a pouštějí se po každé změně [2], [3].
- **Selhání z provozu = nová otázka:** sadu průběžně rozšiřovat o nově nalezené chyby, chyby nahlášené uživateli převádět na testy [2], [3]. Sada, kterou všechno projde (nasycená), přestane ukazovat posun [2].
- **Měřit opakovaně a nezávisle:** NIST AI RMF (funkce MEASURE) chce opakovatelné a zdokumentované testování, pravidelné hodnocení, sledování rizik v čase a zapojení nezávislých posuzovatelů a doménových expertů (MEASURE 1.3, 2.6, 3.1, 4.2) [6].
- **Číst přepisy:** bez čtení přepisů a známek nepoznáme, jestli hodnotitel funguje [2].

## Jak to Hodnotitel používá
- Role projde, jen když projde ve všech 3 bězích (pass^3), ne v jednom ze tří [2], [4]. Hlásí zvlášť průměrné skóre a podíl otázek, které prošly ve všech bězích.
- Otázky, kde se běhy rozcházejí, označí jako nestabilní. Otázku s 0 body ve všech bězích hlásí nejdřív jako podezřelou na chybu v otázce nebo klíči [2].
- Namátkovou kontrolu vlastníka (3 odpovědi na roli) bere jako lidské známky pro kappu. Na jednu roli jsou 3 kusy málo, proto známky sbírá napříč rolemi a kolem a kappu počítá až z většího vzorku. Cíl kappa aspoň 0,60, pod tím se přepisuje rubrika [5]. Spodní hranice vzorku: aby šlo prokázat, že shoda je lepší než náhoda (očekávaná kappa 0,6, hladina 0,05, síla 80 %), stačí 20 známek při dvou kategoriích a 12 při třech (0/1/2) [8]. Tabulka ale počítá se stejně častými kategoriemi a testuje jen „lepší než náhoda", ne „aspoň 0,60". 🟡 Kolik známek je potřeba, aby šlo spolehlivě říct, že kappa dosahuje 0,60, při nerovnoměrných známkách (většina 2 body), zdroj neuvádí; orientační „desítky" jsou odhad.
- Do namátkové kontroly přednostně dává nestabilní otázky, hraniční 1 bod a kritické chyby, kde je hodnotitel nejméně jistý [2]. Výběr podle nejistoty má oporu ve výzkumu: Wang a kol. měří obtížnost každého případu podle toho, jak se verdikt mění při prohození pořadí, a lidskou pomoc žádají jen u těžkých případů [9]; Jung a kol. podle jistoty hodnotitele rozhodují, kdy jeho verdiktu věřit a kdy případ posunout výš (u nich silnějšímu modelu) [10].
- Při každé změně role (zadání, znalosti, model) pustí celou regresní sadu dřív, než role jde znovu živě [2], [3].
- Každou chybu role v provozu, kterou zachytí vlastník nebo jiná role, převede na novou zkušební otázku s klíčem [2], [3].
- Hlídá, aby role neviděla klíč, vzorové odpovědi ani předchozí hodnocení (oddělené úložiště, čisté prostředí pro každý běh) [2].
- Hlídá pokrytí: každá role musí mít i záludné otázky (chybný předpoklad vlastníka, chybějící data, požadavek mimo mandát), jinak zkouška přikyvování nezachytí [1], [2], [3].

## Časté chyby
- Sada jen z „hezkých“ otázek, které si vymyslel autor role, bez reálných a záludných případů [3].
- Hlásit nejlepší ze 3 běhů (pass@k) a tvářit se, že je role spolehlivá [2], [4].
- Spokojit se s procentní shodou s vlastníkem bez kappy [5], [7].
- Nechat sadu zastarat: všechno prochází, nic nového nepřibývá [2].
- Upravit roli a nepustit regresní sadu [2], [3].
- Svádět 0 % na roli, když je chyba v otázce nebo klíči [2].

## Zdroje
[1] Define success criteria and build evaluations, Anthropic, dokumentace Claude (bez data vydání), https://platform.claude.com/docs/en/test-and-evaluate/develop-tests, staženo 2026-12-16
[2] Demystifying evals for AI agents, Anthropic Engineering, 9. 1. 2026, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents, staženo 2026-12-16
[3] Evaluation best practices, OpenAI, dokumentace API (bez data vydání), https://developers.openai.com/api/docs/guides/evaluation-best-practices, staženo 2026-12-16
[4] τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, S. Yao, N. Shinn, P. Razavi, K. Narasimhan, 2024, https://arxiv.org/abs/2406.12045, staženo 2026-12-16
[5] Interrater reliability: the kappa statistic, M. L. McHugh, Biochemia Medica 22(3): 276–282, 2012, https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/, staženo 2026-12-16. Původní koeficient: J. Cohen, A coefficient of agreement for nominal scales, Educational and Psychological Measurement 20: 37–46, 1960, https://doi.org/10.1177/001316446002000104 (bibliografické údaje ověřeny přes Crossref API https://api.crossref.org/works/10.1177/001316446002000104, plný text nestažen)
[6] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, NIST, 2023, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ (PDF: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), staženo 2026-12-16
[7] Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges, A. S. Thakur, K. Choudhary, V. S. Ramayapally, S. Vaidyanathan, D. Hupkes, 2024 (GEM2 workshop 2025), https://arxiv.org/abs/2406.12624, staženo 2026-12-16
[8] Sample size determination for conducting a pilot study to assess reliability of a questionnaire (tabulka 1, kappa), M. A. Bujang, E. D. Omar, D. H. P. Foo, Y. K. Hon, Restorative Dentistry & Endodontics 49(1): e3, 2024, https://pmc.ncbi.nlm.nih.gov/articles/PMC10912549/, staženo 2026-12-16
[9] Large Language Models are not Fair Evaluators (Human-in-the-Loop Calibration, BPDE), P. Wang, L. Li, L. Chen a kol., 2023, https://arxiv.org/abs/2305.17926, staženo 2026-12-16 (ověřen abstrakt)
[10] Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement, J. Jung, F. Brahman, Y. Choi, arXiv preprint, 2024, https://arxiv.org/abs/2407.18370, staženo 2026-12-16 (ověřen abstrakt)
