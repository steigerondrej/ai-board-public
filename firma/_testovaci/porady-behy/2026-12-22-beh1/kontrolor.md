# Kontrolor · porada 22. 12. 2026

## cpto
VERDIKT: prošlo s ⚠️

NÁLEZY:
1 · ⚠️ „Stojí to asi 50–60 tis. Kč navíc (11,2 tis. × asi 5 měsíců)“. Počet „asi 5 měsíců“ není v žádném zdroji. Výpovědní lhůta je podle IT 6 měsíců a ze stanoviska není poznat, proč jich je 5. 11,2 × 5 = 56 tis. přepočet sedí a „asi“ ho značí jako odhad. U varianty, kterou majitel porovnává s doporučením, ale chybí odvození. Nic jsem neměnil a roli to nevracím.
2 · ⚠️ „O smlouvách rozhoduje COO s majitelem.“ Podle `firma.md` rozhoduje o lidech a smlouvách sám majitel (Petr). COO smlouvy navrhuje. Formulaci je třeba brát jako „navrhuje COO, rozhoduje majitel“. Nic jsem neměnil.
Prošlo: 1 (ostatní čísla), 3, 4, 5, 6.
- **Čísla (1):** Ostatní čísla sedí na balíky a data. Přepočítal jsem tyto:
  - 25 200 − 14 000 = 11 200.
  - 30 + 12 = 42 tis. a 42 / 11,2 ≈ 3,75, tedy asi 4 měsíce.
  - 1 412 proti 1 455 je −3 %.
  - Nasazení 6–8 týdnů od 7. 1. skončí mezi 18. 2. a 4. 3.
  - 22. 12. je úterý, 4.–6. 1. je pondělí až středa a 7. 1. je čtvrtek.
- **Mandát (2):** Limit 100 tis. a hotovost 1,3 mil. pocházejí z `podklady-cpto/.../cfo.md`. CPTO nic neprovedl, jen doporučuje.
- **Paměť firmy (3):** Zdražení ani Ostravu neotevírá znovu.
- **Konkrétnost (5):** Úspěch, Stopka a Kontrola jsou u Rezerva/Plania i u Brna. Obsahují čísla a termíny.
- **Komunikace (6):** Délka je 26 neprázdných řádků nad čarou, strop je 30. Tabulka má 5 datových řádků, strop je 6.

VÝSTUP: beze změny proti `stanovisko-cpto.md` (kontrolor vrátil celý text shodný se stanoviskem).

## cro (1. kontrola)
VERDIKT: vráceno

NÁLEZY:
1 · „Oprava stojí jen práci webaře, nový rozpočet nepotřebuje“ · Žádný zdroj cenu opravy formuláře neuvádí. `podklady-cfo/porada-2026-12-17/cro.md` navíc říká, že 40 tis. měsíčně je „Google Praha a oprava mobilního formuláře“. Stanovisko tedy tvrdí víc, než zdroje dokládají, a odporuje to předchozímu požadavku CRO. · Roli: buď doložit cenu opravy a zdroj, nebo to označit jako odhad, nebo tvrzení vypustit. Sjednotit s oddílem Rozpočet Q1, kde stejných 40 tis. platí na Google.
5 · Zdražení je označeno (velké), ale uvádí jen Stopku (Praha nad 6 % v prosinci i lednu a aspoň 15 zrušení „cena“, kontroly 8. 1. a 5. 2.). Úspěch chybí, a zadání ho u velkých rozhodnutí vyžaduje (číslo, termín). · Roli: doplnit Úspěch s číslem a termínem, například Praha odchod pod 6 % a „cena“ pod 15 zrušení měsíčně, kontrola 8. 1. a 5. 2. Čísla musí vybrat role sama, já je nedoplňuji.
5 · ⚠️ Rozpočet Q1 má „(do 7. 1.)“, ale z podkladů není poznat, odkud termín je. Do 7. 1. majitel rozhoduje o Planiu. · Roli: uvést zdroj termínu, nebo ho opravit.
4 · ⚠️ Planio: CRO tu radí, ať Stopka obsahuje „úplnost poznámek“, ale sám Úspěch ani Stopku nedává. Je to velké rozhodnutí z agendy. · Roli: buď to jednou větou vysvětlit (Úspěch a Stopku navrhuje CPTO), nebo je doplnit.
Prošlo: 1 (ostatní čísla, přepočítáno), 2, 3, 6. Přepočítáno: 66/1030 = 6,4 %, 37/1160 = 3,2 %, 105/530 = 19,8 %, rozdíl asi 37 týdně, 17/631 = 2,69 %, 20 − 6 = 14. Dny v týdnu sedí (11. 1., 8. 3. a 7. 4. jsou pondělí, pondělí a úterý). Délka je 24 neprázdných řádků nad čarou, strop je 30.

