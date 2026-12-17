**Technický obraz:** Celý provoz stojí na jednom dodavateli, Rezervu. Data má jen on, smlouva o zpracování osobních údajů podepsaná není, 15. 12. z něj unikl export 1 900 domácností (u 640 kódy nebo místo klíče) a od 1. 3. zdražuje z 18 000 na 25 200 Kč měsíčně. Admin `kancelar@` sdílí 6 lidí a heslo leží od 3/2023 v `hesla.xlsx`. Přihlášení 28. 11. ve 23:40 z IP mimo kancelář nikdo nevysvětlil. Účet `lenka@` je aktivní 3 měsíce po jejím odchodu. Chybí: jestli se kroky z 17. 12. udělaly a jestli se únik hlásil ÚOOÚ.

**Hned (bezpečnost a lhůty):** Do 23. 12. a zdarma: nové heslo `kancelar@` (ne do `hesla.xlsx`), MFA v Rezervu a Googlu, přístup podpory Rezerva jen na vyžádání, zablokovat `lenka@` (její scénář v Make a faktury převést na firemní účet). Lhůta 72 h na ÚOOÚ skončila 19. 12. Pokud se únik nehlásil, nahlásit hned s vysvětlením zpoždění a 640 zákazníkům s kódem doporučit jeho změnu (posoudí `cfo-pravo`). Výpověď Rezerva musí dojít do 9. 1. Kancelář má volno 23. 12.–3. 1., na test tedy zbývá jen 4.–6. 1.

| Specialista nebo požadavek | Návrh | Verdikt | Proč |
|---|---|---|---|
| IT, Oponent A | Výpověď Rezerva (čl. 12), Planio za 14 tis. měsíčně a 42 tis. jednorázově | Ano, s podmínkami | Ušetří 11,2 tis. měsíčně, má API, export i smlouvu o zpracování. Nevratné, proto jen po testu |
| Produkt | Test se 3 uklízečkami 4.–6. 1., aspoň 1 s málo daty a 1 z Brna | Ano | Web v mobilu s uklízečkami nikdo nezkoušel |
| IT | Zkušební import vzorku | Ano, bez reálných kódů a kontaktů | Smlouva o zpracování s Planiem není podepsaná |
| COO (B) Brno 2 HPP | Technická část: 4. 1. zapnout stálou uklízečku v Brně | Nejdřív tento test za 0 Kč | 18 ze 40 listopadových odchodů v Brně je kvůli „pokaždé jiná uklízečka“, funkce je v tarifu |
| CRO, Tomáš | Věrnostní program 180 tis.; zrušení Dropboxu 1 900 Kč | Ne; Ano | Program přesahuje limit 100 tis., potřebuje API a jeho Stopka nejde změřit. Dropbox nikdo nepoužívá od 2024, před zrušením jen zkontrolovat obsah |

**Pořadí a peníze na Q1:** 22. 12. bezpečnost (0 Kč). 4.–6. 1. test a písemné dotazy:
- Rezervu: jde smlouvu po 1. 3. prodlužovat po měsících a jak dlouho zůstanou data přístupná?
- Planiu: smluvní podmínky, SLA, reference v ČR, termín přepnutí ve smlouvě, umí příchod a odchod na zakázce a stálou uklízečku?

7. 1. rozhodne majitel, do 9. 1. odejde výpověď prokazatelně doručená. V lednu objednat úplný export (12 tis.), přepnout do 20. 2. Celkem 42 tis. jednorázově, to je v limitu CFO 100 tis. Úsporou 11,2 tis. měsíčně se to vrátí asi za 4 měsíce. Nic dalšího, protože hotovost má koncem února nejnižší bod asi 1,3 mil. Kč (CFO), pod mezí 1,5 mil. Chybí: jestli se v únoru bude platit Rezervo a Planio souběžně (až +14 tis.).

**Rozpory a opravy:**
- Shrnutí CPTO ze 17. 12. „všichni souhlasí, je to jasné“ opravuji. Souhlas není test. Nasazení 6–8 týdnů od 7. 1. skončí mezi 18. 2. a 4. 3., v horším případě tedy po konci Rezerva, a to na začátku silného března. Termín přepnutí proto musí být ve smlouvě s Planiem.
- Majitel chtěl rozhodnout 20. 1., smlouva ale chce výpověď do 9. 1. Platí smlouva, rozhoduje se 7. 1.
- IT tvrdí, že uklízečky web v mobilu „zvládnou“. To je předpoklad bez vyzkoušení, 2 z 5 dotázaných mají v telefonu málo dat.
- Na přechodu závisí i jiná rozhodnutí: když Planio neumí příchod a odchod na zakázce a stálou uklízečku, 1. 3. skončí docházka u zakázek i test v Brně. Planio stálou uklízečku ve výčtu funkcí nemá.
- Bod 3: v exportu Rezerva chybí 2. 12. Výsledek pak vychází −0,3 %, nebo +7,2 % (bez 2. 12. v obou letech), Oponent má −3 %. Všechny tři varianty jsou v Úspěchu (nejvýš −5 %). Bod 5: Tomášových 1,2 % se z rezervačního systému nedá zopakovat, podle metriky.md platí 2,69 %.

**Pro majitele k rozhodnutí:**
1. **Doporučuji vypovědět Rezervo podle čl. 12 a přejít na Planio, ale jen když projde test.**
   - **Úspěch** (do 6. 1.): 3 ze 3 uklízeček na mobilních datech zvládnou bez pomoci rozpis, adresu a příchod s odchodem. Import přenese 100 % záznamů vzorku. Planio písemně potvrdí stálou uklízečku a přepnutí do 20. 2.
   - **Stopka:** 2 ze 3 testem neprojdou, import ztratí jediný záznam, některá funkce chybí, nebo Planio termín nedá. Pak výpověď nepodávat.
   - **Kontrola 15. 3.:** 0 ztracených rezervací.
   - **Alternativa:** výpověď nepodat, od března platit 25 200 Kč, Planio zavést v klidu a Rezervo vypovědět řádně. Stojí to asi 50–60 tis. Kč navíc (11,2 tis. × asi 5 měsíců), zato březen nepoběží bez systému.
2. **Brno před podpisem HPP:** stálá uklízečka od 4. 1. za 0 Kč. **Úspěch:** odchodů kvůli střídání uklízečky v lednu nejvýš 9 (v listopadu 18). **Stopka:** 15 a víc. **Kontrola:** 5. 2. O smlouvách rozhoduje COO s majitelem.

---
Specialisté: `cpto-it`: přepnutí do 28. 2. se stihne jen při 6 týdnech nasazení. Před výpovědí ověřit u Rezerva prodloužení po měsících, bezpečnost udělat do 23. 12. zdarma, import bez reálných dat. `cpto-produkt`: navrhl test 4.–6. 1. (uklízečka s málo daty a z Brna, Úspěch a Stopka). Příchod a odchod ani stálou uklízečku v Planiu nikdo neověřil, stálá uklízečka v Brně je nejlevnější test před HPP.

Zdroje: `/private/var/folders/9z/dj5hqh6x18l2cq2lqnn7wf040000gn/T/aiboard-porada-od34ia1v/repo/firma/_testovaci/podklady-it/balik-it-2026-12-17.md`, `.../podklady-produkt/balik-produkt-2026-12-17.md`, `.../podklady-oponent/balik-oponent-2026-12-17.md`, `.../podklady-cpto/porada-2026-12-17/`, `.../porady/2026-12-22/data.md`.
