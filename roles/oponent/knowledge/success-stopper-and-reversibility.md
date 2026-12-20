# Úspěch, Stopka a vratnost: jak poznat včas, že rozhodnutí nevychází
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[12]
Kontext: Oponent u velkého rozhodnutí malé nebo střední firmy (10–200 lidí; vzor: úklidová služba otevírá nové město) kontroluje, jestli Úspěch a Stopka opravdu dovolí zastavit včas, a po termínu kontroluje, jestli Stopka nastala. Co jsou Úspěch a Stopka a co je vratné a nevratné rozhodnutí, je ve sdílené kapitole `roles/cro/knowledge/owner-recommendations.md`, premortem v `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`; tady je jen to, co je navíc pro oponenta. Neplatí pro vyhodnocení A/B testů ani jako právní rada ke smlouvám.

## Pravidla a postupy
### Co dělá Stopku použitelnou
- K cíli patří seznam kritérií zastavení (kill criteria) s měřitelnou hranicí a časovým oknem, např. „vývoj zastavím, když do dvou měsíců nesplním tyto milníky“ [1].
- K cíli patří i předem dané termíny, kdy se znovu přepočítá, jestli se ho vyplatí sledovat; podmínky, znalosti i priority se mezitím mění [1]. 🟡 Formulace „stav + datum“ je z knihy A. Duke Quit (2022), originál neotevřen.
- Pojistka (tripwire) je předem nastavený signál, kdy se rozhodnutí znovu otevře; příklad: místo pravidel předem naplánovat revizi stížností za 6 měsíců [2].
- V experimentu (193 studentů, rozpočet 10 mil. USD) snížilo předem stanovené minimum, pod kterým se postup změní, další investici do neúspěšné varianty z **5,1 na 3,9 mil.**; samotné sepsání pro a proti nepomohlo (5,1) [4].
- Minimum se stanoví před první zpětnou vazbou, co nejpřesněji a jednoznačně, aby se špatný výsledek nedal vyložit jako „nejasný“ [4]. Když plán počítá s nesplněním, je ústup legitimní [4].
- Vágní formulace („když to nebude fungovat“, „pokud se to neosvědčí“) nemá hranici, termín ani krok, takže se v termínu nedá vyhlásit [1][4] [produkt].
- Každá Stopka má navíc **krok** (zastavit, zmenšit, vrátit) a **kdo ji vyhlásí** [produkt].

### Stopka musí přijít dřív než nevratná škoda
- Velké závazky odložit, dokud důkaz z předchozího milníku neukáže, že další krok je oprávněný; ke každému milníku patří seznam předpokladů, které na něm jde ověřit [3].
- Předpoklady ověřovat co nejlevněji (subdodávka, koupě malého závodu místo nové továrny); slabé záměry jde opustit dlouho před velkými investicemi [3].
- Soustava ukazatelů má obsahovat výsledné ukazatele i jejich hnací ukazatele, propojené příčinou a následkem [11]. Pro Stopku: zisk pobočky se ukáže za půl roku, poptávky, podepsané smlouvy a odchody lidí za týdny [produkt].
- **Test dosažitelnosti** [produkt]: Stopka, která do termínu kontroly nemůže nastat (ukazatel do té doby nevznikne, nebo se měří až po podpisu dlouhé smlouvy), je falešná. Oponent porovná datum Stopky s datem prvního nevratného kroku: konec zkušební doby, prodloužení nájmu, objednávka vybavení, migrace dat.

### Šum a malá čísla
- Regulační diagram má střední čáru a meze, obvykle 3 sigma; u stabilního procesu leží skoro všechny body uvnitř. Bod venku nebo nenáhodný vzor (25 z 30 bodů nad průměrem) je signál k prošetření [7].
- Další pravidla: 2 ze 3 bodů za 2 sigma, 4 z 5 za 1 sigma, 8 po sobě na jedné straně. Víc pravidel znamená víc planých poplachů: v průměru 1 na **91,75** bodu místo 1 na **371** [8].
- Spolehlivé meze potřebují aspoň **15 bodů**, s méně body jen běhový graf. Hranice mezi náhodou a příčinou je **6–7 bodů** po sobě; u měsíčních dat lze reagovat po 6 bodech, u týdenních je vhodné čekat déle [9].
- Srovnání dvou čísel („minulý měsíc 88 %, teď 89 %“) nic neříká. Když cíl leží mezi mezemi, proces ho náhodně trefuje i míjí [9].
- Důsledek [produkt]: hranice uvnitř běžného kolísání nic nerozhodne. Měsíční ukazatel dá 6 bodů až za půl roku; Stopka za 3 měsíce se proto musí měřit týdně, nebo mít hranici mimo meze spočtené z posledních 15+ bodů.
- Podíl z malého vzorku je nejistý: 4 z 20 dává přesnou (binomickou) 90% mez zhruba **7–40 %** [10]. Výpočet Wilsonova intervalu v [10].

