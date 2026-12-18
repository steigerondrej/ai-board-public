# Orchestrace: kdo koho kdy volá

## Pět stavebních kamenů

| Kámen | Co to je | Má vlastní úsudek? | V Claude Code | Příklady |
|---|---|---|---|---|
| **Agent** | Role s mandátem, znalostmi a vlastním kontextem | ano | `.claude/agents/<id>.md` (odkazuje na `roles/<id>/`) | Chief of Staff, CRO, kontrolor |
| **Scénář** | Postup: kdo, v jakém pořadí, co komu předá, co se uloží | ne, provádí ho agent, který ho spustil | skill `.claude/skills/<nazev>/` | porada, ranní standup, zkouška |
| **Skript** | Mechanický krok, vždy stejný výsledek | ne | `scripts/` | kontrola délky výstupu, platnost kapitol, výpočet skóre |
| **Soubor** | Paměť a stav | ne | složka firmy, `roles/` | `rozhodnuti.md`, `fronta.md` |
| **Spouštěč** | Kdy se scénář pustí | ne | naplánovaná úloha nebo majitel | pracovní dny 6:00, „svolej poradu“ |

Pravidlo: **agentem je jen to, co potřebuje úsudek.** Co jde popsat jako postup, je scénář; co jde spočítat, je skript.

Agenti jsou všechny role z [organigramu](organigram.md) (36). Agenty **nejsou**: porada, ranní standup, kolo učení, zkouška, napojení firmy (scénáře) a kontroly délky, platnosti a skóre (skripty).

## Úrovně a kdo smí volat koho

Claude Code umí agenty vnořit nejvýš tři úrovně pod hlavní konverzací. Používáme dvě, jedna zůstává jako rezerva.

| Úroveň | Kdo | Koho smí volat | Kdo ho volá |
|---|---|---|---|
| **0** | **Chief of Staff** = hlavní konverzace. Majitel mluví vždycky s ním | board, nezávislé, služby, analytika | majitel nebo spouštěč |
| **1** | CRO, COO, CFO, CPTO | své specialisty a Datového analytika (doplňující dotaz na data) | Chief of Staff |
| **1** | Oponent, kontrolor, hodnotitel, retro, analytik, knihovník, rešeršista, antikonzultant | nikoho | Chief of Staff (scénář), analytika i členové boardu |
| **2** | Specialisté | nikoho (nemají nástroj na volání agentů) | jen jejich nadřízený |

Specialista z jiného týmu se nevolá napřímo. Když CRO potřebuje názor CFO, řekne to ve stanovisku a Chief of Staff to vyřeší jako rozpor nebo doplňující dotaz.

## Kdo co vidí

| Kdo | Vidí | Nevidí |
|---|---|---|
| Člen boardu při poradě | datový balík, složku firmy, výstupy svých specialistů | stanoviska ostatních členů (nezávislost) |
| Specialista | datový balík, složku firmy, zadání od nadřízeného | ostatní specialisty |
| Kontrolor, hodnotitel | výsledek, data, klíč nebo pravidla | jak autor uvažoval |
| Retro | všechno z porady | |
| Chief of Staff | všechno | |

## Modely

| Skupina | Model | Proč |
|---|---|---|
| Chief of Staff, board, analytik, antikonzultant | Opus | rozhodování a syntéza |
| Specialisté | Opus (později nejlevnější, který projde zkouškou) | zatím neoptimalizujeme |
| Hodnotitel | Opus | od 17. 12. 2026 místo Fable kvůli limitům (majitel: „Držel bych se Opusu, kde můžem“). U rolí na Opusu hrozí, že zvýhodní vlastní styl (Panickssery a kol. 2024), proto namátková kalibrace majitelem |
| Oponent | Fable | jiný model než board, nejsilnější na úsudek o cizí práci; běží jen u velkých rozhodnutí (1–3× měsíčně) |
| Retro | Opus | od 17. 12. 2026 místo Fable kvůli limitům. Stejný model jako board snese, protože rozebírá chyby doložené v souborech porady (nálezy kontrolora, opravy majitele), ne kvalitu textu |
| Kontrolor, rešeršista, knihovník | Sonnet | časté a mechaničtější úlohy, jiný model než autoři |

Model je jeden řádek v definici agenta, mění se bez zásahu do role.

## Šest scénářů

| Scénář | Spouštěč | Průběh | Čeká na majitele? |
|---|---|---|---|
| **Rozhovor** | majitel se ptá | Chief of Staff → podle potřeby role → kontrolor → odpověď | majitel je u toho |
| **Porada** | týdně (výchozí úterý, hotovo do 6:00) nebo „svolej poradu“ | analytik → board najednou (+ jejich specialisté) → kontrolor → syntéza a rozpory (max. 3 kola) → oponent u velkých věcí → triáž → zápis → retro | **ne**, výsledek čeká ve frontě |
| **Ranní standup** | pracovní dny 6:00 | analytik → role u metrik mimo pásmo → kontrolor → triáž → katalogové akce se samostatností provede, zbytek do fronty → Ranní kávaní souhrn | **ne** |
| **Kolo učení** | týdně (výchozí pondělí 4:00), skill `kolo-uceni` vybere role podle rytmu a platnosti kapitol | rešeršista → knihovník → zkouška → zápis | **ne**, souhrn měsíčně |
| **Zkouška** | po změně role, kvartálně, mimořádně; průběžná namátka týdně | obecná (testovací firma) i firemní (skutečná firma): role odpoví na otázky v čistém kontextu → hodnotitel → u firemní příčina chyby → výsledky, chybějící kontext a data do backlogu napojení | **ne**, namátková kontrola ve frontě |
| **Napojení firmy** | nová firma, nová pozice, backlog napojení | Antikonzultant: z podkladů nebo rozhovorem, setup, data, znalosti, proaktivita, zkušební běh ([onboarding.md](onboarding.md)) | ano u rozhovoru; dotahování backlogu běží samo |

## Porada krok za krokem

```
Spouštěč (úterý, hotovo do 6:00)
 │
 ├─ 1. Analytik ─────────────────► porady/<datum>/data.md
 │
 ├─ 2. Najednou, nevidí se:
 │     CRO ──► své specialisty ──► stanovisko-cro.md
 │     COO ──► …                ──► stanovisko-coo.md
 │     CFO ──► …                ──► stanovisko-cfo.md
 │     CPTO ─► … (je-li zapnutý) ─► stanovisko-cpto.md
 │
 ├─ 3. Kontrolor každé stanovisko (neprojde → jednou zpět)
 ├─ 4. Chief of Staff: rozpory (max. 3 kola dotazů rolím), priority, rozhodnutí k podpisu
 ├─ 5. Oponent na každé velké rozhodnutí
 ├─ 6. Triáž: co smí Chief of Staff sám, co do fronty majiteli
 ├─ 7. Knihovník: zápis do rozhodnuti.md, pouceni/
 └─ 8. Retro ──► porady/<datum>/retro.md
                         │
                         ▼
               fronta.md + týdenní souhrn pro majitele (1 obrazovka)
```
