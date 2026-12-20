# Existující nastavení: báze, skilly, agenti, naplánované úlohy
Ověřeno: 2026-12-18 · Platnost: 6 měsíců · Zdroje: [1], [2], [3], [4], [5]
Kontext: majitel, který už s Claude (nebo jinou AI) pracuje a má vlastní poznámky, skilly, agenty nebo pravidelné běhy. U majitele bez ničeho kapitola neplatí, platí `docs/second-brain.md` (založení báze).

## Proč to dělat před napojením
Board nesmí vedle sebe rozběhnout druhou, nesourodou paměť a druhou sadu porad. Dvě týdenní porady o marketingu se stejnými daty a jinými prahy dají majiteli dvě různé odpovědi a ani jedna nebude platit. Co majitel už má, je zároveň nejlepší podklad: jeho skilly a poznámky obsahují prahy, zdroje dat, minulá rozhodnutí a jeho styl.

## Inventura (jen čtení, se souhlasem majitele, cesty mimo repo jen ty, které dá nebo potvrdí)
| Co | Kde to hledat [1][2][3] | Co z toho zajímá board |
|---|---|---|
| Báze, poznámky | složka, kterou majitel jmenuje (workspace, Obsidian, Drive); `index.md`, `CLAUDE.md` | cíle, fakta, lidé, rozhodnutí, poučení, styl |
| Instrukce pro Claude | `~/.claude/CLAUDE.md`, `CLAUDE.md` v jeho projektech, `CLAUDE.local.md` | pravidla a preference, které by se s boardem mohly bít |
| Skilly a příkazy | `~/.claude/skills/*/SKILL.md`, `<projekt>/.claude/skills/`, `.claude/commands/` | co dělají, prahy, zdroje dat, rytmus |
| Agenti | `~/.claude/agents/`, `<projekt>/.claude/agents/` | role, které se kryjí s boardem |
| Naplánované úlohy | `~/.claude/scheduled-tasks/*/SKILL.md` (zadání); kdy běží, ukáže stránka Scheduled v aplikaci Claude, ať ji majitel otevře [4] | co už běží samo a kdy |
| Konektory | dostupné MCP nástroje v session | zdroje dat (jen čtení) |
| Hooky | `~/.claude/settings.json`, `.claude/settings.json` (jen sekce hooks) | co se spouští samo |

Soubory `.env`, klíče a hesla se nikdy neotevírají, ani při inventuře.

## Rozhodnutí po položkách (rozhoduje majitel, ty navrhneš)
Ke každé položce jeden řádek do `connect.md`, sekce **Co už máš**: co to je, co dělá (1 věta), s čím z boardu se kryje, tvůj návrh, rozhodnutí majitele, stav.

| Rozhodnutí | Kdy navrhnout | Co se stane |
|---|---|---|
| **Board čte tam, kde to je** | báze, fakta, lidé: živé a udržované | cesta jde do `connect.md` a `data.md`; fakt se nekopíruje (jeden domov) |
| **Sloučit** | skill nebo agent se kryje s rolí boardu a nese firemní znalost | firemní obsah (prahy, zdroje, tým, minulá rozhodnutí, styl) se přepíše do složky firmy (`metrics.md`, `data.md`, `company.md`, `lessons/`, `decisions.md`, `owner-style.md`) se zdrojem; **obecné know-how** jde jako návrh do `roles/<role>/proposals/` (role se mění jen přes knihovníka a zkoušku) |
| **Nahradit boardem** | board totéž dělá a majitel nechce dvě verze | starý skill, agent nebo úloha se **přesune do archivu** (majitel určí kam), nikdy nemaže; naplánovanou úlohu majitel pozastaví v aplikaci, až board převezme jeho rytmus |
| **Použít jako zdroj dat** | skill nebo skript umí vytáhnout čísla (reklamy, CRM) | zapsat do `data.md` jako zdroj „jen čtení přes …“, zkušební dotaz přes analytika |
| **Nechat vedle** | nekryje se s boardem, nebo ho majitel chce dál | jen zapsat; ohlídat kolizi jmen a zdvojené běhy |

Každý zásah mimo složku firmy (přesun do archivu, pozastavení úlohy, úprava jeho `CLAUDE.md`) až po výslovném „ano“ k té konkrétní položce. Mazání jen po „ano, smaž“.

## Kolize, které hlídat [1][2][5]
- **Osobní skill stejného jména vyhrává nad skillem v repu.** Má-li majitel v `~/.claude/skills/` vlastní `meeting`, `connect` nebo `morning-coffee`, spustí se jeho, ne boardu. Řešení: přejmenovat jeho skill (po „ano“), nebo ho nahradit.
- **U agentů je to naopak:** agent v repu (`cfo`, `cro`…) přebije majitelova osobního agenta stejného jména. V repu pak jeho agent neběží; řekni mu to.
- **CLAUDE.md se sčítají** (osobní, nadřazené složky, projekt). Při rozporu není dané, které pravidlo Claude poslechne. Leží-li repo uvnitř jeho báze, načte se i `CLAUDE.md` báze. Rozpory (jazyk, kdy se ptát, kam ukládat) vypiš a navrhni jedno znění.
- **Zdvojené běhy:** jeho týdenní porada a porada boardu ve stejný den nad stejnými daty. Navrhni jednu.

## Pořadí v napojení
1. Zeptej se, co už má (báze, skilly, agenti, pravidelné běhy). Nic → `docs/second-brain.md`, založení báze nabídni, nevnucuj.
2. Inventura podle tabulky, výsledek nejvýš 15 řádků, seřazený podle překryvu s boardem.
3. Majitel rozhodne po položkách (stačí „1 sloučit, 2 nechat, 3 nahradit“). Zapiš hned do `connect.md`.
4. Sloučení dělej v kroku 5 napojení (nastavení po kouscích) jako podklad; náhrady a archivaci až po zkušební poradě, ne dřív (ať majitel na chvíli neosiří bez obojího).

## Časté chyby
- Přestavět majitelovu bázi do struktury boardu. Báze je jeho; board se přizpůsobí a čte.
- Zkopírovat fakta do složky firmy, takže existují dvakrát a rozejdou se.
- Upravit roli boardu podle majitelova skillu přímo, bez návrhu a zkoušky.
- Smazat nebo vypnout starý skill či úlohu dřív, než board prokazatelně běží.
- Přehlédnout kolizi jmen a divit se, že `/meeting` dělá něco jiného.
- Číst `.env` nebo nastavení s klíči „kvůli inventuře“.

## Zdroje
[1] Anthropic, Claude Code: Extend Claude with skills, https://code.claude.com/docs/en/skills.md (umístění skillů, přednost osobní před projektovým), ověřeno 2026-12-18.
[2] Anthropic, Claude Code: Subagents, https://code.claude.com/docs/en/sub-agents.md (umístění, přednost projektového před osobním), ověřeno 2026-12-18.
[3] Anthropic, Claude Code: Manage Claude's memory, https://code.claude.com/docs/en/memory.md (CLAUDE.md se sčítají, rozpory nejsou rozhodnuté), ověřeno 2026-12-18.
[4] Anthropic, Claude Code: Desktop scheduled tasks, https://code.claude.com/docs/en/desktop-scheduled-tasks.md (zadání úloh v `~/.claude/scheduled-tasks/`), ověřeno 2026-12-18.
[5] Anthropic, Claude Code: Hooks, https://code.claude.com/docs/en/hooks.md (kde se hooky nastavují), ověřeno 2026-12-18.
