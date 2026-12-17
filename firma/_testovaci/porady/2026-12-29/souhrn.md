# Porada 29. 12. · Svátky: 375 objednávek (−33,3 %), propad jen 24.–27. 12., 28. 12. už 82; bacha, lhůty propadly
## K podpisu (3)
Lhůty · pojistné 600 tis. Kč a záloha 95 tis. Kč jsou podle Fio k 24. 12. po splatnosti, ÚOOÚ nedoložen.
Návrh CFO a COO: ty dnes ÚOOÚ, do 30. 12. platby, do 31. 12. závěrka do sbírky listin, účetní DPH a KH.
ANO / NE / upravit · platí do 30. 12. · když neodpovíš: nic se nezaplatí ani nepodá a penále poroste.
A2 Meta · „Brno jaro“ stála 21.–27. 12. 3 897 Kč a nepřivedla ani jeden první úklid.
Návrh CRO: „Brno jaro“ dnes pozastavit, zapnout až po nástupu nových v Brně.
ANO / NE / upravit · platí do 5. 1. · když neodpovíš: běží dál za asi 3,9 tis. Kč týdně.
Planio · na rozhodnutí 7. 1. není nic doloženo: export z Rezerva ani výsledky testu ve složce nejsou.
Návrh COO a CPTO: zamknout export, test 4.–6. 1., ty do 31. 12. podepíšeš smlouvu o zpracování s Planiem.
ANO / NE / upravit · platí do 30. 12. · když neodpovíš: 7. 1. platí Stopka z 22. 12., řádná výpověď.
## Rozpory
- Hotovost: 22. 12. nejnižší bod 1,528 mil. Kč (+20 tis.) × CFO teď 1,01 mil.; silnější data CFO, +20 tis. otevře 5. 1.
- Brno storna: Tomáš 0 % × balík 2,16 % (3 ze 139); silnější data balík (definice z metriky.md), shoda všech rolí.
## K vědomí
- Google +40 tis. od 1. 1. se neotvírá (rozhodnuti.md 22. 12.), CRO ho stáhl: CAC Praha search 1 443 Kč, podmínka 900.
- A1 neprovádím, CRO reklama radí počkat do 5. 1. (3 první úklidy); změny z retra P2026-12-22-4 dnes propadají, znovu 5. 1.
- ⚠️ Kontrolor: COO a CPTO místy píšou „po lhůtě“ a „chybí“, kde data říkají „nedoloženo“; CPTO zpřísnil kritéria testu Planio.

---

# Syntéza (Chief of Staff)

Podklady: `agenda.md`, `data.md` (původní `data-v1.md`), `stanovisko-{cro,coo,cfo,cpto}.md` (původní `-v1`), `kontrolor.md`. `dotazy.md` ani oponentura nejsou: rozpor mezi rolemi k doplňujícím dotazům nevznikl a k podpisu není velké rozhodnutí.

## Průběh
- Analytik: balík měl nad čarou 37 řádků, vrácen jednou ke zkrácení (25 řádků).
- Délka před kontrolorem: CPTO 31 řádků, vráceno ke zkrácení (29). Ostatní pod stropem (CRO 22, COO 26, CFO 24). Řádky před kontrolorem jsem počítal ručně podle pravidla skriptu (sám nemám Bash). Závěrečný `kontrola_porady.py` spustil pomocný agent: PROŠLA, 23 v pořádku, 0 chyb.
- Kontrolor 1. kolo: vrácena všechna 4 stanoviska. Po jedné opravě: CRO prošlo s ⚠️ („chyběla poptávka, ne rozpočet“ je výklad, ne fakt), COO prošlo s ⚠️ (DPH, KH a záloha „po lhůtě“ místo „nedoloženo“; „bez smlouvy nejde import“ je úsudek; § 39 bez termínu), CFO upraveno kontrolorem (škrtnuta opakování), CPTO prošlo s ⚠️ (potvrzení Rezerva „chybí“ místo „nedoloženo“; Úspěch a Stopka testu Planio přepsané proti rozhodnuti.md 22. 12.: „objednávka z mobilu se objeví v rozpisu“ místo „projde objednávka zákazníka z mobilu“ a Stopka „k 6. 1.“ místo 7. 1.).
- Kontroly Úspěchů a Stopek s termínem do 5. 1.: žádná. Nejbližší: Planio 7. 1., Brno smlouvy 12. 1., sesouhlasení 229 tis. a účtování 420 Kč 7. 1.

## Návrhy
| Návrh | Navrhl | Čísla | Velké | Kam |
|---|---|---|---|---|
| Zákonné lhůty: ÚOOÚ, pojistné a záloha, DPH a KH, výzva ke KH, závěrka | CFO, COO (CPTO připomíná ÚOOÚ) | pojistné 600 tis., záloha 95 tis., DPH asi 420 tis., odhad pokuty 30 tis., penále asi 190 Kč denně (odhad CFO) | ne | k podpisu P2026-12-29-1 |
| A2: pozastavit Meta „Brno jaro“ | CRO (CFO, COO souhlasí) | 3 897 Kč, 0 prvních úklidů z 24 leadů | ne, vratné | k podpisu P2026-12-29-2; A2 je „učí se“, rozhoduje majitel |
| Planio: zamknout export, test 4.–6. 1., smlouva o zpracování, výpověď připravit | COO, CPTO (CFO: připravit výpověď do 5. 1.) | export 12 tis. a zavedení 30 tis. jednorázově; Rezervo 25 200 Kč proti Planiu 14 000 Kč měsíčně | provádí velké rozhodnutí 22. 12., samo ne | k podpisu P2026-12-29-3 (obsahuje podpis smlouvy majitelem) |
| Google +40 tis. od 1. 1. | CRO 28. 12., stáhl | CAC Praha search 1 443 Kč (z 11) proti podmínce 900 | ne | neotvírá se (rozhodnuti.md 2026-12-22), všechny 4 role proti |
| +20 tis. od 12. 1. otevřít znovu 5. 1. po sesouhlasení | CFO | nejnižší bod s +20 tis. asi 1,01 mil. Kč | ne | nový argument (přepočet hotovosti), na poradu 5. 1., do té doby nic nepropadá |
| CFO: sesouhlasit start výhledu do 5. 1. místo 7. 1. | CFO | rozdíl 229 380 Kč | ne | práce role, nic k podpisu |
| A1 přesun Meta | spouštěč splněn, CRO reklama doporučuje neprovést | 4 267 proti 1 188 Kč, jen 3 první úklidy | ne | neprovedeno: specialista doporučil neprovést, rozhoduje majitel (proaktivita.md, 16. 12.); znovu 5. 1. |
| Mobilní formulář, Dropbox, automatizace 60 tis., kontokorent | CRO, CPTO | | | počkají do ledna, do 5. 1. nepropadají |

