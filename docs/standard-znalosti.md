# Standard znalostí

Jak musí vypadat příručka každé role, aby se na ni dalo spolehnout, a jak se udržuje aktuální.

## Hierarchie zdrojů

| Úroveň | Co | Příklad | Smí stát samo? |
|---|---|---|---|
| **1. Primární** | Oficiální dokumentace platformy, zákon, vyhláška, regulátor, standard | Nápověda Google Ads, Meta Business Help, zákon o DPH (zakonyprolidi.cz), ČNB, ČSÚ | Ano |
| **2. Odborná praxe** | Uznávaní praktici a odborné knihy se jménem autora, studie s metodikou | Kniha nebo článek konkrétního autora, benchmark s uvedeným vzorkem | Ano, s autorem a rokem |
| **2. Akademický výzkum** | Výzkum univerzit s metodikou: hlavně **MIT** (Sloan School of Management a MIT Sloan Management Review, Initiative on the Digital Economy, Center for Information Systems Research, CSAIL), dále Stanford, Harvard Business School | Studie o dopadu AI na práci, o cenotvorbě, o řízení týmů | Ano, se vzorkem a kontextem; jedna studie není pravidlo |
| **2. Otevřené knihovny** | Veřejné sbírky skillů a playbooků pro AI agenty (licence MIT a podobné) | Sbírky marketingových, produktových a finančních skillů | Ano, s kontextem, pro který jsou psané; tvrzení měnící rozhodnutí ověřit úrovní 1 |
| **3. Obecná znalost modelu** | Co model umí sám | | Jen s označením „🟡 z obecné znalosti, neověřeno“ |
| **Zakázané** | Wikipedia, anonymní blogy bez autora, marketingové texty prodejců vydávané za fakta | | Ne |

## Kapitola příručky

Každá kapitola v `roles/<role>/znalosti/` má hlavičku:

```
# <Téma>
Ověřeno: RRRR-MM-DD · Platnost: 3 / 6 / 12 měsíců · Zdroje: [1], [2]
Kontext: pro koho to platí (B2C, B2B, nábor lidí, malá firma…) a kdy to neplatí
```

- **Platnost** podle rychlosti oboru: reklamní platformy 3 měsíce, marketingové postupy 6 měsíců, daně a právo 12 měsíců nebo do další novely.
- **Kontext** povinně. Rada pro B2B SaaS a rada pro nábor brigádníků se mohou přímo vylučovat.
- Každé tvrzení, které by mohlo změnit rozhodnutí, má u sebe číslo zdroje.
- Na konci kapitoly **„Časté chyby“**: co v oboru lidé (a modely) dělají špatně. Z nich se píšou otázky do zkoušky.

## Kde si role znalosti vylepšuje

Rytmus, rešeršista a celé kolo učení: [uceni.md](uceni.md). Ve zkratce:

Každá role má `roles/<role>/zdroje.md`: kde v jejím oboru vycházejí novinky (changelog platformy, oficiální blog, sbírka zákonů, odborný zdroj). Role:

1. **Při práci:** když narazí na kapitolu po platnosti, nebo na otázku, kterou příručka nepokrývá, ověří to v `zdroje.md` na webu a ve výstupu napíše, že šlo o ověření mimo příručku.
2. **Navrhne změnu:** do `roles/<role>/navrhy/RRRR-MM-DD_tema.md` (co změnit, zdroj, proč). Sama příručku nepřepisuje.
3. **Knihovník** jednou týdně projde návrhy a kapitoly po platnosti, připraví změnu příručky a pustí zkoušku role. Projde-li, změna jde do provozu a zapíše se do `changelog.md`. Neprojde-li, zůstává stará verze.

## Karta role

Každá role (člen boardu, specialista, nezávislí i služby) má `roles/<role>/karta.md`: přehled principů, které používá, ke každému zdroj a kapitolu, zvlášť vlastní pravidla produktu (co nejsou zdroje, ale naše rozhodnutí) a seznam neověřených tvrzení. Karta je čitelná pro člověka bez znalosti AI. Bez karty role nejde ke zkoušce. Knihovník ji aktualizuje při každé změně příručky.

V provozu to funguje dvojím způsobem:
- **Ve výstupu:** každé doporučení cituje princip a zdroj („podle RAPID má každé rozhodnutí jednoho rozhodujícího [Bain 2023]“).
- **Na kartě:** majitel si kdykoli dohledá, odkud role čerpá a co je jen náš předpoklad.

## Poučení firmy jsou jinde

Co se naučila konkrétní firma (její audit, její chyby, její zamítnutá rozhodnutí), nepatří do příručky role, ale do `<firma>/pouceni/` (jeden soubor na poučení, řádek „Platí pro role“; rejstřík v `pouceni/README.md`). Příručka je stejná pro všechny firmy. Když se stejné poučení opakuje u víc firem, knihovník navrhne převést ho do příručky jako obecné pravidlo.
