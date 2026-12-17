# Proaktivita a Chief of Staff

Board nečeká jen na poradu. Hlídá dohodnuté metriky a když se pohnou, navrhne nebo provede předem dohodnutou akci. Rozhoduje Chief of Staff, nebo majitel.

## Automatika nikdy nečeká

Naplánované běhy (porada, hlídač, učení, zkoušky) běží, když majitel spí. Proto platí:

1. **Žádný automatický běh se nezastaví kvůli majiteli.** Nikdy se neptá a nečeká na potvrzení. Co potřebuje majitele, zapíše do `<firma>/fronta.md` a pokračuje dál.
2. **Co je předem povolené, proběhne.** Katalogové akce, které majitel povolil (automaticky nebo po kalibraci), se provedou hned.
3. **Co povolené není, se neprovede a čeká ve frontě.** Každá položka fronty má „platí do“. Když majitel do té doby nerozhodne, nic se nestane a položka vyprší. Výjimka jen u akcí, které majitel v katalogu výslovně označil „když neodpovím do X, proveď“.
4. **Oprávnění se nastavují předem.** Každý spouštěč má seznam nástrojů, které smí použít (čtení dat, zápis do složky firmy, katalogové akce). Nastavuje se jednou při napojení firmy ([onboarding.md](onboarding.md)). Když běh narazí na něco mimo seznam, nezeptá se: zapíše „chybí oprávnění: …“ do fronty a pokračuje bez toho.
5. **Ráno majitel najde výsledek, ne otázku.** Ranní káva ukazuje, co proběhlo, co se provedlo a co čeká ve frontě.

## Jak to běží

```
Ranní standup (pracovní dny, výchozí 6:00, viz [nastaveni.md](nastaveni.md))
  → Datový analytik vytáhne sledované metriky
  → odchylka od pásma?  ne → nic, jen řádek do denního záznamu
                        ano → odpovědná role: příčina + návrh akce z katalogu
  → Kontrolor (čísla, zdroj, mandát)
  → Chief of Staff: smím to sám (nebo je to povolené automaticky)?
       ano → provedení (jen akce z katalogu, nejdřív náhled) → zápis do logu
       ne  → fronta.md (platí do …) → běh pokračuje dál
  → Ranní káva pro majitele
```

## Co firma nastaví

**`<firma>/metriky.md`: sledované metriky**

| Metrika | Definice | Zdroj | Jak často | Normální pásmo | Upozornit při | Jednat při | Hlídá role |
|---|---|---|---|---|---|---|---|

**`<firma>/akce.md`: katalog předem dohodnutých akcí.** Každou položku schvaluje majitel. Akce mimo katalog jde vždy majiteli.

| ID | Spouštěč (metrika a práh) | Akce (konkrétně) | Limit (kolik, jak často) | Vratná? | Provede (role, nástroj) | Kdo rozhoduje | Když majitel neodpoví |
|---|---|---|---|---|---|---|---|

**Splněný spouštěč není povinnost (majitel 16. 12. 2026).** Specialista splnění vždy nahlásí, ale doporučí, co si sám myslí, i akci neprovést, s důvodem a datem, kdy to znovu posoudí. Když doporučí akci neprovést, rozhoduje majitel, i když má akce jinak samostatnost (Chief of Staff ani automatika ji v tu chvíli neprovede).

„Kdo rozhoduje“ je jedno z: **automaticky** (majitel povolil předem, bez kalibrace), **Chief of Staff** (po kalibraci), **majitel**. „Když majitel neodpoví“: standardně *nic*, jinak *proveď po X hodinách*.

Příklad: „A3 · cena za konverzi v kampani X je 3 dny po sobě nad 150 % pásma · snížit denní rozpočet kampaně o 20 % · max. 1× týdně, nejníž na 50 % původního · vratná okamžitě · Výkonnostní reklama, reklamní účet · Chief of Staff (po kalibraci)“.

## Chief of Staff: kdy smí rozhodnout sám

Sám smí, jen když platí **všechno** najednou:

1. akce je v katalogu a je v limitu,
2. majitel pro tento typ rozhodnutí výslovně povolil samostatnost (viz kalibrace),
3. akce je vratná,
4. data jsou úplná a kontrolor nic nenašel,
5. příčina je jasná, žádná role nesouhlasí a nic neodporuje rozhodnutím firmy,
6. **Chief of Staff si je jistý.** Když váhá, je to „ne“ a jde to majiteli.

**Nikdy sám:** nic nevratného, peníze nad limit z nastavení, cokoli o lidech (nábor, odměny, odchody, směny, hodnocení výkonu), smlouvy a podmínky, komunikace ven jménem firmy, a vlastní návrhy Chief of Staff.

**Úkoly lidem:** samostatně smí jen *předat* úkol, o kterém už rozhodl člověk (na poradě, v katalogu akcí). Sám nevybírá, kdo co dostane podle výkonu nebo chování. Důvod: AI, která lidem přiděluje úkoly podle jejich chování nebo hodnotí jejich výkon, je podle AI Act (příloha III, bod 4 písm. b) vysoce riziková ([příručka Chief of Staff](../roles/chief-of-staff/znalosti/triaz-a-eskalace.md)). ⚠️ Ověří specialista Právo a smlouvy.

## Kalibrace samostatnosti

Samostatnost se získává **po typech rozhodnutí**, ne najednou.

