# Průběžné učení rolí

Příručka napsaná jednou zastará. SEO, reklamní platformy a AI se mění po měsících, daně a právo s každou novelou. Proto má každá role pravidelný rytmus učení a změna znalostí jde do provozu až po zkoušce.

## Rytmus podle rychlosti oboru

| Rychlost | Obory (příklady) | Jak často se zdroje procházejí | Platnost kapitoly |
|---|---|---|---|
| **Rychlé** | Reklamní platformy, SEO a AI vyhledávání, AI nástroje | týdně | 3 měsíce |
| **Střední** | Konverze a web, kreativa, měření, procesy, produkt | měsíčně | 6 měsíců |
| **Pomalé** | Finance, reporting, daně a právo | čtvrtletně + při každé novele | 12 měsíců |

Rytmus role je v hlavičce jejího `zdroje.md`.

## Odkud se role učí

1. **Primární zdroje** (úroveň 1): changelogy a nápovědy platforem, oficiální blogy, sbírka zákonů, regulátoři.
2. **Otevřené knihovny skillů a playbooků** (úroveň 2): veřejné sbírky postupů pro AI agenty s licencí MIT a podobnými. Bereme je jako dobrý výchozí materiál, ne jako pravdu:
   - každé tvrzení, které převezmeme, ověříme proti primárnímu zdroji, nebo ho označíme 🟡,
   - hlídáme, pro jaký kontext jsou psané (B2B, SaaS, e-shop…), a do kapitoly to zapíšeme,
   - v `zdroje.md` vedeme verzi (datum, commit), ze které jsme vycházeli, a sledujeme jejich novinky,
   - licenci a autora zapíšeme do `THIRD_PARTY.md` (podmínka licence MIT, a u produktu nutnost).
3. **Akademický výzkum** (úroveň 2), hlavně **MIT**: Sloan School of Management a MIT Sloan Management Review (řízení, strategie, marketing, finance), Initiative on the Digital Economy (AI a produktivita, digitální trhy), Center for Information Systems Research (IT a data ve firmách), CSAIL (AI). Rešeršista u každé role čtvrtletně projde, co tam k jejímu oboru vyšlo. Výzkum bereme jako silný argument, ne jako pravidlo: do kapitoly patří i vzorek, obor a rok, a kdy závěr pro malou firmu neplatí.
4. **Praxe:** mezery, na které role narazí při práci, a zjištění z retra a kontrolora.

## Jak jedno kolo učení probíhá

0. **Kdo je na řadě:** skill `kolo-uceni` (naplánovaná úloha jednou týdně) spustí `scripts/kolo_uceni.py splatne`: role, které jsou podle rytmu po termínu nebo mají kapitolu po platnosti. Nejvýš 3 role a 1 zkouška za kolo, zbytek příště.
1. **Rešeršista** (naplánovaná úloha podle rytmu role) projde `zdroje.md` od posledního kola a ke každé novince napíše: *mění příručku / doplňuje / neovlivňuje*, se zdrojem a datem.
2. Co mění nebo doplňuje příručku, uloží jako návrh do `roles/<role>/navrhy/`.
3. **Knihovník** návrhy sloučí, upraví kapitolu a ke každé podstatné změně **přidá otázku do zkoušky** (typ A nebo B), aby nová znalost byla ověřená.
4. **Zkouška** role. Projde: změna jde do provozu, záznam do `changelog.md`. Neprojde: zůstává stará verze a návrh se vrací k přepracování.
5. **Souhrn pro majitele** jednou měsíčně, 1 obrazovka: co se v oborech změnilo a co to znamená pro firmu. Jen věci, které mění doporučení.

## Pojistky

- Kapitola po platnosti se v odpovědích role označí ⚠️, dokud ji rešeršista neověří.
- Rešeršista nic nemění přímo. Jen navrhuje. Do příručky zapisuje knihovník, do provozu pouští zkouška.
- Když rešeršista dvě kola po sobě nic nenajde v rychlém oboru, je podezřelý zdroj, ne obor: knihovník zkontroluje, jestli `zdroje.md` pořád ukazuje na místa, kde se novinky opravdu objevují.
