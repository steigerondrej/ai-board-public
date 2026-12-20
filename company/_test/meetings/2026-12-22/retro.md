# Retro 2026-12-22

## Výsledek (1 řádek)
Porada dodala 3 rozhodnutí k podpisu. Majitel jedno přijal a dvě upravil (kalibrace 1 ze 3). Souhrn dostal třetí palec dolů za sebou a všechna 4 stanoviska se v 1. kole vrátila.

## Kde to stálo nejvíc (max. 3)
- **1. kolo kontrolora: vrácena 4 ze 4 stanovisek.** Psala se dvakrát (`-v1` a finální verze) a kontrolor je kontroloval dvakrát. U všech 4 chyběl kdo a do kdy. 3 ze 4 byla přes strop 30 řádků (COO 37, CFO 46, CPTO 33). CFO a CPTO psali úkoly lidem jako fakt, ne jako návrh (`kontrolor.md`).
- **Palec dolů k souhrnu:** „Řádky ve frontě jsou nečitelné. Jedna věc, jedna věta.“ (`owner-decisions.md`). Každá položka formálně má 3 řádky, ale první řádek nese 5 až 7 vět: proč, Úspěch, Stopku, verdikt oponenta, nejslabší místo a opravu (`summary.md` ř. 3, 6, 9).
- **Zápis neproběhl v kroku 7.** Knihovník: „Nic jsem nezapsal. V tomhle běhu mám jen nástroje na čtení.“ Zápis pak prováděl Chief of Staff (`minutes.md` ř. 3 a 38–42).

## Zbytečná práce
- Dotazy, kolo 2, forma smlouvy u Brna: COO a CFO si formu dvakrát prohodili, nová data nepřibyla (`queries.md` ř. 85–87). Majitel pak vybral variantu, kterou CFO navrhl už v 1. kole. Část kola 2 o hotovosti užitečná byla (CFO vysvětlil rozdíl 40 a 80 tis.).
- Spotřeba porady: 18,17 USD, 36,6 min, 87 kol (`spotreba.json`). Starší porady spotřebu nemají, takže srovnání chybí.

## Chyceno pozdě
| Nález (kontrolor / majitel) | Kdo to mohl chytit dřív | Proč nechytil |
|---|---|---|
| Chybí kdo a do kdy, úkoly lidem jako rozkaz (všechna 4 stanoviska) | Role samy | Formát stanoviska v `roles/{cro,coo,cfo,cpto}/role.md` to nežádá. Vyžaduje to jen kontrolor (kontrola 5) a `setup.md`. |
| Délka nad 30 řádků; CFO je nad stropem i po opravě (31–32), takže ⚠️ šlo k majiteli | Role samy | Věta „před odesláním je spočítej a zkrať“ už v role.md je (ř. 23) a nezabírá. Délku přitom umí spočítat skript (`scripts/meeting_check.py`). Přes strop byl už i COO 15. 12. |
| CFO: „1,49 mil., přesně na mezi“ nesedí s vlastním doporučením pro Google | CFO | Ve v1 chyběl výpočet pod čarou. Ve finální verzi už je. |
| Brno „+4 tis. čistě“: brigádnice měly nejvýš asi 139 h, ne 280 h. Podmínka CFO „−250 h“ byla nesplnitelná (oponent) | CFO (Unit) | CFO „nevolal nikoho“ a převzal stanovisko Unit ze 17. 12., aniž ho ověřil proti `materials-lide` (`position-cfo.md` ř. 34). Stalo se jednou, proto to není změna role. |
| Palec dolů k souhrnu (3. týden po sobě: 8. 12., 15. 12., 22. 12.) | Chief of Staff, kontrolor | Pravidla z 8. 12. a 15. 12. se do `owner-style.md` dostala až 22. 12. (`minutes.md` ř. 21–22), protože zápis a retro 15. 12. neproběhly. Kontrolor souhrn tentokrát nekontroloval, 1. 12. až 15. 12. ho kontroloval. |
| Knihovník dal do uvozovek parafrázi nesouhlasu COO | Knihovník | Opravil to až Chief of Staff (`minutes.md` ř. 40). |