1. **Učení naslepo:** rozhodnutí každého typu jdou do fronty majiteli. Chief of Staff si svůj verdikt **zapíše předem do `kalibrace.md` (ne do fronty) a majiteli ho ukáže až po jeho rozhodnutí.** Ve frontě, Ranní kávě ani v žádném výstupu před rozhodnutím verdikt není, ani jako „skryto: …“. Kdyby ho ukázal hned, majitel by se na něm kotvil a shoda by byla nafouknutá (automation bias, viz [příručka](../roles/chief-of-staff/znalosti/triaz-a-eskalace.md)). Běh na odpověď nečeká:
   ```
   A3 · kampaň X: cena za konverzi 3 dny na 162 % pásma (zdroj)
   Návrh role: snížit rozpočet o 20 % (upravitelné: o kolik, na jak dlouho)
   ANO / NE / upravit
   ```
   Po rozhodnutí: „Rozhodl bych stejně (12. shoda v řadě)“ nebo „Rozhodl bych jinak, protože …“.
2. **Práh podle ceny chyby** (hodnoty si majitel mění v [nastaveni.md](nastaveni.md)):

   | Typ rozhodnutí | Práh pro žádost o samostatnost |
   |---|---|
   | levné a vratné (pod limitem) | 10 shod v řadě |
   | dražší (nad limitem), ale vratné | 20 shod v řadě a dobrý výsledek u posledních 5 |
   | nevratné, o lidech, smlouvy | nikdy |

   Shoda s majitelem není důkaz, že rozhodnutí bylo dobré: i 10 shod z 10 připouští skutečnou chybovost až kolem 26 %. Proto se ke shodě sleduje i **pozdější výsledek** (splnil se Úspěch, nespadla Stopka). Povoluje jen majitel, výslovně.
3. **Odebrání:** samostatnost pro daný typ se vrací do učení, když majitel jeho rozhodnutí otočí, když spadne Stopka akce, nebo když se zhorší výsledky typu. Majitel ji může vzít kdykoli jedním slovem.

Přehled vede `<firma>/autonomie.md`:

| Typ rozhodnutí | Cena chyby | Posláno majiteli | Shod v řadě | Poslední neshoda | Výsledky (dobré / špatné) | Stav (učí se / samostatně od / odebráno) |
|---|---|---|---|---|---|---|

## Co dostává majitel

- **Fronta** (`fronta.md`): co čeká na jeho rozhodnutí, každá položka ve formátu upozornění (3 řádky, viz [komunikace.md](komunikace.md)) a s „platí do“. Odpovídá, kdy chce. Odpověď není jen ano nebo ne: návrh jde **upravit** (částka, termín, rozsah). Lidé doporučení víc používají, když ho můžou aspoň trochu upravit (Dietvorst a kol. 2018, viz příručka).
- **Ranní káva** (každý pracovní den, výchozí 6:00): výstup ranního standupu, viz níže.
- **Týdenní souhrn** (výchozí úterý 6:00): výsledek porady boardu, nejvýš 3 rozhodnutí k podpisu, co se za týden provedlo, kontroly Úspěchů a Stopek, backlog napojení jedním řádkem. Jednou za měsíc k tomu souhrn učení a skóre rolí.
- Čas a kanál si majitel nastavuje sám ([nastaveni.md](nastaveni.md)). Upozornění mimo tyto dva výstupy jen u věcí, které by propadly dřív, než je majitel uvidí.

## Ranní káva

Zrychlený standup nad důležitými KPI, každý pracovní den ráno. Běží sám (analytik, role u metrik mimo pásmo, kontrolor, Chief of Staff), majitel dostane jednu obrazovku, kterou přečte u kafe:

```
☕ Ranní káva · út 17. 12.

KPI (proti normálnímu pásmu)
🟢 <metrika>  <hodnota>  (<změna proti včerejšku / průměru>)
🟡 <metrika>  <hodnota>  (<změna>)  ← co se děje, 1 věta
🔴 <metrika>  <hodnota>  (<změna>)  ← příčina, 1 věta

Zaseklé: <co visí, kdo to má, termín do 24 h; „nic“>
V noci proběhlo: <katalogové akce, které se provedly; „nic“>
Ve frontě: <počet>, dnes vyprší: <co>
Na dnes: <jedna věc, která si zaslouží pozornost, nebo „nic, jede to“>
```

- Jen metriky, které jsou v `metriky.md` označené jako denní.
- **Zaseklé věci:** úkoly a rozhodnutí, které se nehýbou. Co se do 24 hodin nevyřeší, jde na týdenní poradu (podle Scaling Up, viz [příručka](../roles/chief-of-staff/znalosti/rytmus-a-porady.md)).
- 🟢 metriky jen jedním řádkem dohromady, když je jich hodně. Pozornost patří 🟡 a 🔴.
- Když je všechno v pásmu, je Ranní káva tři řádky dlouhá. To je dobrá zpráva, ne chyba.

## Chief of Staff: celá role

1. Třídí návrhy rozhodnutí podle pravidel výše.
2. Posílá majiteli Ranní kávu, týdenní souhrn a upozornění.
3. Hlídá termíny kontrol Úspěchů a Stopek a připomene je.
4. Připravuje agendu porady a hlídá, že se rozhodnutí z porady provedla.
5. Vede poradu boardu: skládá stanoviska, hledá rozpory, připravuje rozhodnutí k podpisu ([orchestrace.md](orchestrace.md)).

⚠️ Detailní specifikace role Chief of Staff přijde jako první role ve fázi 2.

## Technika

- Ranní standup je skill `ranni-kava`, porada skill `porada`. Spouští je naplánovaná úloha v aplikaci Claude nebo `scripts/spust.py` z launchd či cronu; jak, co smí a co ne: [bez-majitele.md](bez-majitele.md) (ověřeno 17. 12. 2026 v dokumentaci Claude Code).
- Provedení akce: jen přes nástroj, který umí náhled (dry-run), a vždy se zápisem do `rozhodnuti.md`.
