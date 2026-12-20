# AI vyhledávání: AI Overviews, AI Mode, ChatGPT, Copilot a Perplexity
Ověřeno: 2026-12-16 · Platnost: 3 měsíce (do 2027-03-16) · Zdroje: [1]–[14]
Kontext: Zákazníci se čím dál víc ptají AI asistentů („doporuč úklidovou firmu v Brně“), takže role musí vědět, jak se do jejich odpovědí web a profil dostanou a co je zbytečná práce. Oblast se mění rychle, proto kratší platnost.

## Pravidla a postupy
### Google AI Overviews a AI Mode
- Obě funkce stojí na hlavních systémech hodnocení Google Search: stahují aktuální stránky z indexu (grounding) a posílají souběžné související dotazy (query fan-out) [1].
- Podmínka: stránka musí být **zaindexovaná a způsobilá ke zobrazení s úryvkem (snippet)**; zobrazení není zaručené [1].
- Google optimalizaci pro AI (AEO/GEO) bere jako běžné SEO: strukturovaná data nejsou pro AI vyhledávání nutná, nové „strojové“ soubory netřeba, dělení obsahu na kousky ani přepis „pro AI“ nepomáhá, nepravé zmínky filtrují antispamové systémy [1].
- Profil firmy na Googlu (Google Business Profile) podle Googlu pomáhá místním firmám objevit se v AI odpovědích [1].
- Doporučený obsah: vlastní zkušenost a pohled místo obecných tipů, aktuální a přesné informace, jasné nadpisy, kvalitní fotky; hromadné stránky na varianty dotazů můžou porušit pravidla proti zneužití škálovaného obsahu [1].
### Dostupnost v Česku a češtině
- Nápověda Googlu k 16. 12. 2026 uvádí **Česko i češtinu** v seznamu pro AI Overviews [5] i pro AI Mode [6].
- AI Mode se 7. 10. 2025 rozšířil o 35+ jazyků a 40+ zemí na více než 200 zemí a území; článek Česko výslovně nejmenuje [7]. Přesné datum spuštění v češtině: 🟡 z obecné znalosti, neověřeno (AI Overviews v ČR zhruba od 2025).
### Search Console a ovládání
- Přehled **Generative AI performance** ukazuje kliky, zobrazení a CTR z AI Overviews a AI Mode; vychází z dat typu Web v přehledu Výkon, nezahrnuje Search Labs ani aplikaci Gemini; od 31. 8. 2026 pro všechny weby [4].
- Zobrazení = kolikrát byl odkaz na web ukázán v AI funkci; v grafu se dva výsledky téhož webu počítají jako jedno zobrazení [4].
- Nastavení **Search generative AI** (Search Console → Nastavení): ve výchozím stavu je web zahrnutý; po vyloučení zmizí odkazy i obsah z AI Overviews, AI Mode a AI v Discoveru, pořadí ve vyhledávání se nemění, trénink AI to neovlivní; od 31. 8. 2026 celosvětově, projeví se obvykle za 1–2 dny [3].
- `nosnippet` a `max-snippet` můžou zabránit použití obsahu jako přímého vstupu pro AI Overviews a AI Mode; `data-nosnippet` funguje na úrovni textu; `noindex` stránku vyřadí z vyhledávání úplně [2].
### Google-Extended
- Token v robots.txt, který omezuje použití obsahu k tréninku a groundingu některých komerčních AI produktů Googlu; **není signálem pořadí a neovlivňuje zahrnutí ve vyhledávání** [2]. Nemá vlastního robota, je to jen kontrolní token [8].
- Google chce podporovat společný signál pro trénink AI (`__usage_ai-training`) „začátkem roku 2027“ [2].
### OpenAI (ChatGPT)
- **OAI-SearchBot** = vyhledávání: weby, které ho zablokují, se v odpovědích ChatGPT search neukážou (kromě navigačních odkazů); OpenAI doporučuje ho v robots.txt povolit; změna se projeví zhruba za 24 hodin [9].
- **GPTBot** = trénink modelů; zákaz znamená „nepoužívat k tréninku“, nastavení jsou na sobě nezávislá [9]. **ChatGPT-User** chodí na stránky na pokyn uživatele a robots.txt se na něj nemusí vztahovat [9].
### Bing a Copilot
- Bing Webmaster Guidelines platí pro Bing, Copilot i grounding API; objevení URL: IndexNow, XML sitemapy, interní a externí odkazy [10].
- `NOARCHIVE` vyřadí obsah z odpovědí Copilota, `NOCACHE` ho omezí na URL, titulek a úryvek [10].
- Přehled **AI Performance** v Bing Webmaster Tools (veřejný preview od 10. 2. 2026): počet citací v Copilotu a AI shrnutích Bingu, citované stránky, grounding dotazy (vzorek); citace nejsou návštěvy. Místním firmám Microsoft doporučuje aktuální Bing Places [11].
### Perplexity
- **PerplexityBot** zobrazuje a odkazuje weby ve výsledcích Perplexity, řídí se robots.txt, netrénuje modely; **Perplexity-User** (dotaz uživatele) robots.txt obecně ignoruje [12].
### llms.txt
- Google: llms.txt ani „speciální“ značky Google Search nepoužívá; vytvořit je neuškodí, ale nepomůže [1]. Podporu u ostatních velkých vyhledávačů jsem v jejich dokumentaci nenašel: 🟡 neověřeno.
### Dopad na kliky
- Pew Research (data 900 dospělých v USA, březen 2025): s AI shrnutím klikli na klasický výsledek v **8 %** návštěv, bez něj v **15 %**; na odkaz v shrnutí asi v **1 %**; shrnutí mělo cca **18 %** hledání [13]. Výhrada: jen USA, jen Google, jeden měsíc.
- Google (6. 8. 2025): celkový objem organických kliků je meziročně „relativně stabilní“ a kvalita kliků roste; vlastní data, nezávisle neověřitelná [14].

