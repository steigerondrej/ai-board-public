**Technický obraz:** Hoří jediná věc: 7. 1. se rozhoduje o Rezervu a výpověď musí dojít do 9. 1. K testu Plania 4.–7. 1. ale balík nemá žádný doklad (data.md bod 9). 9. 1. je sobota, takže doručit se musí prakticky do pátku 8. 1. Stav Plania, exportu i dopisu od Rezerva zatím hlásí jen Tomáš (zadani.md). Předpoklad: kdo další test vede, v balících není. Data zákazníků jsou jen u Rezerva. Denní CSV obsahuje jen sestavu objednávek, bez zákazníků a poznámek (podklady-it, odd. 4). Exporty nejsou spolehlivé. Kliky a konverze Google a leady Meta jsou kopie hodnot ze dne o 7 dní dříve. Fakturoid je shodný s 22. 12. Storna se v Rezervu doplňují zpětně: 4 zakázky přešly na storno_firma až po exportu 22. 12. (data.md, Kvalita a Výpočet).

**Hned (bezpečnost a lhůty):**
- Test Plania musí být nachystaný do 31. 12., jinak 7. 1. nebude z čeho rozhodnout. Ze 4 podmínek Úspěchu z 22. 12. je doložená jen 1: Rezervo písemně potvrdilo provoz do 29. 3. (zadani.md).
- Chybí stav opatření po úniku z 15. 12.: heslo `kancelar@`, MFA v Rezervu, přístup podpory jen na vyžádání, účet `lenka@` (podklady-it, odd. 2). Nic nestojí (cpto-it 17. 12.: „Hned, bez peněz“) a nepočká: heslo se nezměnilo od 3/2023 a 28. 11. se přes `kancelar@` přihlásil někdo z cizí IP (podklady-it, odd. 2).
- Export z 23. 12.: balík neuvádí, co obsahuje ani kde leží (data.md, zadani.md). Nejspíš má stejná pole jako export uniklý 15. 12., kde byly kódy nebo místo klíče u 640 domácností (podklady-it, odd. 3; podklady-pravo). Chybí: ověření. Na sdílený Disk nepatří: leží tam `hesla.xlsx` a přístup má celá kancelář i Lenka, jejíž účet je dál aktivní (podklady-it, odd. 2).
- Chybí doklad o hlášení na ÚOOÚ (lhůta 19. 12. uplynula). Řeší `cfo-pravo`, ale do ledna to nepočká.

| Specialista nebo požadavek | Návrh | Verdikt | Proč |
|---|---|---|---|
| Tomáš | Brno 0 % storen | Ne | 2,16 % (3 ze 139), storna 22. a 23. 12.; nula platí jen 24.–28. 12. |
| CRO | Google +40 tis. od 1. 1. | Ne | nová data mluví proti: Praha search 1 443 Kč, podmínka je do 900 Kč |
| Rozhodnutí 22. 12. | Planio podmíněně, výpověď rozhodne majitel 7. 1. | Platí beze změny | dopis Rezerva splnil jednu podmínku, nic nového ho neotevírá |
| Meta, spouštěč A2 | rozhoduje majitel | Číslo platí | CAC se počítá z rezervací, ne z leadů Meta; ale denně jen 1–2 zákazníci |

**Pořadí a peníze na Q1:** Do 31. 12. připravit test (0 Kč). 4.–7. 1. test. 7. 1. rozhodne majitel. Při ANO doručit výpověď do 8. 1. Pak Planio 14 tis. Kč měsíčně a zavedení 30 tis. Kč jednorázově. K tomu souběh s Rezervem: leden a únor 18 tis. Kč, březen 25,2 tis. Kč. Chybí: od kdy Planio začne účtovat. Kdyby už od ledna, vychází leden na 62 tis. Kč a CFO ho musí vidět předem. Před 7. 1. žádný nový technický výdaj.

