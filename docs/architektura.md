# Architektura

## Pět vrstev každé role

| Vrstva | Co to je | Kde |
|---|---|---|
| **1. Mandát** | Za co role odpovídá, co nikdy nedělá, komu podává, jaký výstup odevzdá | `roles/<role>/role.md` |
| **2. Znalost oboru** | Ověřená příručka z primárních zdrojů, kapitoly s datem a platností, seznam míst pro aktualizace | `roles/<role>/znalosti/`, `roles/<role>/zdroje.md` |
| **3. Paměť firmy** | Poučení, rozhodnutí včetně zamítnutých, kontext byznysu | `<firma>/pouceni/`, `<firma>/rozhodnuti.md`, `<firma>/firma.md` |
| **4. Data** | Čísla firmy, jen čtení, připravená datovým analytikem | `<firma>/data.md` (zdroje a přístupy), balík v `<firma>/porady/<datum>/data.md` |
| **5. Důkaz kvality** | Přijímací zkouška a skóre z provozu | `roles/<role>/zkouska/`, `<firma>/skore.md` |

Vrstvy 1, 2 a 5 (zkouška) jsou **produkt**: stejné pro každou firmu, v tomto repu. Vrstvy 3, 4 a skóre jsou **firma**: leží u firmy (v její bázi), ne v tomto repu.

## Jak to běží v Claude Code

Role jsou agenti Claude Code (`.claude/agents/<role>.md`). Claude Code umí agenty vnořit až do tří úrovní pod hlavní konverzací a pouštět jich desítky najednou (ověřeno v dokumentaci 16. 12. 2026: code.claude.com/docs/en/sub-agents).

Kdo je agent, co je scénář a skript, kdo koho smí volat, jaké modely a jak probíhá porada, hlídač, učení a zkouška: [orchestrace.md](orchestrace.md).

Majitel mluví vždy s Chief of Staff. Ten podle otázky zavolá konkrétní roli („zeptej se CFO…“).

## Napojení firmy

Repo s boardem nezná žádnou firmu. Firma je složka s pevnou strukturou (šablona `firma/_sablona/`), která leží v bázi firmy, například v second brainu majitele. Board dostane cestu k ní a čte:

- `firma.md`: byznys, cíle, metriky a jejich stropy, kdo je kdo, co je „velké rozhodnutí“, odkazy do zbytku báze,
- `data.md`: odkud brát čísla (konektory, databáze), jen čtení,
- `rozhodnuti.md`: log rozhodnutí včetně zamítnutých,
- `pouceni/`: co se firma naučila, jeden soubor na poučení (`RRRR-MM-<tema>.md`) s řádkem „Platí pro role“; nahrazené poučení zůstává s odkazem na nové,
- `porady/`, `skore.md`: výstupy a výsledky.

Pro testy existuje vymyšlená `firma/_testovaci/` se záměrně připravenými poučeními a pastmi. Na ní se ověřuje, že role s pamětí firmy opravdu pracují.

## Distribuce (později)

Claude Code umí board zabalit jako **plugin** (agenti, skills a testy v jednom) a má k tomu oficiální testování `claude plugin eval` (případy, hodnoticí kritéria, srovnání s pluginem a bez něj). To je přirozená cesta k produktu pro jiné CEO, než bude appka. ⚠️ [ověřit ve fázi zkoušek]: jestli `plugin eval` stačí na naše zkoušky, nebo si necháme vlastní hodnotitele.

## Co bude appka (fáze 5)

Rozhodne se podle toho, co bude po provozu v Claude Code bolet. Varianty: hotový open source řídicí panel nad našimi agenty, vlastní appka, nebo jednoduchý dashboard nad soubory porad. Když vlastní appka, budou v ní i úkoly lidí (dnes ClickUp a podobné nástroje).
