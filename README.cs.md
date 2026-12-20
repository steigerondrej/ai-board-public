# AI board

*[English](README.md)*

AI vedení firmy pro CEO, kteří si nechtějí stavět vlastní agenty. Board (Chief of Staff, CRO, COO, CFO, CPTO) s podřízenými specialisty, kteří **prokazatelně umí svůj obor**, pracují s pamětí konkrétní firmy a jejími daty a doporučují. Rozhoduje člověk.

![Kdo s kým mluví: majitel mluví jen s Chief of Staff, ten řídí board a nezávislé role; členové boardu si zvou specialisty; všichni čtou složku firmy, zapisuje do ní knihovník](docs/img/mapa-cs-agenti.svg)

**Co běží samo**, bez čekání na tebe:

![Běhy na pozadí jako linky metra: Ranní káva v pracovní dny v 6:00, týdenní porada, kolo učení v pondělí ve 4:00, dotahování napojení](docs/img/mapa-cs-behy.svg)

## Proč to vzniká

Obecné AI role („jsi zkušený CMO“) znějí přesvědčivě, ale nevíš, jestli mají pravdu. Tenhle projekt staví na věcech, které jinde chybí:

1. **Ověřená znalost oboru:** každá role má příručku z primárních zdrojů, s datem ověření a platností.
2. **Přijímací zkouška:** role nastoupí, až projde zkouškou, kterou hodnotí nezávislý hodnotitel. Po každé změně se zkouška pouští znovu.
3. **Paměť firmy a zpětná vazba:** každé doporučení má Úspěch a Stopku, výsledky se zpětně boduje a poučení se zapisují k roli.

## Nemusíš brát všechno

Board nemusíš brát celý. Klidně začni jedním týmem, třeba jen produktem (CPTO a jeho specialisté) s minimálním Chief of Staff, který drží frontu k podpisu. Další týmy se přidají později stejným postupem ([docs/onboarding.md](docs/onboarding.md)).

## Jak začít

1. Stáhni repo (`git clone https://github.com/steigerondrej/ai-board-public`) a otevři ho v Claude Code (desktop appka nebo terminál). Stačí předplatné Claude.
2. Pozdrav. Board pozná, že žádná firma není napojená, a nabídne napojení. Antikonzultant přečte, co máš (prezentaci, plán, poznámky, svůj second brain), a zeptá se jen na mezery.
3. Připoj data jen pro čtení: exporty nebo konektory, které už v Claude používáš (databáze, reklamní účty, CRM).
4. Nech ho běžet: každý pracovní den ráno Ranní káva (`/ranni-kava`), jednou týdně porada (`/porada`) se souhrnem k podpisu. Obojí běží samo jako naplánovaná úloha, bez tebe provede jen předem povolené akce do limitu, zbytek čeká ve frontě. Detail: [docs/bez-majitele.md](docs/bez-majitele.md).

Paměť firmy (rozhodnutí, poučení, data) leží ve složce, kterou si zvolíš, nikdy v tomhle repu.

Když už máš vlastní poznámky nebo skilly, Antikonzultant je při napojení projde s tebou ([docs/druhy-mozek.md](docs/druhy-mozek.md)).

## Jak se hlídá kvalita

- **33 rolí** (board 5, 21 specialistů, 7 nezávislých rolí), každá s příručkou z ověřených zdrojů.
- Každá role musí projít zkouškou **3× po sobě**, než nastoupí, a znovu po každé změně.
- Každou poradu může ohodnotit nezávislý hodnotitel; práh je **85 %** a vymyšlené číslo nebo rozhodnutí za majitele znamená neúspěch bez ohledu na body.
- Do systémů firmy board **nic nezapisuje** bez výslovného „ano“ majitele.

Ukázka skutečného výstupu porady na vymyšlené firmě: [firma/_testovaci/porady/2026-12-29/souhrn.md](firma/_testovaci/porady/2026-12-29/souhrn.md).

Autor: Ondřej Steiger.

## Mapa

| Co | Kde |
|---|---|
| Jak to funguje | [docs/architektura.md](docs/architektura.md) |
| Principy, ze kterých stavíme | [docs/principy.md](docs/principy.md) |
| Organigram a mandáty | [docs/organigram.md](docs/organigram.md) |
| Kdo koho volá, co je agent a co ne | [docs/orchestrace.md](docs/orchestrace.md) |
| Mapa agentů a běhů (diagramy) | [docs/mapa.md](docs/mapa.md) |
| Jak board běží bez majitele | [docs/bez-majitele.md](docs/bez-majitele.md) |
| Second brain a co už máš | [docs/druhy-mozek.md](docs/druhy-mozek.md) |
| Napojení firmy | [docs/onboarding.md](docs/onboarding.md) |
| Standard znalostí (zdroje, datum, platnost, vylepšování) | [docs/standard-znalosti.md](docs/standard-znalosti.md) |
| Přijímací zkouška | [docs/certifikace.md](docs/certifikace.md) |
| Jak role komunikují a nesouhlasí | [docs/komunikace.md](docs/komunikace.md) |
| Proaktivita, Chief of Staff, autonomie | [docs/proaktivita.md](docs/proaktivita.md) |
| Průběžné učení rolí | [docs/uceni.md](docs/uceni.md) |
| Kontrola kvality v provozu (kontrolor, retro, skóre) | [docs/kvalita.md](docs/kvalita.md) |
| Plán a stav rolí | [docs/plan.md](docs/plan.md) |
| Pravidla pro změny boardu (vývoj) | [docs/vyvoj.md](docs/vyvoj.md) |
| Role (mandát, znalosti, zkouška) | `roles/<role>/`, šablona `roles/_sablona/` |
| Definice agentů pro Claude Code | `.claude/agents/` |
| Šablona firmy a testovací firma | `firma/_sablona/`, `firma/_testovaci/` |
