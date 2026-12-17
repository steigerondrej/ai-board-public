# Kvalita v provozu

Zkouška říká, že role obor umí. Tyhle pojistky hlídají, že ho dobře používá i v ostrém provozu, a že se z chyb učí.

| Pojistka | Kdy | Kdo | Výstup |
|---|---|---|---|
| 1. Kontrolor | po každém výstupu role | Kontrolor (jiný model než autor) | vráceno / prošlo / prošlo s ⚠️ |
| 2. Zacyklení | během práce role | pravidlo v mandátu | „chybí: …“ místo improvizace |
| 3. Palec dolů | kdykoli | majitel | jedna věta k výstupu |
| 4. Retro | po každé poradě a po každém vráceném rozhodnutí | Retro (nezávislá role) | `retro.md`, nejvýš 5 změn |
| 5. Skóre rolí | měsíčně | Knihovník | `skore.md`, mimořádné zkoušky |
| 6. Člověk zvenku | kvartálně, volitelně | odborník z oboru | nové otázky do zkoušek |

## 1. Kontrolor

**Vstup:** výstup role, datový balík, `rozhodnuti.md` a `pouceni/` firmy. Nevidí, jak role uvažovala.

**Šest kontrol**, každá ano/ne s jednou větou důvodu:

| # | Kontrola | Neprojde, když… |
|---|---|---|
| 1 | Zdroje | doporučení stojí na oborovém tvrzení bez zdroje a bez 🟡 |
| 2 | Čísla | číslo není v datovém balíku, nebo je spočítané jinak |
| 3 | Mandát | role radí nebo jedná mimo svůj obor |
| 4 | Paměť firmy | návrh odporuje rozhodnutí nebo poučení firmy a nemá nový argument |
| 5 | Konkrétnost | chybí co, kdo, kdy, za kolik; u velké věci Úspěch a Stopka |
| 6 | Komunikace | přes strop délky, vata, nebo souhlas s majitelem bez vlastních dat (papouškování) |

**Následek:** neprojde → jednou zpět roli s důvody. Neprojde ani podruhé → jde dál s ⚠️ a důvodem, započítá se do skóre role a do retra.

## 2. Zacyklení

V mandátu každé role: když třikrát po sobě narazí na stejnou překážku (chybí přístup, data, nástroj), přestane, napíše „chybí: …“ a pokračuje bez toho. Automatický hlídač až podle potřeby.

## 3. Palec dolů od majitele

Majitel může u kteréhokoli výstupu napsat „👎 + jedna věta“ (třeba „zbytečně dlouhé“, „tohle už jsme zamítli“, „číslo nesedí“). Ukládá se do `<firma>/porady/<datum>/zpetna-vazba.md` a retro s tím musí pracovat. Je to nejlevnější zdroj kalibrace.

## 4. Retro

**Kdo:** samostatná role Retro, jiným modelem než board, v čistém kontextu. Nemá žádný zájem obhajovat výstupy porady.

**Kdy:** po každé poradě a po každém rozhodnutí Chief of Staff, které majitel vrátil.

**Vstup:** všechny soubory porady (datový balík, stanoviska specialistů i boardu, nálezy kontrolora, syntéza, rozhodnutí majitele, palce dolů), u proaktivity záznam hlídače a rozhodnutí.

**Postup a výstup** (`<firma>/porady/<datum>/retro.md`, nejvýš 60 řádků):

```
# Retro <datum>

## Výsledek (1 řádek)
Rozhodnuto 3 z 4 bodů, 1 spor šel majiteli, majitel opravil 1 číslo.

## Kde to stálo nejvíc (max. 3)
- <role>: <co dělala>, <čas nebo rozsah>

## Zbytečná práce
- <role>: <co dělala zbytečně> (např. četla stejný soubor dvakrát, počítala číslo, které už bylo v balíku)

## Chyceno pozdě
| Nález (kontrolor / majitel) | Kdo to mohl chytit dřív | Proč nechytil |
|---|---|---|

## Změny (max. 5, nejcennější první)
1. Co: <přesná věta do mandátu / kapitola / nová otázka do zkoušky / poučení firmy>
   Kam: <repo: roles/<role>/… | firma: pouceni/<RRRR-MM-tema>.md>
   Důkaz: <soubor porady, nález, palec dolů>
   Co to ušetří: <jedna věta>
```

**Pravidla retra:**
- Jen to, co porada ukazuje. Tvrzení bez důkazu v souborech se vynechá.
- **Když porada šla dobře, napíše to jednou větou a nenavrhuje nic.**
- Nehodnotí obsah rozhodnutí majitele, jen práci rolí.

**Co se stane se změnami:**
- *Poučení firmy* zapíše knihovník rovnou do `<firma>/pouceni/` (jeden soubor na poučení).
- *Změna role* (mandát, příručka, otázka do zkoušky) jde jako návrh do `roles/<role>/navrhy/` a do provozu až po zkoušce.
- Majitel vidí z retra jen 3 řádky v týdenním souhrnu, a to jen když jsou navržené změny.

## 5. Skóre rolí

Knihovník jednou měsíčně spočítá do `<firma>/skore.md`:

| Role | Výstupů | Vráceno kontrolorem | 👎 majitele | Doporučení přijatá | Vyhodnocená (Úspěch/Stopka) | Splněno | Částečně | Nesplněno | Poslední chyba |
|---|---|---|---|---|---|---|---|---|---|

**Kdy se role znovu zkouší mimořádně:**
- kontrolor vrátil víc než **20 %** jejích výstupů za měsíc, nebo
- má **2 a víc** palců dolů za stejnou věc, nebo
- z aspoň 5 vyhodnocených doporučení je víc než **40 %** nesplněných.

Mimořádná zkouška = běžná zkouška + otázky postavené přímo na chybách z provozu.

## 6. Člověk zvenku

Jednou za kvartál (volitelně) projde odborník jednu oblast, třeba reklamní účet nebo účetní uzávěrku. Jeho zjištění se porovnají s tím, co říkal board. Co board přehlédl, jde do zkoušky jako nová otázka a do poučení firmy.
