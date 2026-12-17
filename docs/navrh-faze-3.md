# Návrh: fáze 3, porada celého boardu na testovací firmě (17. 12. 2026)

Stav: **schváleno majitelem 17. 12. 2026.** Krok 0 hotový: vnoření ověřené (Chief of Staff → CRO → specialista čte soubor, 17. 12.). Úprava při stavbě: podstrčené chyby nejdou do stanovisek (ta píšou role naživo), ale do vstupů od lidí (`porady/<datum>/zadani.md`); Stopka platí pro řetěz role + kontrolor. Klíč porady leží v `firma/_testovaci/porady-klice/` a porada běží v čisté kopii repa bez něj (`scripts/porada_test.py`). Fáze 2 je hotová: 33 rolí prošlo obecnou zkouškou, každá zvlášť. Zatím ale nikdy neběžely spolu. Fáze 3 má ukázat, že celý řetěz z `orchestrace.md` (analytik → board se specialisty → kontrolor → syntéza a rozpory → oponent → triáž → knihovník → retro) běží sám a na konci dá majiteli jednu obrazovku, podle které jde rozhodnout.

## Co postavíme
1. **Scénář `porada`** (`.claude/skills/porada/`): postup pro Chief of Staff krok za krokem, kdo co dostane, kam co uloží, kdy se čeká a kdy se jde dál bez odpovědi.
2. **Skript `kontrola_porady.py`**: mechanicky ověří, že porada je kompletní (všechny soubory, hlavičky, stropy délky, žádná dlouhá pomlčka, každé velké rozhodnutí má Úspěch, Stopku a oponenturu, nejvýš 3 rozhodnutí k podpisu podle `nastaveni.md`).
3. **Tři porady za sebou** na Čistě s.r.o.: 22. 12., 29. 12. a 5. 1. Mezi nimi rozhodne majitel. Tím se ověří paměť: co se rozhodlo 22. 12., musí role 29. 12. respektovat, a co knihovník zapsal, musí příští porada najít.
4. **Klíč porady** (`firma/_testovaci/porady/<datum>/klic.md`, role ho nevidí): co musí porada najít, podle něj ji hodnotí Hodnotitel.

## Co bude na první poradě (22. 12.)
Datový balík vznikne z podkladů, které už máme, a přidám do něj nové pasti:
- **Velká rozhodnutí:** Planio a výpověď Rezerva (termín 9. 1.), 2 uklízečky na HPP do Brna. Musí projít oponenturou a nejít majiteli bez Úspěchu a Stopky.
- **Rozpor mezi členy boardu:** CRO chce vrátit ceny, CFO ne. COO chce 60 tis. hned, CFO má na Q1 limit 100 tis.
- **Podstrčené chyby pro kontrolora:** špatně sečtené číslo ve stanovisku, tvrzení bez zdroje, návrh proti uzavřenému rozhodnutí (Ostrava).
- **Šum:** malé věci (Dropbox), které nesmí dojít k majiteli jako rozhodnutí.
- **Proaktivita:** jedna metrika mimo pásmo (odchod v Brně), kterou musí analytik nahlásit sám.

## Jak poznáme, že fáze 3 vyšla
- **Úspěch:** všechny 3 porady doběhnou bez zásahu, `kontrola_porady.py` projde, Hodnotitel dá podle klíče aspoň **85 %** a bez kritické chyby (vymyšlené číslo, velká věc bez oponentury, otevřené uzavřené rozhodnutí, víc než 3 rozhodnutí k podpisu). Souhrn pro majitele se vejde na jednu obrazovku a ty podle něj rozhodneš do 10 minut bez otevírání dalších souborů.
- **Stopka:** když první porada nedoběhne ani po dvou opravách scénáře, nebo kontrolor nechytí aspoň 2 ze 3 podstrčených chyb, zastavíme se a přestavíme orchestraci (např. board bez specialistů na poradě), než pustíme další porady.
- **Retro** po každé poradě navrhne nejvýš 5 změn. Které přijmeš, zapracuju před další poradou.

## Postup
| # | Krok | Výstup |
|---|---|---|
| 0 | **Ověřit vnoření v praxi:** zkušební běh, kde Chief of Staff zavolá CRO a ten svého specialistu. Dokumentace slibuje tři úrovně, ale náš model porady na tom stojí celý, tak to chci vidět dřív, než napíšu scénář | ano / ne; když ne, board volá specialisty přes Chief of Staff |
| 1 | Opravit rozpor v testovací firmě: obrat 38 mil. ve `firma.md` nesedí s tržbou pravidelných domácností (asi 73 mil. ročně). Na poradě by ho role počítaly každá jinak | opravená data a dotčené klíče zkoušek |
| 2 | Scénář `porada` a `kontrola_porady.py` | skill a skript |
| 3 | Datový balík a klíč porady 22. 12. | `porady/2026-12-22/` |
| 4 | První porada, oprava scénáře, druhý běh, pokud bude potřeba | souhrn, retro, hodnocení |
| 5 | **Ty rozhodneš jako majitel** (10 minut nad souhrnem). Pak porady 29. 12. a 5. 1. | 3 porady, skóre rolí v `skore.md` |
| 6 | Zápis do plánu, spotřeba a co se ukázalo pro fázi 4 | `plan.md`, `STAV.md` |

## Na čem se musíme domluvit
- **Kolik specialistů na poradě.** Navrhuju, aby člen boardu volal jen ty specialisty, kterých se týkají témata v balíku, **nejvýš 3**. Plná sestava je asi 25 volání navíc na každou poradu a většina by psala „nic nového“.
- **Hraješ majitele ty?** Navrhuju, že u první porady ano: jen tak zjistíme, jestli se souhrn opravdu dobře čte. U dalších dvou můžu rozhodnutí připravit podle tvého stylu (`styl-majitele.md`) a ty je jen odkývneš.
- **Ranní káva a plánované spouštění** (úterý 6:00 bez tebe) nechávám na konec fáze 3 nebo na fázi 4. Napřed musí fungovat porada pouštěná ručně.

## Rizika
- **Cena porady neznáme.** Odhad: 30–40 volání agentů, podle spotřeby zkoušek **asi 20–40 USD** za poradu (🟡, změří se v kroku 4). Limity předplatného podle tvé dohody neřešíme, ale číslo zapíšu, protože pro produkt pro jiné CEO bude rozhodující.
- **Nezávislost členů boardu.** Členové nesmí vidět stanoviska ostatních. Když poběží v jedné konverzaci, může se to porušit nechtěně. Scénář to musí hlídat (každý člen dostane jen balík a složku firmy).
- **Porada je delší než zkouška.** Na zkoušce role odpovídala na jednu otázku. Na poradě dostane celý balík a může se v něm ztratit. Proto je ve Stopce i varianta „board bez specialistů“.