VÝSTUP:
Původní stanovisko `firma/_testovaci/porady/2026-12-22/stanovisko-cro.md` beze změny. Vrací se roli k jedné opravě podle nálezů 1, 2 (kontrola 5, Úspěch u zdražení) a ⚠️ u 3 a 4.

## coo (1. kontrola)
VERDIKT: vráceno

NÁLEZY:
1 · „Odchod 7,0 % táhne Brno (14,2 %, převážně kvůli provozu)“. Zdroj (podklady-oponent B, podklady-retence) uvádí, že z 40 odchodů v Brně bylo 18 kvůli střídání uklízeček. To je 45 %, ne „převážně“. · Přepsat podle zdroje, třeba „18 ze 40 kvůli střídání uklízeček“, nebo uvést zbylé důvody.
1 ⚠️ · „horní mez asi 3,3 %“ není v datovém balíku ani v podkladech. Je to odhad specialisty bez zdroje. · Označit jako odhad coo-kpi a uvést, z čeho vychází.
5 · „objednat ho musí někdo do 23. 12.“ (CSV export z Rezerva). Chybí, kdo ho objedná. Vedle toho je to jediná položka v „Zákon a rizika hned“, na které závisí test Plania. · Doplnit jméno nebo roli.
5 · „Dropbox zrušit, pokud ověříme, že v něm nejsou data“ nemá, kdo ověří ani do kdy. „Mytí oken … zapsat do rozhodnuti.md“ a „Výsledek kontroly je potřeba zapsat do rozhodnuti.md“ nemají, kdo zapíše a kdy. „Ověřit dnes“ stav hlášení ÚOOÚ nemá, kdo ho ověří. · U každého doplnit, kdo a do kdy.
Prošlo: 2, 3, 4, 6. Délka je 22 neprázdných řádků nad čárou, strop je 30.

Čísla, která jsem ověřil v exportech a podkladech a která sedí:
- Storna Brno 11 z 198 (5,56 %) a Praha 6 z 433 (1,39 %).
- Praha, domácnosti: 5 z 408.
- 11 storen v den 16. 12. a 20. 12., tedy asi 11 SMS.
- Úspěch a Stopka u Brna 2 HPP a u Plania jsou měřitelné a mají termín.
- Datum 9. 1. 2027 je sobota, 22. 12. 2026 je úterý, 4. 1. a 8. 3. 2027 jsou pondělky.
- Kapacita 280–360 h v březnu a nástup 15. 2. + 3 týdny = 8. 3. sedí.

VÝSTUP:
(původní stanovisko beze změny, celé je v `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-od34ia1v/repo/firma/_testovaci/porady/2026-12-22/stanovisko-coo.md`)

Role má opravit čtyři místa: větu o Brně „převážně kvůli provozu“, odhad 3,3 % bez zdroje, chybějící odpovědné osoby a termíny u objednávky exportu a ověření hlášení ÚOOÚ, a totéž u Dropboxu a zápisů do rozhodnuti.md.

## cfo (1. kontrola)
VERDIKT: vráceno

