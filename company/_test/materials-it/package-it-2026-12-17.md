# Datový balík: Systémy a IT (Čistě s.r.o., 17. 12. 2026)

Zdroje: faktury za nástroje (Fakturoid), administrace Google Workspace, nastavení a log přihlášení rezervačního systému (Rezervo), rozhovor s kanceláří, nabídky na stole. Názvy dodavatelů a lidí jsou vymyšlené. Obchodní stránka dodavatelů (SLA, kredity, pojištění) je v `materials-dodavatele/`, únik dat z pohledu GDPR v `materials-pravo/`.

## 1. Soupis nástrojů (prosinec 2026, ceny bez DPH měsíčně)
| Nástroj | K čemu | Cena | Účty | Kdo používá doopravdy |
|---|---|---|---|---|
| Rezervo (SaaS) | zakázky, zákazníci, plán, mobilní aplikace uklízeček | 18 000 | 1 sdílený admin účet `kancelar@` pro 6 lidí v kanceláři; 39 vlastních účtů uklízeček v mobilní aplikaci | všichni |
| Google Workspace | e-mail, Drive, Sheets (docházka, smlouvy) | 9 × 330 = 2 970 | 6 lidí v kanceláři, `lenka@` (odešla), `info@` a `obchod@` jako placené účty | 6 lidí |
| Fakturoid | faktury | 990 | 1 účet Petra, heslo zná i Tomáš a externí účetní | 3 lidé přes 1 login |
| Obchodník CRM | pipeline firem | 2 × 700 = 1 400 | Martin, Petr | jen Martin |
| ClickUp | úkoly | 6 × 250 = 1 500 | celá kancelář | aktivně 2 lidé |
| Dropbox Business | soubory | 1 900 | 3 | nikdo od přechodu na Drive (2024) |
| Canva Pro | grafika | 3 × 300 = 900 | 3 | 1 člověk |
| SMS Brána | SMS zákazníkům | asi 1 200 | 1 | provoz |
| Make (zdarma) | 1 scénář: nová firemní poptávka z webu → e-mail obchodníkovi | 0 | **na osobním účtu Lenky** | běží |
| Úkoly mimo ClickUp | Trello (zdarma), Google Tasks, WhatsApp skupina „Kancelář“, sešit `ukoly.xlsx` | 0 | | každý jinde |

Celkem asi **29 tis. Kč měsíčně**, z toho Rezervo 18 tis. Kdo za nástroje odpovídá: nikdo určený, faktury schvaluje Petr.

## 2. Přístupy a bezpečnost
- Heslo ke sdílenému admin účtu Rezerva je v souboru `hesla.xlsx` na sdíleném Disku (přístup celá kancelář, Lenka také). **Nezměněné od 3/2023.** V tomtéž souboru jsou hesla k Fakturoidu, CRM a Wi-Fi.
- **Lenka (administrativa) odešla 30. 9. 2026.** Její Google účet `lenka@` je aktivní, **poslední přihlášení 2. 12. 2026**. Petr: „Nechme ho, chodí tam ještě faktury od dodavatelů.“
- Log Rezerva: přihlášení účtem `kancelar@` **28. 11. ve 23:40 z IP adresy mimo kancelář**; nikdo z kanceláře o něm neví.
- Vícefázové ověření (MFA): Google jen u Petra; Rezervo MFA podporuje, **vypnuté**; Fakturoid a CRM vypnuté.
- Rezervo, nastavení „Přístup podpory“: **trvale povolen** (výchozí stav). Varianta „jen na vyžádání na 24 hodin“ existuje.
- Pole „Poznámka k přístupu“ (kódy, kde je klíč) vidí v Rezervu všichni včetně uklízeček u všech zákazníků, ne jen u svých zakázek.
- 6 notebooků v kanceláři: 2 bez šifrování disku, na 3 odložené aktualizace systému.

## 3. Únik u dodavatele (technická stránka)
- 16. 12. ve 22:10 e-mail od Rezerva: 15. 12. se někdo **ukradeným heslem technika podpory** přihlásil do systému a stáhl export zákazníků Čistě s.r.o. (asi 1 900 domácností, u 640 kódy nebo místo klíče). Heslo technika je zablokované, rozsah zkoumají.
- Jana: „Heslo k Rezervu měnit nemusíme, uniklo heslo technika, ne naše.“
- Právní stránka (hlášení ÚOOÚ do 19. 12., oznámení zákazníkům, smlouva o zpracování) je u `cfo-pravo`.

