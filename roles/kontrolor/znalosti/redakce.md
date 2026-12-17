# Redakce: srozumitelnost, délka a opakování
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[7]
Kontext: platí pro texty pro majitele firmy (doporučení, souhrny, podklady k rozhodnutí). Pravidla pocházejí z normy ISO a z anglických a unijních příruček; čísla o délce vět jsou vodítka, ne zákon (Komise sama píše „rady, ne pravidla“ [4]). Neplatí pro smlouvy a právní texty, kde přesnost má přednost před stručností.

## Pravidla a postupy
- Čtenář na prvním místě. ISO 24495-1 má čtyři principy: čtenář dostane, co potřebuje (relevant), snadno to najde (findable), pochopí to (understandable) a dokáže to použít (usable) [1].
- Hlavní sdělení na začátek. ISO: nejdůležitější zprávu dej tam, kde ji čtenář snadno najde, obvykle na začátek [1]. GOV.UK: obrácená pyramida, čím dřív k věci, tím větší šance, že to čtenář uvidí; lidé čtou jen 20–28 % textu stránky [2]. Komise: souhrn dej na začátek, je to první a někdy jediná část, kterou lidé čtou [4].
- Řekni to jednou. Neopakuj souhrn v prvním odstavci [2]. Dlouhý název vypiš celý jen jednou [4]. Pro jednu věc drž jedno slovo, střídání synonym „kvůli stylu“ čtenáře mate [4].
- Škrtej, co nic nepřidává. U každého oddílu a slova se ptej, jestli je nutné; vyhoď fráze typu „jak je všeobecně známo“ nebo „podle mého osobního názoru“ [4]. Vynech obsah, který čtenář nepotřebuje, ale neschovávej ani nevynechávej to, co vědět musí [1].
- Krátké věty a odstavce. Komise: průměrně 20 slov na větu, občas přidej krátkou [4]. GOV.UK: věty nad 25 slov rozděl, odstavec nejvýš 5 vět [3]. 🟡 z obecné znalosti, neověřeno: čeština nemá členy, takže stejná věta má česky zhruba o pětinu slov méně; rozumný cíl je kolem 15–20 slov.
- Činný rod a slovesa: napiš, kdo co udělá [3][4][5]. Místo podstatných jmen slovesa („provést analýzu dat“ → „analyzovat data“) [4][5]. Obyčejná slova místo dlouhých a formálních [3].
- Jasné a stručné odstavce má ISO jako samostatné doporučení [1]. 🟡 z obecné znalosti, neověřeno: konkrétní pravidlo „jeden odstavec = jedna myšlenka“ jsem v ověřených zdrojích doslova nenašel.
- Délku měř strojově, ale jako signál, ne cíl. ISO výslovně říká, že srozumitelnost se pozná podle toho, jestli čtenář text použije, ne podle mechanických měřítek jako vzorce čitelnosti [1]. Strojově jde spočítat: slova celkem proti limitu, průměrnou délku věty, věty nad 25 slov, odstavce nad 5 vět [3][4].
- Jazykové modely mají sklon k délce. GPT-4 jako hodnotitel dává přednost delším odpovědím víc než lidé, i když jsou stejně kvalitní [6]. Hodnotící modely mají zkreslení podle pořadí, délky a podle toho, jestli text napsaly samy [7].

## Jak to Kontrolor používá
- Kontrola 6, závěr první: první věta výstupu je závěr nebo doporučení. Když je závěr až dole, přesune ho nahoru (to je forma) [1][2][4].
- Délka: počet řádků mu spočítá skript a pošle ho se stropem. Nad limit škrtá opakování a výplň; když to nestačí, vrací roli, protože další krácení už sahá na obsah [1][4].
- Opakování: hledá věty, které říkají totéž (souhrn zopakovaný v textu, závěr zopakovaný na konci „pro jistotu“). Nechá první výskyt, ostatní škrtne [2].
- Výplň: škrtá obraty bez významu a úvody typu „je důležité zmínit, že“; věty nad 25 slov rozdělí, pokud se tím nemění význam [3][4].
- Hranice formy a obsahu: zkrátit, sloučit duplicitu, přesunout závěr nahoru, rozdělit větu, sjednotit pojmy = forma, udělá sám. Změnit doporučení, číslo, odpovědnost, termín nebo vypustit výhradu či riziko = obsah, vrací roli [1].
- Delší výstup nebere jako důkladnější. Hodnotí podle checklistu, ne podle dojmu, protože modely (i on sám) délku nadhodnocují [6][7].
- Pojmy sjednotí: když role střídá „churn“, „odchodovost“ a „úbytek“ pro tutéž věc, nechá jedno slovo [4].

## Časté chyby
- Krátit tak, že zmizí výhrada, riziko nebo podmínka, kterou majitel potřebuje znát [1].
- Honit skóre čitelnosti nebo brát 20 slov jako tvrdý limit [1][4].
- Opakovat závěr na konci textu „pro jistotu“ [2].
- Střídat synonyma pro jednu věc kvůli „hezčímu stylu“ [4].
- Nechat projít trpný rod a podstatná jména tam, kde má stát „kdo co udělá“ [3][5].
- Pustit dlouhý výstup, protože „vypadá důkladně“ [6][7].

## Zdroje
[1] ISO 24495-1:2023 Plain language, Part 1: Governing principles and guidelines, ISO/TC 37, 2023, https://www.iso.org/standard/78907.html, staženo 2026-12-16 (stránka ISO robotům vrací 403; anotaci jsem ověřil na https://committee.iso.org/standard/78907.html, principy a úvod ve veřejné ukázce návrhu FDIS na standards.iteh.ai; plné finální znění je placené)
[2] Writing guidelines: clear structure, GOV.UK (Government Digital Service), bez data, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/, staženo 2026-12-16
[3] Writing guidelines: clear language, GOV.UK (Government Digital Service), bez data, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/, staženo 2026-12-16
[4] How to write clearly, Evropská komise, Generální ředitelství pro překlady, Úřad pro publikace EU, 2011 (EN, ISBN 978-92-79-16957-1; české vydání „Jak psát srozumitelně“ 2023), https://op.europa.eu/en/publication-detail/-/publication/725b7eb0-d92e-11e5-8fea-01aa75ed71a1, české vydání https://op.europa.eu/en/publication-detail/-/publication/ad1fa7d6-6f00-11ee-9220-01aa75ed71a1/language-cs, staženo 2026-12-16
[5] Plain language guide series: Writing for understanding, Digital.gov (U.S. General Services Administration; plainlanguage.gov sem přesměrovává), bez data, https://digital.gov/guides/plain-language/writing, staženo 2026-12-16
[6] Verbosity Bias in Preference Labeling by Large Language Models, K. Saito, A. Wachi, K. Wataoka, Y. Akimoto, 2023 (arXiv), https://arxiv.org/abs/2310.10076, staženo 2026-12-16
[7] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, L. Zheng a kol., 2023 (NeurIPS 2023 Datasets and Benchmarks), https://arxiv.org/abs/2306.05685, staženo 2026-12-16