## Jak to SEO a obsah používá
- Nejdřív základ: web zaindexovaný v Googlu i Bingu, bez `nosnippet`, úplný profil na Googlu (ten se do AI odpovědí dostává) [1][10].
- Robots.txt zkontroluje, aby **OAI-SearchBot, PerplexityBot a Bingbot nebyly blokované**; GPTBot a Google-Extended jsou rozhodnutí majitele o tréninku, ne o viditelnosti [2][9][12].
- Píše stránky, které AI může citovat: konkrétní ceny úklidu, co je v ceně, oblasti Prahy a Brna, termíny, reference, fotky z reálných zakázek [1].
- Jednou měsíčně čte Generative AI performance v Search Console a AI Performance v Bingu a hlásí, na jaké dotazy se firma v AI objevuje [4][11].
- Nedělá llms.txt ani „AI verze“ textů, pokud to majitel výslovně nechce [1].

## Časté chyby
- Plošně zablokovat „všechny AI roboty“ v robots.txt a vypadnout tím z ChatGPT search a Perplexity [9][12].
- Myslet si, že zákaz Google-Extended firmu schová z AI Overviews (neschová, na to je nastavení v Search Console) [2][3].
- Platit za „AI optimalizaci“, llms.txt a přepis textů do kousků [1].
- Vyrábět stovky stránek na varianty dotazů („úklid bytu Praha 5 levně“) [1].
- Brát citace v Bingu jako návštěvy, nebo čísla Pew jako české reálie [11][13].

## Zdroje
[1] Optimizing your website for generative AI features on Google Search, Google Search Central, bez data, https://developers.google.com/search/docs/appearance/ai-features, staženo 2026-12-16
[2] Controlling how your content is used for generative AI at Google, Google Search Central, bez data, https://developers.google.com/search/docs/fundamentals/gen-ai-controls, staženo 2026-12-16
[3] Search generative AI control, Search Console Help, bez data (zmiňuje 31. 8. 2026), https://support.google.com/webmasters/answer/16908024?hl=en, staženo 2026-12-16
[4] Generative AI performance report (Search), Search Console Help, bez data (zmiňuje 31. 8. 2026), https://support.google.com/webmasters/answer/16984139?hl=en, staženo 2026-12-16
[5] Find information in faster & easier ways with AI Overviews in Google Search, Google Search Help, bez data, https://support.google.com/websearch/answer/14901683?hl=en, staženo 2026-12-16
[6] Get AI-powered responses with AI Mode in Google Search, Google Search Help, bez data, https://support.google.com/websearch/answer/16011537?hl=en, staženo 2026-12-16
[7] AI Mode is now available in more languages and locations around the world, Google (blog.google), 2025-10-07, https://blog.google/products-and-platforms/products/search/ai-mode-expands-languages-locations/, staženo 2026-12-16
[8] Google's common crawlers (Google-Extended), Google Search Central, bez data, https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers, staženo 2026-12-16
[9] Overview of OpenAI Crawlers, OpenAI, bez data, https://developers.openai.com/api/docs/bots (přesměrováno z platform.openai.com/docs/bots), staženo 2026-12-16
[10] Bing Webmaster Guidelines, Microsoft Bing, bez data, https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a, staženo 2026-12-16
[11] Introducing AI Performance in Bing Webmaster Tools Public Preview, Microsoft Bing Webmaster Blog, 2026-02-10, https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview, staženo 2026-12-16
[12] Perplexity Crawlers, Perplexity, bez data, https://docs.perplexity.ai/guides/bots, staženo 2026-12-16
[13] Google users are less likely to click on links when an AI summary appears in the results, Pew Research Center (A. Chapekis, A. Lieb), 2025-07-22, https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/, staženo 2026-12-16
[14] AI in Search is driving more queries and higher quality clicks, Google (Liz Reid), 2025-08-06, https://blog.google/products-and-platforms/products/search/ai-search-driving-more-queries-higher-quality-clicks/, staženo 2026-12-16
