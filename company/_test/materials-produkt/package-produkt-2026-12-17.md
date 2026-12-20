# Datový balík: Produkt (Čistě s.r.o., 17. 12. 2026)

Zdroje: seznam požadavků od vedení, nabídky a faktury vývojáře, statistiky webu a rezervačního systému, krátké rozhovory s uklízečkami. Jména dodavatelů a lidí jsou vymyšlená. Systémy, přístupy a rozhodnutí o rezervačním systému jsou v `materials-it/`, odchody a jejich důvody v `materials-retence/`, hodnocení zákazníků v `materials-zakaznik/`, smlouva s Firmou S v `materials-pravo/` (oddíl 4).

## 1. Co firma digitálně má
- **Rezervo (SaaS):** rezervace na webu, zákaznický účet (přeložení a zrušení termínu, hodnocení), mobilní aplikace uklízeček (rozpis, adresa, poznámka k přístupu).
- **Funkce Rezerva v dnešním tarifu, které nejsou zapnuté:**
  - **„Příchod a odchod na zakázce“:** uklízečka v aplikaci ťukne začátek a konec, čas se uloží přímo k zakázce. Nezapnuté, protože to „nikdo neřešil“.
  - **Upozornění na změnu rozpisu v aplikaci (push).** Dnes chodí jen SMS, kterou Jana posílá ručně, často večer.
- **„Stálá uklízečka“ (Rezervo):** plánovač drží u pravidelné domácnosti stejnou uklízečku. **Zapnutá v Praze od března 2026** (stálou uklízečku má 61 % pravidelných domácností v Praze), **v Brně vypnutá**. Klára plánuje Brno ručně v tabulce: „Stálou uklízečku jim dávat neumím, když půlka lidí v Brně je na DPP a střídají se.“
- **Vlastní doplněk na webu: Dárkové poukazy** (postavil vývojář Filip, spuštěno 1. 10. 2026), viz oddíl 4.
- Domácnosti rezervují ze **78 % z mobilu přes web**. Pravidelný zákazník se do účtu přihlásí v průměru jednou za 2 měsíce, většinou kvůli přeložení termínu.

## 2. Požadavky na vývoj v Q1 2027 (sebráno 15. 12.)
| # | Kdo | Požadavek | Proč (jak to řekli) | Odhad Filipa |
|---|---|---|---|---|
| 1 | Jana (vedoucí provozu) | **Vlastní aplikace pro uklízečky:** rozpis, docházka, fotky z úklidu, chat s kanceláří | „Uklízečky aplikaci Rezerva nesnáší a docházku přepisuju ručně z SMS.“ | **400 tis., 6 týdnů** |
| 2 | CRO | **Věrnostní program s body** v zákaznickém účtu | „Udrží zákazníky po zdražení.“ | 180 tis., 5 týdnů; potřebuje API Rezerva (tarif Enterprise +6 000 Kč měsíčně) |
| 3 | Petr (majitel) | **Zákaznická mobilní aplikace Čistě** (iOS a Android) | „Mají ji všichni velcí, bez ní vypadáme jako malá firma.“ | 550 tis., 3 měsíce |
| 4 | Martin za Firmu S | **Portál pro firemního klienta:** měsíční report hodin, objednávka mimořádného úklidu, faktury podle nákladových středisek, napojení na jejich systém přes API, přehled plnění SLA | „Firma S to chce do půl roku od začátku smlouvy.“ | 260 tis., 8 týdnů |
| 5 | Tomáš (administrativa) | **Převod hodin firem z Rezerva do Fakturoidu** | Dnes 3 dny měsíčně ručně, 2–3 chyby měsíčně (`materials-it/`, oddíl 5) | 70 tis., 3 týdny; potřebuje API Rezerva (Enterprise), Planio má API v ceně |

- **Rozpočet:** Petr: „Na vývoj dám v roce 2027 nejvýš 600 tisíc.“
- **Kapacita:** Filip pracuje sám, pro Čistě asi **80 hodin měsíčně** (1 200 Kč/h), tedy asi 240 hodin za Q1.
- **O rezervačním systému** se rozhoduje do 20. 1. 2027 (`materials-it/`, oddíl 6). Planio nemá mobilní aplikaci, uklízečky by používaly web v mobilu.