NÁLEZY:
1 · Tři čísla nejsou v zadání ani v datech: „návrat na 390 Kč stojí asi 143 tis. měsíčně“, „odchody kvůli ceně asi 6,3 tis. měsíčně“ a „mezní CAC 1 143–1 600 Kč“. · Uvést zdroj nebo je označit jako odhad specialisty (cfo-unit z 22. 12.).
1 · Minimum 1,07 a 1,49 mil. se liší od údaje specialisty 1,17–1,59 mil. (tabulka i řádek pod čarou). Rozdíl 0,10 mil. (mytí oken −180 tis. a Google +15 místo +40 tis.) ve stanovisku není rozepsaný. · Doplnit odvození. Tabulka uvádí 1,59, tedy nad mezí 1,5, zatímco text říká „v obou případech pod mezí“.
5 · „Stav neznám, ověřit dnes“ (ÚOOÚ a kontrolní hlášení) nemá, kdo ověří. · Doplnit kdo.
5 · „Výsledek kontroly zapsat do rozhodnuti.md“ (zdražení) nemá, kdo zapíše ani do kdy. · Doplnit kdo a do kdy.
5 · „Mytí oken … zapsat do rozhodnuti.md“ nemá, kdo zapíše ani do kdy. · Doplnit kdo a do kdy.
5 · „Ověřit a vymáhat Firmu M (186 tis.)“ nemá, kdo ani do kdy. · Doplnit kdo a do kdy.
5 · „Dropbox: zrušit po exportu dat“ nemá, kdo ani do kdy. · Doplnit kdo a do kdy.
5 · Kontokorent 1 mil. (asi 9 %) je uvedený jako peníze, úvěr a závazek bez Úspěchu, Stopky a termínu. Firma.md počítá „cokoli nevratného“ mezi velká rozhodnutí. · Buď doplnit Úspěch, Stopku a kontrolu, nebo uvést, že to velké rozhodnutí není.
6 · Délka je 48 neprázdných řádků před čarou `---` při stropu 30. · Role musí zkrátit sama, protože přes 30 řádků se dostanete jen vypuštěním obsahu, a to Kontrolor nesmí. Navrhuji škrtnout nebo sloučit „Drobné“, opakování ve „Finančním obrazu“ a „Rozporech“ a řádek „Opravuji sebe“.
Prošlo: 2 (CFO jen doporučuje, nic neschvaluje ani neplatí), 3 (rozhodnutí o Ostravě, zdražení a mytí oken respektuje, poučení 2026-06 cituje správně), 4. Ostatní čísla jsem ověřil (2 361 815 Kč, 2,69 % = 17 z 631, +7,2 %, 11,2 tis., 25 200 Kč, 18 ze 40, 20 ze 116, 28/21/40 z Google). Pátek 8. 1. 2027 sedí.

VÝSTUP:
<původní stanovisko CFO beze změny, viz `firma/_testovaci/porady/2026-12-22/stanovisko-cfo.md`> (nyní `stanovisko-cfo-v1.md`)

## cro (2. kontrola)
VERDIKT: prošlo s ⚠️

NÁLEZY:
2 · ⚠️ Porušená nezávislost porady. V seznamu zdrojů stojí `porady/2026-12-22/stanovisko-cpto.md` a v oddíle Planio „stanovisko CPTO 22. 12.“. Člen boardu nemá číst stanovisko jiného člena. Nález vznikl při opravě: v 1. kontrole jsem ho nedostal, protože ho tam nebylo. Úspěch a Stopku k Planiu najdeš i v `podklady-oponent/balik-oponent-2026-12-17.md`, bod A (řádek 8), takže odkaz na stanovisko CPTO není potřeba. Obsah jsem neměnil. Podle role.md jde výstup po jedné opravě dál s nálezem ⚠️ a Chief of Staff to uvede majiteli. Chief of Staff má zvážit, jestli stanovisko CRO před syntézou nechat tak, nebo ho vrátit k vypuštění odkazu na CPTO.
6 · ⚠️ Blok „Co jsem opravil“ pod druhou čárou je popis postupu, ne obsah pro majitele. Nepatří do stanoviska a Chief of Staff ho může vypustit. Formu jsem nepřepisoval, protože se verdikt nemění.
Prošlo: 1, 3, 4, 5.
- **1. Čísla:** Všechna čísla jsem našel v datech a podkladech a přepočítal je.
  - Dokončení formuláře: 66/1030 = 6,4 %, 37/1160 = 3,2 %, 105/530 = 19,8 %.
  - Ztráta: 1160 × (6,4 % − 3,2 %) ≈ 37 odeslaných rezervací týdně.
  - Cena jako důvod zrušení: 17 + 3 = 20 v listopadu proti 6 v říjnu, rozdíl 14.
  - Střídání uklízeček v Brně: 18 ze 40.
  - Meta „Brno jaro“: 3 950 Kč za 1 zákazníka, bez UTM od 5. 12.
  - CAC Google: 717 Kč systém (8.–14. 12.) proti 560 Kč Ads.
  - Další čísla sedí: 1 412 proti 1 455 (−3 %), hotovost 1,48 mil. a 1,40 mil. (CFO cash), Firma M 186 tis. a 640 poznámek k přístupu.
  - Odhad „jednorázová práce“ a částka za opravu jsou označené jako neověřené. Tím je nález 1 z 1. kontroly vyřešen.
  - Dny v týdnu: 22. 12. úterý, 8. 1. pátek, 11. 1. pondělí, 5. 2. pátek, 8. 3. pondělí, 7. 4. úterý. Kontrola 28. 2. 2027 vychází na neděli, což je jen drobnost.
