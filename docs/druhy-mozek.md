# Second brain: znalostní báze firmy

Board je jen tak dobrý, jak dobře zná firmu. Paměť boardu (složka firmy: cíle, metriky, rozhodnutí, poučení) je jeden kus. Second brain je širší: všechno, co o firmě a své práci víš a co jinak vysvětluješ AI pořád dokola. Když ho máš, board z něj čte. Když ho nemáš, Antikonzultant ti ho při napojení pomůže založit.

## Tři situace

| Máš | Co se stane při napojení |
|---|---|
| **Nic** (poznámky v hlavě, v e-mailech, roztroušené dokumenty) | Založí se malá báze podle kostry níže. Složka firmy pro board bude její součást. |
| **Vlastní bázi** (složka s poznámkami, Obsidian, workspace pro Claude) | Nic se nepřestavuje. Projdete ji spolu a u každé části rozhodneš: board ji čte tam, kde je / sloučit do paměti boardu / nechat stranou. Složka firmy pro board může ležet uvnitř tvé báze. |
| **Vlastní skilly, agenty a naplánované úlohy** (třeba vlastní CMO a pravidelné porady) | Projdete je jeden po druhém: co dělá, s čím z boardu se kryje, a ty rozhodneš: nechat vedle, sloučit, nahradit boardem (starý se archivuje), nebo použít jako zdroj dat. Detail: `roles/antikonzultant/znalosti/existujici-nastaveni.md`. |

## Kostra pro začátek

```
<báze>/
├── CLAUDE.md        kdo jsi, jak pracuješ, jak s tebou mluvit (Claude ho čte sám při každém startu)
├── index.md         katalog: jeden řádek na soubor, co v něm je
├── fakta.md         tvrdá čísla s datem ověření a zdrojem (ceny, limity, termíny)
├── lide/            jeden soubor na člověka nebo partnera
├── know-how/        postupy krok za krokem
├── zdroje/          originály (smlouvy, exporty, podklady), needitovat
├── vystupy/         hotové analýzy a reporty
├── inbox/           sem padá všechno nové, jednou týdně se roztřídí
└── firma/           paměť boardu (vytvoří napojení: firma.md, metriky, rozhodnutí, poučení, porady)
```

Začni malý. Deset dobrých souborů je víc než sto importovaných. Strukturu schvaluješ ty, Antikonzultant ji jen navrhne.

## Pravidla, díky kterým báze nestárne

1. **Každý fakt má jeden domov.** Číslo stojí v `fakta.md` s datem a zdrojem, ostatní soubory na něj odkazují. Fakt opsaný na pěti místech se časem rozejde sám se sebou a AI odpoví sebejistě z té kopie, kterou zrovna přečte.
2. **Originály se needitují.** Co přišlo zvenku, leží v `zdroje/` beze změny. Poznámky jsou výtah. Když poznámka nesedí, originál je pořád k dispozici.
3. **Rozhodnutí se zapisují i s důvodem**, i ta zamítnutá. V boardu to dělá knihovník do `firma/rozhodnuti.md`. Board pak stejnou věc neotevírá znovu bez nového argumentu.
4. **Když AI něco vysvětluješ podruhé, patří to do báze.** Pravidlo nebo preference do `CLAUDE.md`, postup do `know-how/`, číslo do `fakta.md`.
5. **Jednou týdně krátký úklid**: inbox roztřídit, katalog doplnit, zastaralá fakta označit. V boardu na to je knihovník.
6. **Hesla a klíče do báze nikdy nepatří.** Patří do konektorů Claude nebo do `.env`.
7. **Verzuj ji** (git nebo aspoň zálohu). Každou změnu jde vrátit.

## Jak to board používá

- Antikonzultant při napojení čte bázi jako podklady a do složky firmy převezme jen to, co board potřebuje (cíle, metriky, rozhodnutí, poučení). Odkud co je, píše do `napojeni.md`.
- Role při poradě čtou složku firmy. Když je složka uvnitř tvé báze, analytik a role si v ní můžou dohledat i `fakta.md` nebo `lide/` (jen čtení).
- Board do tvé báze mimo složku firmy nepíše. Návrhy změn (nové poučení, opravený fakt) dá do fronty.

## Zdroje
- Anthropic, Claude Code: Manage Claude's memory (CLAUDE.md a jak se načítá), https://code.claude.com/docs/en/memory, ověřeno 2026-12-18.
- Forte, T. (2022): Building a Second Brain. Atria Books (myšlenka externí paměti, třídění podle toho, k čemu je informace potřeba).
- Karpathy, A. (2025): LLM wiki (originály jako neměnná vrstva, poznámky jako jejich výtah, katalog souborů pro AI), https://gist.github.com/karpathy.