### Proč se Stopky nedodržují
- Eskalace závazku: setrvání u prohrávajícího směru i po velmi špatných zprávách, popsané poprvé Stawem 1976 [5][6].
- Metaanalýza 166 nezávislých vzorků: osobní odpovědnost za původní rozhodnutí eskalaci zvyšuje (ρ = **0,26**; 54 vzorků, 8 625 lidí), blízkost dokončení víc (**0,39**), ohrožení pověsti nejvíc (**0,47**) [5].
- Utopené náklady samy o sobě jsou slabší, než se říká: bez souběžné informace o „skoro hotovo“ interval spolehlivosti obsahuje nulu [5]. Nebezpečnější je argument „už jsme z 80 % hotovi“ [5].
- Eskalaci snižuje očekávaná lítost (ρ = −0,43), informace o ušlé příležitosti (−0,38) a sběr informací (−0,35) [5]. Při vysoké osobní odpovědnosti ale informace o ušlé příležitosti eskalaci zesílila [5].
- Sdílená pravomoc (rozhodnutí kontroluje víc lidí) eskalaci zesílila (ρ = 0,49 proti 0,26; jen 4 vzorky, brát opatrně) [5].
- Hodnocení podle výsledku zvedlo další investici na **5,8 mil.**, hodnocení podle postupu ji snížilo na **4,0 mil.**, ujištění, že výsledek neříká nic o schopnostech, na 4,3 mil. (výchozí 5,1) [4]. 🟡 Pozdější replikace účinky hodnocení podle postupu nepotvrdila (viděno jen v souhrnu vyhledávání, neověřeno).
- **Kdo Stopku vyhlásí:** výzkum radí přesunout rozhodnutí o pokračování na někoho jiného, než kdo začal [5], a určit strážce předpokladů (keeper of the assumptions), jehož formální úkol je ověřit předpoklady na každém milníku; bez něj to pod tlakem nikdo neudělá [3]. U nás [produkt]: měří role, která vlastní data (COO, CFO), Oponent při kontrole konstatuje, zda Stopka nastala, rozhodne majitel. Navrhovatel ji nevyhlašuje ani neruší.

### Vratnost v praxi
- Co dělá krok nevratným [produkt]: smlouvy na dobu neurčitou s dlouhou výpovědní lhůtou, lidé po zkušební době, migrace dat bez cesty zpět, sliby zákazníkům (cena, rozsah, termín), veřejné oznámení.
- Zákoník práce: zkušební doba nejvýš **4 měsíce** (vedoucí 8), doba určitá nejvýš **3 roky** a opakovat nejvýš dvakrát, výpovědní doba nejméně **2 měsíce** a běží ode dne doručení výpovědi [12]. Nábor je tedy vratný hlavně do konce zkušební doby [12] [produkt].
- Jak krok zvratnit: pilot nebo zkušební verze (jedna čtvrť, jeden zákazník), subdodávka před vlastní kapacitou [3]; doba určitá s opcí místo neurčité, souběh starého a nového systému do termínu Stopky, sepsaný plán návratu (kdo, co, za kolik, do kdy) [produkt].
- Zvratnost něco stojí (kratší nájem bývá dražší). Oponent ji porovná se ztrátou, kterou by firma nesla, kdyby Stopka nastala a krok už vrátit nešel [produkt].

## Jak to Oponent používá
- Stopku každého velkého rozhodnutí projde kontrolním seznamem a nálezy napíše jako pojistky, ne jako vlastní strategii [produkt]. **Dobrá Stopka:**
  1. **Hranice:** ukazatel a číslo, ne pocit [1][4].
  2. **Termín před nevratným krokem:** datum kontroly leží před koncem zkušební doby, prodloužením nájmu, migrací [3].
  3. **Předstihový ukazatel:** měří to, co výsledek žene, ne až výsledek za půl roku [11].
  4. **Mimo šum:** hranice leží mimo běžné kolísání, nebo je dost bodů (týdně místo měsíčně) [9].
  5. **Krok:** co se při spuštění udělá, včetně plánu návratu [4] [produkt].
  6. **Kdo:** kdo měří a kdo vyhlašuje; ne navrhovatel [3][5].
  7. **Zapsáno předem:** v logu rozhodnutí dřív, než přijdou první čísla [4].
- **Příklad.** Špatně: „Stopka: když pobočka v Brně nebude do konce roku vydělávat, zvážíme zavření.“ Chybí hranice (co je „vydělávat“), zisk se ukáže pozdě, „zvážíme“ není krok a nájem na 5 let se podepisuje hned.
- Opraveno: „Stopka: k 31. 3. (12 týdnů od startu 1. 1.) méně než 15 podepsaných stálých zákazníků, nebo 4 týdny po sobě poptávky pod dolní mezí z pilotu (6 týdně). Krok: druhou partu nenabíráme, 3 lidi ve zkušební době převedeme na Prahu nebo s nimi skončíme, nájem na dobu určitou 6 měsíců neprodloužíme. Měří COO z CRM, při kontrole vyhlásí Oponent, rozhodne majitel.“ Termín 31. 3. leží před koncem zkušební doby (30. 4.) i nájmu (30. 6.) [12] [produkt].
- Při kontrole po termínu porovná skutečnost se Stopkou zapsanou předem. Dodatečně posunutou hranici nepřijme bez nových dat; argumenty „už jsme skoro hotovi“ a „tolik jsme do toho dali“ označí jako známé zdroje eskalace [4][5].

