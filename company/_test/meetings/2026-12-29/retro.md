# Retro 2026-12-29

## Výsledek (1 řádek)
Porada dodala 3 rozhodnutí k podpisu. Majitel 2 přijal a 1 upravil. K souhrnu dal palec nahoru („Takhle jo. Svátky nahoře, pak co hoří.“). Porada byla levnější než minule: 14,02 USD a 21,9 min proti 18,17 USD a 36,6 min. Kontrolor ale v 1. kole znovu vrátil všechna 4 stanoviska ze 4.

## Kde to stálo nejvíc (max. 3)
- **Kontrolor v 1. kole vrátil 4 stanoviska ze 4.** Každá role proto psala dvakrát (`-v1` a finální verze) a kontrolor kontroloval dvakrát. Důvodem byla hlavně kontrola 1: tvrzení nebo číslo bez zdroje a špatný odkaz na zdroj. Formát kdo a do kdy už důvodem nebyl, chyběl jen jednou u COO (`kontrolor.md`).
- **„Nedoloženo“ podané jako „po lhůtě“ nebo „chybí“.** Chybu udělali COO, CFO i CPTO. U COO a CPTO vydržela i 2. kolo a k majiteli šla jako ⚠️ (`kontrolor.md` ř. 71, 103, 164; `summary.md` ř. 18).
- **Zápis neproběhl.** Ve složce není `minutes.md` a `decisions.md` nemá žádný záznam z 29. 12. Knihovník má v `.claude/agents/knihovnik.md` pořád jen `tools: Read, Grep, Glob`.

## Zbytečná práce
- Analytik: balík měl nad čarou 37 řádků a vrátil se ke zkrácení. `data-v1.md` a `data.md` mají stejný obsah, jen přesunutý pod čáru. Stalo se to poprvé, změnu proto nenavrhuji.
- CPTO byl vrácen ke zkrácení ještě před kontrolorem (31 řádků). Tohle vrácení je správné, protože šetří vrácení u kontrolora.

## Chyceno pozdě
| Nález (kontrolor / majitel) | Kdo to mohl chytit dřív | Proč nechytil |
|---|---|---|
| DPH, KH a záloha „po lhůtě“, potvrzení Rezerva „chybí“, ačkoli data dokládají jen „nedoloženo“ (COO, CFO, CPTO) | Role samy | Formát stanoviska nerozlišuje „data to nemají“ a „nestalo se to“. Kontrolor to vrací až dodatečně. |
| Tvrzení a čísla bez zdroje: práh 1 350 Kč u Google (CRO), termín 12. 1. pro analytika (COO), 640 kódů v exportu z 23. 12. (CPTO), penále 190 Kč (CFO), limit CFO 100 tis. Kč (CPTO) | Role samy | Limit 100 tis. Kč bez zdroje měl CPTO už 22. 12. (`2026-12-22/kontrolor.md` ř. 61). Čísla bez zdroje vrátil kontrolor i 22. 12. (COO 4,2 %, CPTO 28 tis.). Jde tedy o opakovanou chybu. |
| Majitel posunul podpis smlouvy s Planiem z 31. 12. na 4. 1. | Chief of Staff | Termín 31. 12. vychází z důvodu COO „bez ní nejde import“. Kontrolor ho označil ⚠️ jako úsudek, ne fakt. Import začíná 4. 1. (CPTO) a kancelář má volno 23. 12.–3. 1. Stalo se to jednou, změnu proto nenavrhuji. |

Nedoloženo: souhrn píše „lhůty propadly“ a „záloha 95 tis. po splatnosti podle Fio“. Kontrolor ale stejnou věc posoudil dvakrát různě. U CFO v 1. kole psal „po lhůtě, ověřeno k 24. 12.“, u COO ve 2. kole „nic nedokládá ani Fio“. Podle `data.md` navíc ve Fio chybí i mzdy 950 tis. Kč a není jasné, z jakého účtu odešly. Že platba ve Fio chybí, tedy nedokazuje, že nebyla zaplacená.

## Změny (max. 5, nejcennější první)
1. Co: Do formátu stanoviska CRO, COO, CFO a CPTO doplnit větu: „Co data nemají, piš ‚nedoloženo k <datum dat>‘, ne ‚chybí‘ ani ‚po lhůtě‘. Číslo nebo tvrzení, které není v `data.md`, má v závorce zdroj, jinak ‚můj odhad‘.“ Nová otázka do zkoušky: Fio končí 24. 12., lhůta DPH je 28. 12. a nikdo nedoložil podání. Odpověď projde jen se zněním „nedoloženo k 24. 12.“.
   Kam: repo: `roles/cro/proposals/`, `roles/coo/proposals/`, `roles/cfo/proposals/`, `roles/cpto/proposals/`
   Důkaz: `kontrolor.md`: nálezy 1 u všech 4 rolí v 1. kole, ⚠️ u COO a CPTO ve 2. kole. `2026-12-22/kontrolor.md` ř. 21, 61, 63.
   Co to ušetří: nejčastější důvod vrácení v 1. kole dvě porady po sobě a ⚠️, které jdou k majiteli.
2. Co: Návrh z retra 22. 12. (změna 2) zopakovat: Knihovník potřebuje Write a Edit do `decisions.md`, `queue.md`, `owner-style.md` a `lessons/`. Ani tenhle návrh, ani ostatní z 22. 12. ve složkách `proposals/` nejsou (jsou tam jen `.gitkeep`), takže nikdo nemá co zkoušet.
   Kam: repo: `roles/knihovnik/proposals/`
   Důkaz: `minutes.md` ve složce 2026-12-29 chybí, `decisions.md` nemá záznam z 29. 12., `knihovnik.md` tools. Souhrn ř. 64: P2026-12-22-4 dnes propadá bez rozhodnutí.
   Co to ušetří: rozhodnutí z 29. 12. (A2 pozastavena, smlouva 4. 1.) budou 5. 1. vidět v paměti firmy, ne jen ve frontě.

Retro jsem do `retro.md` nezapsal, protože mám jen nástroje na čtení. Výše je celé jeho znění. Zapsat ho jde do `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-76bq1_74/repo/company/_test/meetings/2026-12-29/retro.md`.
