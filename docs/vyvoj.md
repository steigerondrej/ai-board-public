# Vývoj boardu: pravidla pro změny rolí, zkoušek a scénářů

Platí, jen když měníš samotný board (role, příručky, zkoušky, scénáře, skripty). Pro provoz na firmě platí `CLAUDE.md` v kořeni repa.

Repo je **produkt**: role, jejich znalosti a zkoušky. Neobsahuje data ani poučení žádné skutečné firmy. Skutečná firma se připojuje cestou ke své složce (viz `docs/architektura.md`).

## Než cokoli změníš
- Přečti `docs/principy.md` a `docs/plan.md`.
- Zkoušky pouštíš skriptem `scripts/zkouska.py`, porady na testovací firmě `scripts/porada_test.py` a kontrolu porady `scripts/kontrola_porady.py`.
- Na roli pracuj podle `roles/_sablona/` a standardu v `docs/standard-znalosti.md`.

## Pravidla
- **Role se staví jedna po druhé s majitelem.** Návrh mandátu, příručky a zkoušky nejdřív ukaž, pak zapiš.
- **Každá role má kartu** (`roles/<role>/karta.md`): principy, zdroje, vlastní pravidla produktu a neověřená tvrzení. Při změně příručky ji aktualizuj.
- **Znalost bez zdroje nepatří do příručky.** Zdroje úrovně 1 a 2, nikdy Wikipedia. Co je z obecné znalosti modelu, označ 🟡.
- **Změna role = záznam v `changelog.md` a nová zkouška.** Bez prošlé zkoušky se změna nepovažuje za hotovou.
- **Do repa nepatří nic firemního:** jména lidí, čísla, přístupy, poučení konkrétní firmy. Ty patří do složky firmy mimo repo. Výjimka: vymyšlená `firma/_testovaci/`.
- **Žádné zápisy do externích systémů** z rolí bez výslovného „ano“ majitele.
- Česky, normální mluvená čeština, bez dlouhé pomlčky.
- Definice agentů v `.claude/agents/<role>.md` se generují ze šablony `roles/_sablona/agent.md`. Odkazují na soubory role, obsah nekopírují.
- **Veřejná kopie:** `steigerondrej/ai-board-public` je jen obsah bez historie vývoje. Aktualizuje se `python3 scripts/zverejnit.py "co se změnilo"` po commitu a s vědomím majitele produktu. Do verzovaných souborů proto nikdy nic firemního ani interního (historie soukromého repa ven nejde, obsah ano).