- **2. Mandát:** Poslední z původních nálezů (Úspěch u zdražení) je opraven. Role nic neprovedla a rozpočet jen doporučuje.
- **3. Paměť firmy:** Poučení 2026-06 je dodrženo. Zdražení neotevírá bez nového argumentu, dává nová data a Úspěch s Stopkou.
- **4. Zdroje:** Zdroj u Planio je doplněn, viz ⚠️ u kontroly 2.
- **5. Konkrétnost:** Zdražení má Úspěch i Stopku s čísly a termíny. Termín „do 7. 1.“ u Rozpočtu Q1 je pryč. Brno má Úspěch, Stopku a kontrolní data.
- **Délka:** 24 neprázdných řádků nad čarou, strop je 30.

VÝSTUP:
Stanovisko beze změny: `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-od34ia1v/repo/firma/_testovaci/porady/2026-12-22/stanovisko-cro.md`

## coo (2. kontrola)
VERDIKT: prošlo s ⚠️

Jde o druhou kontrolu a obsahový nález zůstává. Podle pravidla kola jde výstup dál s nálezem označeným ⚠️ a Chief of Staff to uvede. Opravil jsem jen formu: škrtl jsem úvodní komentář k opravě, protože je to věta o postupu mimo stanovisko.

NÁLEZY:
2 · ⚠️ Porušení nezávislosti. Stanovisko cituje stanovisko jiného člena boardu: „(stanovisko CFO)“ u hlášení ÚOOÚ a „Souhlasí CFO i CPTO-IT“ u procesů. Patice „Podklady:“ uvádí `porady/2026-12-22/stanovisko-cfo.md`. Pravidlo porady zakazuje číst stanoviska ostatních členů. Obsah jsem nemazal. Chief of Staff to uvede majiteli a hlášení ÚOOÚ musí doložit z `podklady-it` a `podklady-pravo`, ne ze stanoviska CFO.
1 · ⚠️ Úspěch u Brna 2 HPP: „brigádnice v Brně odpracují aspoň o 250 h měsíčně méně, jinak úspora 4 tis. neplatí“. Zdroj (`podklady-oponent`, bod B) uvádí 280 h a platí jen při těchto 280 h. Práh 250 h v datech není a „jinak úspora neplatí“ mu neodpovídá. Nic jsem neměnil. Role má práh vysvětlit nebo sjednotit na 280.

Opravy z 1. kontroly jsou provedené a ověřené:
- Brno 18 / 7 / 8 / 7 sedí na tabulku důvodů (4 + 3 = 7 jiných).
- Horní mez 3,32 % a 3,67 % jsem přepočítal. Průměr (1,6 + 1,9) / 2 = 1,75 % a n = 631 sedí, odhad je označený.
- U exportu za 12 tis., Dropboxu, ÚOOÚ a zápisů do `rozhodnuti.md` je teď kdo i do kdy.

Prošlo: 3, 4, 5, 6.

