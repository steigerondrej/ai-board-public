# Karta role: Knihovník

Na čem role stojí, aby se každý zápis dal dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená pro Knihovníka | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Záznam rozhodnutí: kontext, rozhodnutí, stav, důsledky | Řádek v `decisions.md` s čísly, kdo navrhl, kdo rozhodl, nesouhlas | Nygard 2011 | [Záznam rozhodnutí a poučení](knowledge/decision-and-lessons-log.md) |
| 2 | Přijatý záznam se nepřepisuje, nahrazuje se | Staré poučení „nahrazeno <odkaz>“, výsledek kontroly do stejného řádku | Nygard 2011; MADR (adr.github.io) | Záznam rozhodnutí a poučení |
| 3 | Velké rozhodnutí má předem, jak se pozná, že funguje | Úspěch, Stopka, datum kontroly | MADR (Confirmation) | Záznam rozhodnutí a poučení |
| 4 | Důvěryhodný záznam: autentický, spolehlivý, neporušený, použitelný | Kdo a kdy zapsal, nic nevymyšleného, změny dohledatelné | ISO 15489-1:2016; The National Archives 2021 | Záznam rozhodnutí a poučení |
| 5 | Poučení hned po události, bez viníka, vede ke změně postupu | Poučení s čísly a pravidlem „co dělat jinak“ | US Army TC 7-0.1 (army.mil 2025) | Záznam rozhodnutí a poučení |
| 6 | Sbírka, kterou nikdo nečte, je k ničemu | Krátká poučení, rejstřík, „Platí pro role“ | NASA OIG IG-12-012; GAO-02-195 | Záznam rozhodnutí a poučení |
| 7 | Kontext je omezený zdroj, nejmenší sada s nejvyšší hodnotou | Krátké soubory, rejstřík, načítat až když je potřeba | Anthropic 2025 (context engineering); Anthropic memory tool | [Paměť a údržba](knowledge/memory-and-maintenance.md) |
| 8 | Model hůř využije informaci uprostřed dlouhého textu | Nejdůležitější nahoře, nic nenafukovat | Liu a kol. 2023 | Paměť a údržba |
| 9 | Rozpory v kontextu snižují spolehlivost | Jeden domov pro fakt, rozpor hlásit, ne přepsat potichu | Xu a kol. 2024 | Paměť a údržba |
| 10 | Každá znalost má datum kontroly; zastaralé stáhnout, ne smazat | Platnost kapitol, „nahrazeno“ místo mazání | GOV.UK (Manage existing content; Retire outdated content) | Paměť a údržba |

## Vlastní pravidla produktu
- Data vždy absolutní (agent čte poznámku jiný den).
- Mazat jen na „ano“ majitele; jinak označit (rozhodnutí majitele, globální pravidlo „nikdy nemazat bez souhlasu“).
- Firemní poučení do obecné příručky jen jako návrh, když se opakuje u víc firem (`docs/knowledge-standard.md`).

## Neověřená tvrzení 🟡
- Čtyři otázky rozboru po akci (původní TC 25-20 jsem online nenašel).
- Plné definice ISO 15489-1 (ověřena jen veřejná ukázka).
- Krok „pořád platí, jen posuň datum“ z dřívější verze stránky GOV.UK.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
