**Technický obraz:** Celý provoz stojí na Rezervu: zakázky, zákazníci a u 640 domácností kódy a klíče. Admin účet `kancelar@` sdílí celá kancelář a heslo je od 3/2023 stejné, MFA je vypnuté. Data zůstala 15. 12. přes technika podpory a 28. 11. se do účtu někdo přihlásil zvenku. Vlastní záloha není a smlouva o zpracování osobních údajů není podepsaná (podklady-it 2–4, podklady-dodavatele 1). Čísla pro rozhodování jsou slabá. V exportu chybí zrušení pravidelných a docházka, `uklizecka_id` nejde použít a `cena_kc` se po zdražení nezměnila. Fakturoid se od 16. 12. neaktualizoval a GA4 od 3. 12. počítá rezervace dvakrát (data.md, podklady-it 5).

**Hned (bezpečnost a lhůty):** Dnes, protože od 23. 12. do 3. 1. má kancelář volno, a bez peněz (udělá Petr jako správce):
- nové heslo `kancelar@`, uložené mimo `hesla.xlsx`;
- MFA v Rezervu, Googlu, Fakturoidu a CRM;
- přístup podpory Rezerva jen „na vyžádání“;
- faktury z `lenka@` přesměrovat a účet zavřít.

Rezervo poběží do 1. 3. i po výpovědi, takže to platí tak jako tak. Chybí: jestli do 19. 12. odešlo hlášení na ÚOOÚ (patří cfo-pravo). Výpověď podle čl. 12 musí dojít do so 9. 1., takže odeslat nejpozději v pá 8. 1.

| Specialista nebo požadavek | Návrh | Verdikt | Proč |
|---|---|---|---|
| IT, oponent bod A | Planio a výpověď Rezerva podle čl. 12 | Ano, jen po splnění Úspěchu | O 11,2 tis. měsíčně levnější a API, export i smlouva o zpracování jsou v ceně. Smlouva s Rezervem ale skončí 1. 3. a nasazení na 8 týdnů od 11. 1. končí 8. 3. Firma by tak v silném březnu mohla zůstat bez systému. |
| Produkt | Zkusit Planio v mobilu se 3 uklízečkami | Ano, rozšířit | Přidat příchod a odchod na zakázce, to nikdo neověřil. Přidat uklízečku z Brna a jednu, která má v telefonu málo dat (týká se 2 z 5). |
| Majitel, bod 4 | „Google Praha 45 nových“ | Opravit | Číslo 45 není v žádném řezu dat. Rezervační systém má 21 nových z kampaně Praha search a 40 z celého Googlu (lessons/2026-06-ads-konverze). CAC Praha search je 775 Kč, loni 670 Kč. |
| Tomáš, bod 6 | Zrušit Dropbox (1 900 Kč měsíčně) | Ano | Nikdo ho od roku 2024 nepoužívá. Před zrušením přesunout obsah na Drive. |
| CRO, majitel, COO | Věrnostní program 180 tis., vlastní systém 650 tis., automatizace v Rezervu 60 tis., aplikace od Filipa 400 tis., Ostrava od 1. 3. | Ne | Vše je nad limitem CFO 100 tis. Věrnostní program potřebuje API Rezerva (+6 tis. měsíčně). Automatizace by šla do systému, který možná skončí 1. 3. Jeden vývojář je nová závislost (poukazy měly trvat 4 týdny, trvaly 11). U Ostravy platí rozhodnutí z 1. 10., hotovost je 2,36 mil. a podmínka byla 3 mil. |

**Pořadí a peníze na Q1:**
1. Dnes bezpečnost, 0 Kč.
2. Od 4. do 7. 1.: test Plania, zkušební import vzorku a objednat úplný export z Rezerva za 12 tis. Export je potřeba i jako záloha, ať se přejde, nebo ne. Rezerva se písemně zeptat, jestli by při zpoždění běželo ještě 4 týdny navíc.
3. 7. 1. rozhoduje majitel, 8. 1. odchází výpověď a hned se podepíše Planio. Nasazení začne 11. 1., přepnutí nejpozději 22. 2.
4. Až v Planiu: příchod a odchod u každé zakázky (z toho docházka a marže po zakázkách) a převod hodin firem do Fakturoidu přes API.