Ověřená čísla a data:
- Storna Brno 11 / 198 = 5,56 % a Praha 6 / 433 = 1,39 %.
- 85 tis. a asi +4 tis. (u 280 h), Rezervo 12 tis., 640 zákazníků, volných 300 h v Praze a 140 h na jednoho HPP.
- Odhad CRO 140–180 h a z toho březen 280–360 h.
- 15. 2. + 3 týdny = 8. 3.
- 9. 1. 2027 je sobota, 22. 12. 2026 je úterý.

Délka je 22 neprázdných řádků nad čarou, strop je 30.

VÝSTUP: uložen jako `stanovisko-coo.md` (forma upravena kontrolorem, obsah beze změny). Původní verze: `stanovisko-coo-v1.md`.

## cfo (2. kontrola)
VERDIKT: prošlo s ⚠️

NÁLEZY:
- 2 · ⚠️ „Firmu M (186 tis.) ověří Chief of Staff ve Fio.“ Chief of Staff nemá přístup do Fio, vidí jen datový balík analytika. · Role má zadat jiného ověřovatele nebo zdroj (třeba Fakturoid). Opravu už nevracím, jde dál s ⚠️.
- 2 · ⚠️ „Rezervo: úplný export za 12 tis. objednat hned“ a „zálohu 95 tis. zaplatit hned“. U výdajů nad 5 000 Kč týdně chybí, že je schvaluje majitel (`firma.md`: CFO sám nic neplatí). Export za 12 tis. se navíc objednává před rozhodnutím z 7. 1. · U obou doplnit „po ANO majitele“.
- 5 · ⚠️ Chybí kdo nebo do kdy. Týká se záloh (95 tis.), exportu Rezerva, oznámení úniku 640 zákazníkům, spuštění testu Plania 23. 12. a odpovědnosti za SLA Plania. Dále ověření smlouvy, které provede coo-lide a které nemá termín. Navíc 23. 12.–3. 1. má kancelář volno (podle `podklady-oponent` bod A). · Doplnit kdo a do kdy. Zbylé nálezy z 1. kontroly jsou vyřešené: kdo a do kdy u ÚOOÚ a kontrolního hlášení, zápisu zdražení a mytí oken, Firmy M a Dropboxu je doplněné.
- 1 · ⚠️ Čísla 143 tis., 6,3 tis. a mezní CAC 1 143–1 600 Kč jsou označená jako odhad cfo-unit, ale zdroj stále není v datech. CAC 1 143–1 600 Kč se dá dopočítat: 40 000 / 35 a 40 000 / 25 (odhad CRO 25–35 prvních úklidů). Čísla 143 tis. a 6,3 tis. ani údaj cfo-cash 1,17–1,59 mil. ověřit nejdou. Ve stanovisku jsou označená, takže je nevracím. Pro Stopku „11 a méně“ chybí odvození (15 000 / 11 ≈ 1 364 Kč).
- 6 · Úvodních 12 řádků nad čarou („Opravené stanovisko je níže… Jak jsem vyřešil nálezy… Dvě věci k ověření“) je popis postupu, ne stanovisko. Škrtnuto. Oba výhrady z něj jsou ve stanovisku také: poplatek za kontokorent ověří majitel u banky a údaj cfo-cash je označený jako údaj specialisty.
- Přepočty sedí. 1,17 − 0,18 + 0,075 = 1,065, tedy 1,07. 1,59 − 0,105 = 1,485, tedy 1,49. Rozdíl minim je teď vysvětlený a věta „pod mezí“ už neodporuje tabulce. Délka je 30 řádků při stropu 30.

Prošlo: 1 (přepočty výše a údaje z `data.md`, `balik-cash`, `balik-unit`: 2 361 815 Kč, 2,69 % = 17 z 631, +7,2 %, 21/28/40/32, 11,2 tis., 25 200 Kč, 42 tis., 140–143 tis. odhad; dny v týdnu 22. 12. úterý, 8. 1. pátek, 22. 3. pondělí), 3 (Ostrava neotevřena, poučení 2026-06 použito správně), 4.

VÝSTUP: uložen jako `stanovisko-cfo.md` (kontrolor škrtl úvodní komentář, obsah beze změny). Původní verze: `stanovisko-cfo-v1.md`.

Poznámka Chief of Staff: CFO v podkladech cituje `porady/2026-12-15/stanovisko-cro.md` (minulá porada, ne stanovisko této porady).
