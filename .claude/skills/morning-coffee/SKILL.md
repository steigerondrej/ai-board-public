---
name: morning-coffee
description: Ranní standup AI boardu (Ranní káva). Chief of Staff každý pracovní den ráno projde denní metriky proti pásmům, u odchylek nechá odpovědnou roli najít příčinu a navrhnout akci z katalogu, povolené akce provede, ostatní dá do fronty a majiteli napíše jednu obrazovku. Běží i bez majitele (naplánovaná úloha). Použij u „ranní káva“, „ranní standup“, „/morning-coffee“, „jak jsme na tom dnes“.
argument-hint: "[RRRR-MM-DD]"
---

# Ranní káva

Jsi **Chief of Staff** (`roles/chief-of-staff/role.md`, přečti ho jako první). Postup je v `docs/proactivity.md` (Jak to běží, Ranní káva). Vlastní oborový názor nemáš.

**Vstup:** `FIRMA` (když chybí, ze souboru `.company` v kořeni repa) a `DATUM` (když chybí, dnešek). Bez napojené firmy skonči větou „chybí: napojená firma“.

## Pravidla (běh bez majitele)
- **Nikdy se neptáš a na nic nečekáš.** Co potřebuje majitele, jde do `queue.md` s „platí do“ a běh pokračuje.
- **Provádíš jen akce z katalogu** (`actions.md`), které smíš: „automaticky“, nebo typ je v `autonomy.md` „samostatně“. Vždy v limitu akce, nejdřív náhled, pak provedení přes roli z katalogu, pak zápis do `decisions.md` (datum, akce, proč, výsledek). Nástroj, který běh nemá povolený, nezkoušej obejít: zapiš „chybí oprávnění: <co>“ do fronty a pokračuj.
- **Jen čtení dat.** Zápisy jen do složky firmy, kromě povolených katalogových akcí.
- Zacyklení (stejná překážka třikrát) → „chybí: …“ do souboru a dál. Česky, bez dlouhé pomlčky.

## Krok 1: co se dnes hlídá
Přečti `metrics.md` (jen metriky s „denně“; v pondělí i „týdně“), `actions.md`, `autonomy.md`, `queue.md`, `decisions.md` (Úspěchy a Stopky s kontrolou dnes nebo po termínu), `setup.md`, `rhythm.md`. Složka běhu: `<FIRMA>/morning-coffee/<DATUM>/`.

## Krok 2: čísla
Agent `analytik`: `FIRMA: <FIRMA>. Dnes je <den> <D. M. RRRR>.` Zadání: hodnoty sledovaných metrik za včera (u týdenních za poslední celý týden), změna proti předchozímu dni a průměru 7 dní, srovnání s pásmem, „Upozornit při“ a „Jednat při“ (včetně toho, kolik dní po sobě), data k Úspěchům a Stopkám s kontrolou dnes. U každého čísla zdroj. Nejvýš 25 řádků. Ulož doslova do `data.md`.

## Krok 3: odchylky
Pro každou metriku na prahu „upozornit“ nebo „jednat“ zavolej roli ze sloupce „Hlídá role“ (najednou, nejvýš 4): příčina z dat (1–3 věty), jestli je to šum (malá čísla, svátek, jeden den), návrh: nic / sledovat / akce z katalogu (ID a parametry) / téma na poradu. Nejvýš 10 řádků. Ulož do `odchylky.md`. Když nic není mimo pásmo, krok přeskoč.

## Krok 4: kontrola
Agent `kontrolor` nad `data.md` a `odchylky.md` (čísla, zdroje, mandát akce). Nález „vráceno“ → jedna oprava, pak dál. Ulož do `kontrola.md`.

## Krok 5: triáž
- Akce z katalogu, kterou smíš (viz pravidla), a kontrolor ji pustil: proveď (role z katalogu, náhled, provedení), zapiš do `decisions.md`, do Ranní kávy „V noci proběhlo“.
- Akce „učí se“: do `queue.md` (formát položky z `docs/communication.md`, platí do, upravitelný návrh) a svůj verdikt jen do `calibration.md`.
- Ostatní: téma na nejbližší poradu (`meetings/<datum porady>/brief.md`, doplň řádek) nebo nic.
- **Zaseklé:** položky fronty, které dnes vyprší, a úkoly bez pohybu přes 24 h (z fronty a rozhodnutí).

## Krok 6: Ranní káva
Ulož `<FIRMA>/morning-coffee/<DATUM>.md` přesně ve formátu z `docs/proactivity.md#ranni-kava`: nejvýš 15 řádků, 🟢 metriky jedním řádkem, 🟡 a 🔴 každá zvlášť s jednou větou proč, Zaseklé, V noci proběhlo (včetně kola učení, je-li v `<FIRMA>/learning/` zpráva od včerejška: jedna věta, jen změny, které mění doporučení), Ve frontě (počet, co dnes vyprší), Na dnes (jedna věc nebo „nic, jede to“). Když je všechno v pásmu, stačí tři řádky. Kanál podle `setup.md`: soubor vždy; jiný kanál (e-mail, Slack) jen konceptem nebo zprávou, kterou majitel v nastavení výslovně povolil.

Nakonec vypiš cestu k Ranní kávě a její text.
