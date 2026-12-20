# Data firmy

Všechno jen čtení. Zápisy do systémů jen po „ano“ majitele. Exporty jsou ve složce `exports/` (popis sloupců v `exports/README.md`).

| Zdroj | Co v něm je | Přístup | Které role ho čtou | Známé chytáky |
|---|---|---|---|---|
| Rezervační systém | objednávky, storna, pravidelnost, hodnocení zákazníků (1–5), kdo úklid dělal | export CSV denně | CRO, COO, analytik | **jediný zdroj pravdy pro počet objednávek** |
| Google Ads | útrata, kliky, „konverze“ | konektor | CRO reklama | konverze počítají i telefonáty kratší než 30 s, nadhodnocuje zhruba o čtvrtinu (lessons/2026-06-ads-conversions.md) |
| Meta Ads | útrata, leady | konektor | CRO reklama | |
| Fakturoid | vydané faktury, platby, dlužníci | konektor | CFO | firemní klienti platí se splatností 30 dní |
| Fio banka | zůstatek, pohyby | export týdně | CFO cash | |
| Docházka a směny (Google Sheet) | odpracované hodiny po lidech, směny | čtení | COO | DPP limit 300 h ročně na člověka |
| Smlouvy s firmami (Google Sheet) | klient, sazba, hodiny měsíčně, konec smlouvy | čtení | CRO obchod, CFO | |
| **Marže po zakázkách** | **není napojeno** | | | náklady práce nejsou spárované se zakázkami (viz connect.md) |