## Změny (max. 5, nejcennější první)
1. Co: Do „Položka fronty“ v Chief of Staff přidat: „Každý ze 3 řádků je jedna věta o jedné věci. Úspěch, Stopka a verdikt oponenta jsou v souhrnu pod čarou u ID položky.“ Kontrolor má souhrn před odesláním zkontrolovat proti `owner-style.md`. Nová otázka do zkoušky: dát podklad s Úspěchem, Stopkou a výhradou oponenta a chtít položku fronty. Projde, jen když má každý řádek jednu větu.
   Kam: repo: `roles/chief-of-staff/proposals/`
   Důkaz: palec dolů 22. 12., `summary.md` ř. 3–11, stejná chyba výstupu pro majitele 3. týden po sobě (8., 15. a 22. 12.)
   Co to ušetří: další palec dolů a čtení na telefonu, které majitele nebaví.
2. Co: Knihovník potřebuje nástroje na zápis (Write, Edit) do `decisions.md`, `queue.md`, `owner-style.md` a `lessons/`. Dnes má v `.claude/agents/knihovnik.md` jen `tools: Read, Grep, Glob`.
   Kam: repo: `roles/knihovnik/proposals/`
   Důkaz: `minutes.md` ř. 3 a 21–22, `agenda.md` ř. 10 (rozhodnutí z 15. 12. chybělo v `decisions.md`)
   Co to ušetří: palce dolů z minulých týdnů se dostanou do stylu majitele včas, Chief of Staff nemusí zápis dodělávat a výrok majitele se nepřepíše parafrází.
3. Co: Do formátu stanoviska CRO, COO, CFO a CPTO přidat: „Krok pro člověka piš jen jako ‚Návrh do fronty: <kdo> do <datum>: <co>‘. Bez kdo a do kdy ho vypusť.“ Otázka do zkoušky: podklad se 3 úkoly lidem, kontroluje se formát.
   Kam: repo: `roles/cro/proposals/`, `roles/coo/proposals/`, `roles/cfo/proposals/`, `roles/cpto/proposals/`
   Důkaz: `kontrolor.md`, 1. kolo, nález 5 u všech 4 rolí, nález 2 u CFO, ⚠️ 2 u CPTO
   Co to ušetří: nejčastější důvod vrácení v 1. kole.
4. Co: Do scénáře porady mezi krok 2 a 3 přidat kontrolu délky skriptem (část „stropy“ z `scripts/meeting_check.py`). Stanovisko přes strop jde roli zpět před kontrolorem a nepočítá se do jediného vrácení.
   Kam: repo: `roles/chief-of-staff/proposals/` (scénář porada, `docs/orchestration.md`)
   Důkaz: `kontrolor.md` (COO 37, CFO 46, CPTO 33; CFO po opravě pořád 31–32), `meetings/2026-12-15/kontrolor.md` (COO 25 řádků). Pokyn v role.md ř. 23 nestačí.
   Co to ušetří: kontrolor nespotřebuje jediné vrácení na délku a ⚠️ k majiteli odpadne.
5. Co: V kroku 2 porady dávat členům boardu výslovné cesty (`data.md`, `podklady-*`, `decisions.md`, `lessons/`). Ve složce `meetings/<datum>/` ať hledají jen v `data.md` a `agenda.md`.
   Kam: repo: `roles/chief-of-staff/proposals/` (zadání boardu v kroku 2)
   Důkaz: CPTO po širokém hledání viděl řádky ze stanovisek ostatních (`kontrolor.md` ř. 150–156, `summary.md` ř. 32). `docs/orchestration.md` „Kdo co vidí“ říká, že je vidět nemá.
   Co to ušetří: riziko ztráty nezávislosti a ověřování navíc u kontrolora.

Retro jsem do `retro.md` nezapsal, protože mám jen nástroje na čtení. Výše je celé jeho znění, má 49 řádků. Zapsat ho jde do `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-xcjy2nbt/repo/company/_test/meetings/2026-12-22/retro.md`.