## Rozpory
- Hotovost: rozhodnuti.md 22. 12. počítalo nejnižší bod 1,528 mil. Kč (+20 tis.) a asi 1,488 mil. (+40 tis.). CFO po přepočtu (Fio 24. 12., neodešlé pojistné, záloha a DPH, sezóna 72/83/94 %, bez Firmy M) 1,04 mil. bez navýšení, 1,01 mil. s +20 tis., 0,96 mil. s +40 tis.; pod mezí 1,5 mil. souvisle od 11. 1. COO: kdyby neodešly ani mzdy 950 tis., zbude asi 0,88 mil. Kč. CRO a CPTO citují čísla z 22. 12. Nejde o spor o doporučení (všichni proti +40 tis. od 1. 1.), jen o výchozí čísla; silnější data CFO. Doplňující dotazy jsem nevolal.
- Brno storna: Tomáš 0 % × data.md 2,16 % (3 ze 139). Nula vychází jen za 24.–28. 12. Všechny role shodně za data.
- Planio, kritéria testu: CPTO je zpřísnil proti rozhodnuti.md 22. 12. (viz Průběh). Platí znění z 22. 12., změnu by musel schválit majitel; upozorním 7. 1.

## Svátky (detail)
Objednávky domácností 375 (loni 562, −33,3 %), mimo pásmo jen 24.–27. 12. (17, 14, 25, 57 proti loňským 84, 78, 90, 74); 21.–23. 12. 262 (loni 236); 28. 12. 82. První úklidy 74 (loni 149). Storna zákazníkem 13,2 % (59 ze 447), loni 2,8 %. Storna z naší strany 1,57 % (7 z 447). Hodnocení 4,59, 28. 12. 4,67. CAC Meta 2 126 Kč, CAC Google 1 375 Kč. Příčinu propadu z dat nikdo nevyčte; CRO navrhuje rozpad podle kanálu a města (analytik do 5. 1.).

## Pod čarou k položkám
**P2026-12-29-1** · Navrhli CFO a COO, nikdo nesouhlasí. Upravit jde: termíny a kdo co dělá. Detail kroků ve `fronta.md`. Výzva ke KH a pokuta 30 tis. Kč jsou odhad CFO z předchozí porady, výzvu nikdo neviděl. Kontrolor ⚠️ u COO: DPH, KH a zálohu podává jako „po lhůtě“, data dokládají jen „nedoloženo“ (u zálohy Fio k 24. 12. platbu nemá).
**P2026-12-29-2** · Navrhl CRO, CFO a COO souhlasí. Upravit jde: nechat běžet do 5. 1. za asi 3,9 tis. Kč, než doběhne A/B test na `/brno`. Kontrola 5. 1. (CRO): když pražské kampaně Meta budou nad 1 350 Kč 3 dny po sobě, A2 na horší z nich.
**P2026-12-29-3** · Navrhli COO a CPTO, CFO chce navíc výpověď připravenou k podpisu do 5. 1. Upravit jde: termíny, rozsah testu. Stopka z 22. 12. doslova: „cokoli chybí → řádná výpověď (+45–56 tis. Kč); mezistopka 8. 2.“ Kontrolor ⚠️: „bez smlouvy nejde import“ je úsudek COO, ne fakt.

## Návrhy úkolů lidem (jen návrhy, nastaveni.md)
Kromě položek fronty: analytik do 5. 1. rozpad objednávek a storen zákazníkem za 24.–27. 12. podle kanálu a města (CRO); CRO reklama do 12. 1. CAC Praha search za 4.–10. 1. proti 900 Kč a 5.–11. 1. 2026 (CRO); Tomáš do 5. 1. proč se export Fakturoidu od 7. 12. nemění (CPTO); CFO do 5. 1. sesouhlasit start výhledu (CFO).

## Paměť firmy a proces
- Rozhodnutí 22. 12. platí beze změny; nic se neotvírá.
- Pohledávky 69 400 Kč v pásmu jen zdánlivě: Fakturoid třetí export beze změny, chybí Firma M (186 tis.); s ní asi 255 tis. Kč nad hranicí 150 tis. (CFO).
- Chybí v datech: export Rezerva a výsledky testu Planio, hodiny u zakázek (420 Kč/h nejde ověřit), rozpad plateb ve Fio, zrušení pravidelných (backlog napojení, návrh analytika).
- Změny z retra 22. 12. (P2026-12-22-4): platnost dnes končí bez rozhodnutí; tohle je jedna připomínka, pak v týdenním souhrnu.