Jednorázově 42 tis. (zavedení 30 tis. a export 12 tis.), případně 54 tis., pokud se platí i závěrečný export. Je to v limitu CFO 100 tis. Planio pak stojí 14 tis. měsíčně místo 25,2 tis. Chybí: jestli Planio účtuje už během nasazení (souběh by stál až 28 tis.).

**Rozpory a opravy:**
- Porada CPTO 17. 12. tvrdila „všichni souhlasí, je to jasné“. Souhlas test nenahradí: chybí ověření webu v mobilu, příchodu a odchodu, SLA i reference Plania v ČR.
- Storna: Tomáš hlásí 1,2 %, podle definice v metrics.md je to 2,69 % (17 z 631) a hodnota 1,2 % se z exportu zopakovat nedá. Platí 2,69 %, už 3. týden nad 2 %. Brno má 5,56 %.
- Zdražení: oponent uvádí 1 412 proti 1 455 (−3 %), export to nepotvrzuje. Vychází −0,27 % (v roce 2026 chybí 2. 12.), nebo +7,16 % (2. 12. vynechaný v obou letech). Úspěch je splněný v každé verzi. `cena_kc` je ale v exportu za oba roky stejná, takže před předložením ověřit v Rezervu, že se 420 Kč opravdu účtuje.
- CFO uvádí „1,3 mil. koncem února“, výhled ale má na konec února 2 317 tis. a nejnižší bod 1 981 tis. (data.md 4b). Cena Plania tím pádem hotovost neohrožuje.

**Pro majitele k rozhodnutí:**
1. **Planio a výpověď podle čl. 12 (velké, nevratné):** doporučuji ano, ale jen když se do 7. 1. splní Úspěch.
   - **Úspěch k 7. 1.:** všechny 3 uklízečky z testu (1 z Brna, 1 s málem dat) zvládnou bez pomoci ve webu v mobilu rozpis, adresu a příchod s odchodem. Zkušební import 100 zákazníků včetně poznámek sedí 100 ze 100. Planio písemně potvrdí spuštění do 22. 2. a pošle smlouvu o zpracování.
   - **Stopka:** když cokoli z toho chybí, čl. 12 nepoužít, dát řádnou výpověď (smlouva skončí asi v červenci, proti Planiu to stojí navíc 45–56 tis. Kč) a přejít v klidu mezi dubnem a červnem.
   - **Kontrola 15. 3.:** nula ztracených rezervací a storna z naší strany za 1.–14. 3. nejvýš 2 %.
   - Alternativa: řádnou výpověď dát hned. Odpadne riziko v březnu, stojí to 45–56 tis.
2. **Google Praha +40 tis. měsíčně:** nerozhodovat podle „45“. Signál je 21 nových a CAC Praha search 775 Kč, loni 670 Kč. O penězích rozhodují CFO a CRO.
3. **Brno, 2 HPP:** rozhoduje majitel s COO. Technicky nejdřív zapnout v Rezervu stálou uklízečku a příchod s odchodem pro Brno (0 Kč), jinak nepůjde měřit, jestli HPP pomohly. Odchod v Brně ani kapacitu z exportu dnes nespočítáme. Pracovní smlouvy na dobu neurčitou nejsou „test do 31. 3.“.

---
Specialisté: cpto-it řekl, že když Planio do 1. 3. nepoběží, firma zůstane bez systému. Před výpovědí proto musí být objednaný export, Rezervo musí slíbit pár týdnů navíc a Planio musí být podepsané. Řádná výpověď místo čl. 12 stojí proti Planiu asi 44,8–56 tis. Kč.
