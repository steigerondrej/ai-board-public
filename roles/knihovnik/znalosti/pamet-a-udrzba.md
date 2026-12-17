# Paměť pro AI agenty a údržba znalostí
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[6]
Kontext: pro firemní paměť AI board v markdown souborech, kterou role čtou před poradou a rozhodnutím. Neplatí pro provozní data v databázích a CRM (tam platí jejich vlastní pravidla) ani pro jednorázové poznámky uvnitř jedné session.

## Pravidla a postupy
- Kontext je omezený zdroj: čím je delší, tím hůř si model vybaví jednotlivá fakta („context rot“). Cíl je nejmenší sada textu s nejvyšší výpovědní hodnotou, ne „všechno, co víme“ [1].
- Informaci uprostřed dlouhého vstupu model využije výrazně hůř než na začátku nebo na konci, i když je model stavěný na dlouhý kontext [4]. Proto krátké soubory, nejdůležitější věc nahoře, a rejstřík místo jednoho obřího souboru.
- Načítat až ve chvíli potřeby: v kontextu držet jen lehké odkazy (cesty k souborům, rejstřík) a obsah dočíst nástrojem, když je potřeba [1][2].
- Strukturované poznámky mimo kontext přežijí reset i shrnutí konverzace. Na začátku práce paměť přečíst, na konci zapsat stav: co je hotové a co zbývá [1][2].
- Paměť držet aktuální, soudržnou a uspořádanou; nový soubor zakládat jen když je to nutné [2].
- Rozpory škodí: když si dva kusy kontextu odporují, nebo kontext odporuje tomu, co model zná z tréninku, klesá spolehlivost odpovědí [3]. Proto **jeden domov pro každý fakt**, ostatní místa na něj jen odkazují. Duplicita je budoucí rozpor.
- Každá znalost má datum kontroly. Po termínu ji zkontrolovat: když pořád platí, jen posunout datum; když ne, opravit a dát nové datum [5]. Pravidelný audit: seřadit podle data poslední úpravy a najít, na co dlouho nikdo nesáhl [5].
- Zastaralé stáhnout, ne smazat: obsah zůstane dohledatelný s viditelným označením „už neplatí“ a zmizí z běžného hledání; úplné odstranění je výjimka [6]. Anthropic u memory tool doporučuje dlouho nepoužívané soubory mazat [2]; u firemní paměti místo toho archiv.
- Data vždy absolutně (2026-12-16), nikdy „minulý týden“ nebo „letos“: agent čte poznámku v jiný den a relativní datum přepočítá špatně, nebo vůbec. (vlastní pravidlo z mandátu, bez externího zdroje)

## Jak to Knihovník používá
- Drží `index.md` jako rejstřík: jeden řádek na soubor (co v něm je, datum ověření). Role čtou nejdřív rejstřík a pak jen to, co potřebují.
- Soubory paměti drží krátké; když soubor přeroste jednu obrazovku nebo míchá dvě témata, navrhne rozdělení. Shrnutí a platný stav dává nahoru, historii dolů.
- Před zápisem nového faktu hledá, jestli už nemá domov. Má-li, upraví ho tam a jinde nechá odkaz; duplicitu nezakládá.
- Když nový fakt odporuje starému, nepřepíše ho potichu: zapíše oba s daty a zdroji a označí rozpor k rozhodnutí. Rozpor v paměti je přesně to, co model zmate [3].
- U každé kapitoly příruček a každého souboru paměti hlídá datum platnosti. Měsíčně vypíše, čemu vypršela platnost, a navrhne: potvrdit, opravit, nebo označit „nahrazeno“ a archivovat.
- Nic nemaže. Neplatné označí „už neplatí od RRRR-MM-DD, nahrazeno …“ nebo přesune do archivu a vyřadí z rejstříku.
- Každé relativní datum v příchozím textu převede na absolutní, než ho uloží.
- Na konci každé porady zapíše stav (co se rozhodlo, co čeká), aby další sezení navázalo bez opakování [2].

## Časté chyby
- Nacpat do kontextu všechno „pro jistotu“: model pak přehlédne právě to podstatné uprostřed [1][4].
- Stejný údaj na třech místech; po první změně jsou tři verze pravdy a agent si vybere náhodnou [3].
- Paměť bez data ověření: za rok nikdo nepozná, co ještě platí (stejný důvod, proč přestali věřit systému poučení v NASA, viz kapitola o záznamech).
- Mazání zastaralého místo archivace: zmizí stopa, proč se něco změnilo, a stejná chyba se zopakuje.
- Zakládat nový soubor pro každou drobnost; rejstřík se rozroste a hledání se zhorší [2].
- Relativní data („včera“, „od příštího měsíce“) v trvalé paměti.

## Zdroje
[1] Effective context engineering for AI agents, Anthropic (Engineering blog), 2025-09-29, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents, staženo 2026-12-16
[2] Memory tool (dokumentace), Anthropic, průběžně aktualizováno, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, staženo 2026-12-16
[3] Knowledge Conflicts for LLMs: A Survey, Rongwu Xu, Zehan Qi, Zhijiang Guo, Cunxiang Wang, Hongru Wang, Yue Zhang, Wei Xu, 2024, https://arxiv.org/abs/2403.08319, staženo 2026-12-16
[4] Lost in the Middle: How Language Models Use Long Contexts, Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang (TACL), 2023, https://arxiv.org/abs/2307.03172, staženo 2026-12-16
[5] Manage existing GOV.UK content, GOV.UK content and publishing guidance (Government Digital Service), bez data na stránce, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/manage-existing-govuk-content/, staženo 2026-12-16
[6] Retire outdated content, GOV.UK content and publishing guidance (Government Digital Service), bez data na stránce, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/retire-content/, staženo 2026-12-16