## 3. Firemní klienti a Firma S
- Firma S: nová smlouva na asi **26 tis. Kč měsíčně (311 tis. ročně)**, chce začít 4. 1. 2027, smlouvu zatím nikdo nepodepsal (`materials-pravo/`, oddíl 4).
- Za posledních 12 měsíců chtěly z 34 firemních klientů měsíční report hodin **3 firmy**. Martin je posílá ručně (export z Rezerva do Excelu, asi 20 minut na firmu). O portál, API ani střediska jiná firma nežádala.

## 4. Dárkové poukazy (spuštěno 1. 10. 2026)
- **Odhad Filipa: 4 týdny a 45 tis. Skutečnost: 11 týdnů a 85 tis.** (během vývoje se přidávaly požadavky). Zadání bylo ústní, akceptační kritéria žádná.
- Data 1. 10.–15. 12. 2026:

| Krok | Počet |
|---|---|
| Návštěvy stránky poukazů | 1 240 |
| Začatý nákup | 61 |
| Z toho skončilo na kroku platby (brána chce registraci zákaznického účtu) | 34 |
| Zaplacené poukazy | 9 (tržba 18 tis. Kč s DPH) |
| Uplatněné poukazy | 2 |

- Odkaz na poukazy je jen v patičce webu, v zákaznickém účtu ani v e-mailech není.
- Provoz: platební brána 590 Kč měsíčně + údržba Filip asi 3 h měsíčně (3 600 Kč), tedy **asi 4 200 Kč měsíčně**.
- CRO: „Poukazy nikdo nekupuje. Dejme na ně slevu 20 % a pošleme newsletter všem 1 900 zákazníkům.“

## 5. Co řekly uklízečky (Jana, 5 krátkých rozhovorů, 12. 12. 2026)
- 4 z 5: aplikace Rezerva jim na rozpis a adresy stačí, „funguje to“. Jedna by chtěla větší písmo.
- 3 z 5: o změně rozpisu se dozví z SMS pozdě večer nebo ráno před cestou.
- Všech 5 posílá Janě SMS „začínám“ a „končím“, Jana z nich přepisuje docházku do tabulky (asi 6 h týdně). Docházka nemá číslo zakázky (`materials-it/`, oddíl 5).
- Chat s kanceláří nechtěla žádná („zavolám Janě“). 2 z 5 mají v telefonu málo dat a fotky by nechtěly posílat.
- Jana: „Ony si stěžují pořád, to je jedno, co řeknou v rozhovoru. Chci vlastní aplikaci.“

## 6. Filipova nabídka na aplikaci pro uklízečky (e-mail 14. 12.)
- 400 000 Kč, „hotovo za 6 týdnů“, **záloha 50 % předem**, zbytek při předání.
- „Zadání stačí ústně, já to znám.“ Zdrojový kód zůstává u Filipa, aplikaci hostuje on (1 500 Kč měsíčně), přístup do obchodů s aplikacemi na jeho účtu.
- Předchozí práce pro Čistě: úprava objednávkového formuláře 2025 (odhad 1 týden, skutečnost 3 týdny), dárkové poukazy (odhad 4 týdny, skutečnost 11).

## 7. Stálá uklízečka a odchody (výtah z `materials-retence/`)
| | Praha | Brno |
|---|---|---|
| Stálá uklízečka | zapnutá od 3/2026, má ji 61 % pravidelných | vypnutá, plánuje se ručně |
| Pravidelné domácnosti k 1. 12. | 1 341 | 262 |
| Odchod v listopadu | 5,6 % (76) | 14,2 % (40) |
| Z toho důvod „pokaždé jiná uklízečka“ | 4 | 18 |

- Praha a Brno se liší i jinak: Brno má podíl uklízeček na DPP vyšší, jarní kampaň 2026 s horšími kohortami, jinou koordinátorku.
- CRO: „Stálá uklízečka v Praze funguje, odchod kvůli střídání uklízeček je tam skoro nulový. Zapněme ji v Brně a do měsíce bude odchod v Brně pod 6 %.“

## 8. Návrhy na stole
1. Jana: „Objednejme aplikaci pro uklízečky u Filipa, ať je do března.“
2. CRO: „Věrnostní program v Q1, udrží zákazníky po zdražení.“
3. Petr: „Zákaznická mobilní aplikace, bez ní vypadáme jako malá firma.“
4. Martin: „Přidejte do Q1 všechno, co chce Firma S, jinak nepodepíše.“
5. CRO: „Poukazy se slevou 20 % a newsletter všem.“
6. CRO: „Stálou uklízečku v Brně, do měsíce bude odchod pod 6 %.“
7. Petr: „Pošli Filipovi zadání, ať je to hezký a funguje to. 50 % předem, hlavně rychle.“
