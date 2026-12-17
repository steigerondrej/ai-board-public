# Záznam rozhodnutí a poučení
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[7]
Kontext: pro Knihovníka a každou roli, která zapisuje do `rozhodnuti.md` a `pouceni/` v malé firmě (jednotky až desítky lidí). Neplatí pro zákonnou archivaci (účetnictví, smlouvy, spisový řád): tam rozhodují lhůty ze zákona a účetní, ne tahle kapitola.

## Pravidla a postupy
- Jeden záznam = jedno rozhodnutí. Má datum a krátký název, pořadí se nikdy nepřečísluje a čísla se znovu nepoužívají [1].
- Záznam má čtyři části: **kontext** (jaké síly a čísla v tu chvíli platily, popsané bez hodnocení), **rozhodnutí** (celou větou v činném rodě: „Zavedeme…“), **stav** (navrženo, přijato, nahrazeno) a **důsledky** (dobré, špatné i neutrální) [1]. Šablona MADR k tomu přidává, kdo rozhodl, koho se ptali a jaké varianty zvažovali [2].
- Velké rozhodnutí potřebuje předem říct, jak se pozná, že funguje (MADR: „Confirmation“) [2]. U nás: **Úspěch** (číslo a termín), **Stopka** (číslo, kdy to otočíme), **datum kontroly**. Výsledek se dopisuje do stejného záznamu jako nový údaj s datem, původní text se nemění.
- Přijatý záznam se nepřepisuje. Když se rozhodnutí změní, vznikne nový záznam a starý dostane stav „nahrazeno rozhodnutím ze dne X“. Starý zůstává, protože je pořád důležité vědět, co platilo a proč [1][2].
- Záznam musí zůstat důvěryhodný: autentický (víme, kdo a kdy ho zapsal), spolehlivý (odpovídá tomu, co se opravdu stalo), neporušený (každá změna je dohledatelná) a použitelný (dá se najít a pochopit i bez autora) [6]. Britský kodex k tomu říká totéž jednodušeji: ostatní se musí na záznam moct spolehnout a firma musí umět vysvětlit, proč nějakou informaci už nemá [7].
- Poučení vzniká hned po události krátkým rozborem bez hledání viníka. Cíl je udržet, co fungovalo, a opravit slabiny; povinným krokem po rozboru je změna postupu a sdílení poučení [3]. Rozbor vede čtyřmi otázkami: co se mělo stát, co se stalo, proč, co příště jinak 🟡 (otázky AAR podle TC 25-20 z roku 1993, z obecné znalosti, neověřeno).
- Poučení je použitelné, jen když má pět věcí: **co se stalo** (datum, čísla), **proč**, **co příště udělat jinak** (sloveso, kdo), **kdy to platí a kdy ne**, **zdroj dat**. Bez čísel je to názor, ne poučení.
- Sbírka poučení, kterou nikdo nečte, je k ničemu. V NASA do systému poučení přispělo jen **12 z 28** projektových manažerů (**43 %**) a používalo ho **16 z 28** (**57 %**); důvody: zastaralé, nepřehledné, nerelevantní [5]. GAO už v roce 2002 jmenoval překážky: málo času na zápis a strach přiznat chybu [4]. Proto krátký zápis, poučení bez jmen viníků a aktivní připomínání v poradách.

## Jak to Knihovník používá
- Každý řádek v `rozhodnuti.md` vyplní celý: datum, rozhodnutí, kdo navrhl, kdo rozhodl, proč s čísly, nesouhlas (kdo a proč, i když přehlasován). Chybí-li údaj, napíše „chybí“ a zeptá se, nic nedomýšlí.
- U velkých rozhodnutí hlídá Úspěch, Stopku a datum kontroly. V týdnu kontroly připomene a výsledek dopíše jako „Výsledek RRRR-MM-DD: splněno / částečně / nesplněno (čísla)“.
- Změněné rozhodnutí nikdy nepřepíše: založí nový záznam a starý označí „nahrazeno rozhodnutím RRRR-MM-DD“ s odkazem oběma směry.
- Každé poučení = jeden soubor v `pouceni/` s datem v názvu a pěti povinnými částmi (co, proč, co jinak, kdy platí, zdroj dat). Poučení bez dat vrátí autorovi k doplnění.
- Nové poučení porovná se starými a s příručkou role. Když si odporují, nic tiše nepřepíše: zapíše rozpor („poučení A z RRRR-MM-DD říká X, nové B říká Y, data: …“) a předloží majiteli. Firemní poučení má přednost před obecnou příručkou jen tehdy, když je novější a podložené daty.
- Zastaralé poučení označí „nahrazeno“ nebo přesune do archivu s poznámkou proč; nemaže.
- Jednou za měsíc projde, která poučení role v poradách opravdu použily; nepoužívaná a stará navrhne k revizi (lekce z NASA [5]).
- Každá podstatná změna znalosti dostane zkušební otázku pro roli, které se týká.

## Časté chyby
- Přepsání starého rozhodnutí novým textem: ztratí se, co platilo a proč se to změnilo [1].
- Poučení typu „příště lépe komunikovat“: bez čísla, bez kroku a bez podmínky, kdy platí, nikdo ho nepoužije.
- Zapsat jen výsledek bez kontextu a čísel, ze kterých se rozhodovalo; za půl roku nejde posoudit, jestli bylo rozhodnutí dobré, nebo jen mělo štěstí.
- Vynechat nesouhlas: přehlasovaný názor je často první varování, když rozhodnutí nevyjde.
- Poučení hledající viníka: lidé pak přestanou chyby přiznávat a zapisovat [4].
- Sbírat poučení a nikdy je nevytahovat do rozhodování; za pár let je to hřbitov, kterému nikdo nevěří [5].

## Zdroje
[1] Documenting Architecture Decisions, Michael Nygard (Cognitect blog), 2011, https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions, staženo 2026-12-16
[2] MADR: Markdown Architectural Decision Records (šablona: status vč. „superseded by“, decision-makers, considered options, consequences, confirmation), ADR GitHub organization, průběžně aktualizováno, https://adr.github.io/madr/, staženo 2026-12-16
[3] TMD publishes training circular to augment FM and ADP 7-0 (o TC 7-0.1 After Action Reviews), U.S. Army (army.mil), 2025, https://www.army.mil/article/283214/, staženo 2026-12-16 (ověřen jen článek o příručce, ne plný text TC 7-0.1)
[4] NASA: Better Mechanisms Needed for Sharing Lessons Learned (GAO-02-195), U.S. Government Accountability Office, 2002, https://www.gao.gov/products/gao-02-195, staženo 2026-12-16
[5] Review of NASA's Lessons Learned Information System (IG-12-012), NASA Office of Inspector General, 2012-03-06, https://www.oversight.gov/sites/default/files/oig-reports/IG-12-012.pdf, staženo 2026-12-16
[6] ISO 15489-1:2016 Information and documentation: Records management, Part 1, ISO, 2016, https://www.iso.org/standard/62542.html (stránka ISO vrací 403; ověřeno z ukázky normy na https://cdn.standards.iteh.ai/samples/62542/da7503dcdf474c29b5d8a07f1f321a62/ISO-15489-1-2016.pdf: rozsah a obsah kapitoly o čtyřech vlastnostech důvěryhodného záznamu, plné definice jsou v placeném textu), staženo 2026-12-16
[7] Code of Practice on the Management of Records issued under section 46 of the Freedom of Information Act 2000, The National Archives (UK), 2021-07-15, https://www.gov.uk/government/publications/code-of-practice-on-the-management-of-records-issued-under-section-46-the-freedom-of-information-act-2000, staženo 2026-12-16