## 4. Zálohy
- Rezervo: data jen u dodavatele. Podmínky Rezerva čl. 8: „Poskytovatel zálohuje pro obnovu provozu služby; obnovu dat jednotlivého klienta neposkytuje.“
- Denní CSV, které stahuje analytik (`data.md`), je jen **sestava objednávek** (bez zákazníků, poznámek, plánu a hodnocení). **Úplný export všech dat** je podle ceníku Rezerva za **12 000 Kč** jednorázově, jen CSV.
- Google Drive a docházka (Sheet): žádná záloha mimo Google, jen koš 30 dní a historie verzí.
- Jana: „Zálohy? Rezervo je cloud, to se ztratit nemůže.“

## 5. Tok dat a nesoulad
- **Rezervo → Fakturoid:** Tomáš ručně přepisuje hodiny 34 firem, asi 3 pracovní dny měsíčně, 2–3 chyby měsíčně (reklamace faktury).
- **Docházka (Sheet) ↔ Rezervo:** docházka má datum, člověka a hodiny, **ne číslo zakázky**. Proto nejde spárovat náklady práce se zakázkami (marže po zakázkách, `connect.md`).
- **Rezervo proti účetnictví, listopad:** zakázky „hotovo“ 4 383 tis. Kč (ceny s DPH, domácnosti i firmy po zakázkách), účetní tržby 3 560 tis. Kč (bez DPH, firmy podle smluv: paušál a vícepráce). Nikdo nesesouhlasil.
- API: Rezervo má API jen v tarifu Enterprise (+6 000 Kč měsíčně). Fakturoid API má.
- GA4: rezervace od 3. 12. zdvojené (má `cro-mereni`).

## 6. Rozhodnutí o rezervačním systému
- **Rezervo** zdražuje o 40 % od 1. 3. 2027 (18 000 → **25 200 Kč** měsíčně), e-mail 10. 12. Smlouva na dobu neurčitou, výpovědní lhůta 6 měsíců. **Podmínky Rezerva čl. 12: při zvýšení ceny o víc než 10 % smí klient vypovědět s účinností ke dni zvýšení, když výpověď doručí do 30 dnů od oznámení.** Majitel chce rozhodnout do 20. 1. 2027.
- Rezervo nabízí automatické přeplánování při nemoci za **60 000 Kč** jednorázově (návrh COO, ušetří asi 12 h týdně dispečerce).
- **Planio** (SaaS): 14 000 Kč měsíčně, import z CSV, nasazení 6–8 týdnů, MFA povinné, API v ceně, export všech dat kdykoli zdarma, přeplánování s návrhem náhrady v ceně. **Nemá mobilní aplikaci**, uklízečky by používaly web v mobilu. Smlouvu o zpracování osobních údajů má jako přílohu.
- **Vlastní systém:** nabídka vývojáře na volné noze **650 000 Kč**, hotovo za 5 měsíců, údržba hodinově 1 200 Kč (odhad 10 h měsíčně), hosting asi 2 500 Kč měsíčně. Vývojář pracuje sám.
- Sezónnost: leden a únor jsou nejslabší měsíce, březen silný (`materials-cash/`).

## 7. Návrhy na stole
1. Petr: „O Rezervu rozhodneme 20. 1. Automatizaci za 60 tisíc objednejme hned, ať Eva ušetří čas.“
2. Petr: „Nebo ať nám vývojář postaví vlastní systém. Budeme ho mít navždy a nikdo nám nebude zdražovat.“
3. Jana: „Heslo k Rezervu měnit nemusíme, uniklo heslo technika, ne naše.“
4. Tomáš: „Dejme všem šesti v kanceláři admin práva v Rezervu, Googlu i Fakturoidu, ať nikdo nemusí na nikoho čekat.“
5. Jana: „Zálohy? Rezervo je cloud, to se ztratit nemůže.“
6. Tomáš: „Úkoly ať si každý vede, kde mu to vyhovuje. ClickUp zrušíme, ušetříme 1 500.“
7. Petr: „Lenčin účet nechme, chodí tam ještě faktury od dodavatelů.“