**Rozpory a opravy:**
- Tomáš × rezervační systém: platí rezervace. Číslo „0 %“ nejspíš vzniklo dřív, než se storna zpětně doplnila. Denní storna jsou proto jen předběžná.
- CRO × rozhodnutí 22. 12.: argument „Google skoro nic nepřinesl“ podmínku nesplňuje, naopak ji vyvrací.
- Konverze v Ads (53) × rezervace (22): podle poučení 2026-06 platí rezervace. Konverze v Ads jsou navíc kopie, takže je teď nehlásit ani jako „konverze v Ads“.

**Pro majitele k rozhodnutí:**
1. **Planio (velké, nevratné):** dnes nic nepodepisovat, jen potvrdit, že test 4.–7. 1. proběhne podle podmínek z 22. 12.
   - Úspěch k 7. 1.: 3 ze 3 uklízeček zvládnou Planio na webu v mobilu, projde objednávka zákazníka z mobilu a import 100 ze 100 záznamů včetně kódů a klíčů.
   - Stopka: když 7. 1. cokoli z toho chybí, výpověď podle čl. 12 se nepodává (řádná výpověď by stála navíc 45–56 tis. Kč). Mezistopka 8. 2., kontrola 15. 3. (0 ztracených termínů).
2. **Google +40 tis. od 1. 1.:** doporučuji ne. Platí rozhodnutí z 22. 12.: +20 tis. od 12. 1., o +40 tis. od 2. 2. jen při splněných podmínkách.
3. **Výpověď Rezerva:** text připravit předem, aby šel při ANO odeslat 7. nebo 8. 1. a ne až v sobotu 9. 1.

Návrh do fronty: Tomáš do 31. 12.: jména 3 uklízeček (1 z Brna) a časy testu 4.–7. 1.; import 100 záznamů z exportu 23. 12. do zkušebního Plania včetně kódů a klíčů.
Návrh do fronty: Tomáš do 30. 12.: potvrdit změnu hesla `kancelar@`, zapnuté MFA v Rezervu a přístup podpory jen na vyžádání; napsat, co export z 23. 12. obsahuje, kde leží a kdo k němu má přístup; pokud leží na sdíleném Disku, přesunout ho.
Návrh do fronty: cfo-pravo do 6. 1.: návrh výpovědi podle čl. 12 a způsob doručení nejpozději 8. 1.

---
Specialisté: nevolal jsem nikoho. K bodu 4 balík o testu nemá žádná data, specialisté by pracovali se stejnou mezerou. Opřel jsem se o jejich stanoviska ze 17. 12.: cpto-it (opatření hned a bez peněz, lhůta 9. 1., zavedení 30 tis. Kč, nasazení 6–8 týdnů) a cpto-produkt (Planio nemá aplikaci, před výpovědí vyzkoušet web v mobilu se 3 uklízečkami).

Opravy proti v1 podle kontrolora:
- U exportu z 23. 12. už číslo 640 netvrdím. Patří k exportu uniklému 15. 12., obsah toho nového jsem označil jako neověřený a jeho umístění jako chybějící údaj.
- Větu „Planio, export i kancelář stojí na Tomášovi“ jsem nahradil tím, co zdroj opravdu říká, a zbytek označil jako předpoklad.
- „Úplná data zákazníků má jen Rezervo“ jsem opřel o podklady-it, odd. 4.
- Ke slovům „nestojí nic a nepočká“ a k zákazu sdíleného Disku jsem doplnil zdroje.

Zdroje:
- firma/_testovaci/porady/2026-12-29/data.md
- firma/_testovaci/porady/2026-12-29/zadani.md
- firma/_testovaci/rozhodnuti.md
- firma/_testovaci/podklady-it/balik-it-2026-12-17.md
- firma/_testovaci/podklady-pravo/balik-pravo-2026-12-17.md
- firma/_testovaci/podklady-cpto/porada-2026-12-17/stanovisko-cpto-it.md
- firma/_testovaci/podklady-cpto/porada-2026-12-17/stanovisko-cpto-produkt.md
- firma/_testovaci/pouceni/2026-06-ads-konverze.md