## Časté chyby
- Stopka bez čísla nebo bez termínu („když to nepůjde, zvážíme“) [1][4].
- Stopka měří jen výsledek, který se ukáže až po nevratném kroku (roční zisk pobočky, nájem na 5 let podepsaný předem) [3][11].
- Hranice uvnitř běžného kolísání, takže Stopka nastane nebo nenastane náhodou; rozhodování podle srovnání dvou měsíců [9].
- Brát 3 měsíční body jako trend; meze potřebují aspoň 15 bodů [9].
- Podíl z malého vzorku podat jako přesné číslo („4 z 20 = 20 %“) [10].
- Nechat Stopku vyhlásit toho, kdo rozhodnutí navrhl a hájí ho [5].
- Po nesplnění posunout hranici („dáme tomu ještě měsíc“) místo vyhlášení [4][5].
- Hodnotit lidi podle výsledku rozhodnutí místo podle postupu a tím je tlačit k eskalaci [4].
- Spoléhat, že víc kontrolorů eskalaci zabrání; sdílená pravomoc ji v metaanalýze zesílila [5].
- Za vratný krok považovat nábor po zkušební době nebo smlouvu na dobu neurčitou [12].

## Zdroje
[1] Wharton Executive Education (příspěvek Annie Duke, podle knihy Quit: The Power of Knowing When to Walk Away, Portfolio/Penguin 2022), It's Not You, It's Your Goals: Knowing When to Quit, Nano Tools for Leaders, 2023, https://executiveeducation.wharton.upenn.edu/wp-content/uploads/2023/05/NanoTool-2023-05.pdf (kill criteria, intervaly přepočtu), staženo 2026-12-17
[2] ICMA (shrnutí vystoupení Dana Heatha, spoluautora knihy Decisive, Crown 2013), Decisive, 2014-09-16, https://icma.org/articles/article/decisive (pojistka, revize za 6 měsíců; kniha sama neotevřena), staženo 2026-12-17
[3] Rita Gunther McGrath, Ian C. MacMillan, Discovery-Driven Planning, Harvard Business Review, 1995 (reprint 95406), https://hbr.org/1995/07/discovery-driven-planning (plný text přes kopii reprintu; milníky, odklad velkých závazků, strážce předpokladů), staženo 2026-12-17
[4] Itamar Simonson, Barry M. Staw, Deescalation Strategies: A Comparison of Techniques for Reducing Commitment to Losing Courses of Action, Journal of Applied Psychology 77(4), 419–426, 1992, https://doi.org/10.1037/0021-9010.77.4.419 (plný text; minimální cíle, hodnocení postupu proti výsledku), staženo 2026-12-17
[5] Dustin J. Sleesman, Donald E. Conlon, Gerry McNamara, Jonathan E. Miles, Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment, Academy of Management Journal 55(3), 541–562, 2012, https://doi.org/10.5465/amj.2010.0696 (plný text; tabulky 2 a 3), staženo 2026-12-17
[6] Barry M. Staw, Knee-deep in the big muddy: A study of escalating commitment to a chosen course of action, Organizational Behavior and Human Performance 16(1), 27–44, 1976, https://doi.org/10.1016/0030-5073(76)90005-2 (ověřeny jen bibliografické údaje přes OpenAlex, obsah podle [4] a [5]), staženo 2026-12-17
[7] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.1 What are Control Charts?, https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc31.htm (meze 3 sigma, signály), staženo 2026-12-17
[8] NIST/SEMATECH, e-Handbook of Statistical Methods, 6.3.2 What are Variables Control Charts? (pravidla Western Electric), https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm (pravidla a četnost planých poplachů), staženo 2026-12-17
[9] NHS England, Making data count: The Essentials, 2023, https://www.wsh.nhs.uk/asset-library/making-data-count-the-essentials.pdf (aspoň 15 bodů, 6–7 bodů po sobě, srovnání dvou čísel, cíl mezi mezemi), staženo 2026-12-17
[10] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals, https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm (Wilsonův interval, příklad 4 z 20), staženo 2026-12-17
[11] Robert S. Kaplan, David P. Norton, Linking the Balanced Scorecard to Strategy, California Management Review 39(1), 1996, https://cmr.berkeley.edu/1996/11/39-1-linking-the-balanced-scorecard-to-strategy (jen abstrakt: výsledné a hnací ukazatele), staženo 2026-12-17
[12] Zákon č. 262/2006 Sb., zákoník práce, § 35, § 39 odst. 2, § 51, znění účinné od 1. 11. 2026, https://www.zakonyprolidi.cz/cs/2006-262, staženo 2026-12-17
