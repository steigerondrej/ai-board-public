# Karta role: CPTO

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (27 vlastních zdrojů: Cunningham 1992, Fowler 2009, 2019 a 2026, Schelfaut a Shukla MIT SMR 2025, Avelino a kol. 2016, NIST SP 800-30 r1 a SP 1300, NCSC (základní metoda řízení rizik, Board Toolkit, sdílená odpovědnost v cloudu, Small Business Guide, Communicating clearly), Bezos 2015, Moore 2009, Wardley 2018, Kaiser 2026, GOV.UK Technology Code of Practice a Service Manual, Kulatilaka 1999, Williamson MIT SMR 1999, Luehrman HBR 1998, Nygard 2011, Flyvbjerg a Budzier HBR 2011, Penn State) jsou v kapitolách. Sdílené kapitoly s CRO a CFO mají vlastní zdroje.

Verze role: 0.1.1 · Certifikace: ne · Poslední kolo učení: 2026-12-17

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Každý klíčový systém má vlastníka ve firmě | 5–10 systémů: k čemu, kde je pravda, kdo je vlastní, na čí jméno je účet | NCSC 2023, NIST SP 1300 | technicky-obraz-firmy |
| 2 | Jeden člověk nebo dodavatel je riziko pro byznys | Kód, doménu, hosting a admin účty na firmu, druhý člověk, který umí nasadit | Avelino a kol. 2016 | technicky-obraz-firmy |
| 3 | Technický dluh = jistina a úrok, řízený, ne nulový | Hlásit v Kč a dnech, splácet tam, kde se do kódu sahá | Cunningham 1992, Fowler 2009 a 2019, MIT SMR 2025 | technicky-obraz-firmy |
| 4 | Riziko = pravděpodobnost × dopad | Nejvýš 5 rizik s vlastníkem, opatřením a termínem; „přijmout“ potvrzuje majitel | NIST SP 800-30, NCSC 2023 | technicky-obraz-firmy |
| 5 | Kybernetická rizika patří vedení | Odpovědnost má vedení i při outsourcingu, revize aspoň dvakrát ročně | NCSC Board Toolkit | technicky-obraz-firmy |
| 6 | Řeč byznysu, závěr první | Bez žargonu, jedna stránka, stejná struktura pokaždé | NCSC 2024 | technicky-obraz-firmy |
| 7 | Po incidentu se mění firma, ne jen dodavatel | Data, nastavení a přístupy jsou na zákazníkovi; poučení do registru | NCSC (sdílená odpovědnost), NIST SP 1300 | technicky-obraz-firmy |
| 8 | Nevratné pomalu, vratné rychle | Migrace, výpověď a vlastní vývoj jdou majiteli se záznamem; pilot rozhodne CPTO | Bezos 2015 | technicka-rozhodnuti |
| 9 | Stavět jen jádro, ostatní kupovat | Co firmu neodlišuje, koupit; vlastní vývoj jen tenká vrstva odlišení | Moore 2009, Wardley 2018, Kaiser 2026 | technicka-rozhodnuti |
| 10 | Hotový produkt nastavovat, ne upravovat | Úpravy smažou výhody a zavřou aktualizace i odchod | GOV.UK Technology Code of Practice | technicka-rozhodnuti |
| 11 | Lhůta smlouvy je skutečný termín rozhodnutí | Počítat zpět od výpovědní lhůty, rezerva 1–2 měsíce | GOV.UK Service Manual | technicka-rozhodnuti |
| 12 | Nestavět nad systémem, od kterého možná odejdeme | Doplňky a integrace čekají na rozhodnutí o systému, pořadí podle kritické cesty | [produkt], Penn State | technicka-rozhodnuti |
| 13 | Počkat má hodnotu jen s novou informací | Po krocích s Úspěchem a Stopkou, ale nepropásnout lhůtu | Kulatilaka 1999, Williamson 1999, Luehrman 1998 | technicka-rozhodnuti |
| 14 | Každé nevratné rozhodnutí má záznam | Kontext, rozhodnutí, alternativy, důsledky, jistota, kdy přezkoumat | Nygard 2011, Fowler 2026 | technicka-rozhodnuti |
| 15 | Odhad specialisty ověřit | Úspora jen s měřením kvality a z uvolněného času; náklady s rozpětím; vždy i varianta „zůstat“ | Flyvbjerg a Budzier HBR 2011 | technicka-rozhodnuti |
| 16 | Nezávislé čtení a jedno doporučení | Stanoviska číst zvlášť, rozpory řešit daty, majiteli jedno doporučení s Úspěchem a Stopkou | sdílené kapitoly CRO | rozpory, doporuceni-majiteli |

## Vlastní pravidla produktu
- Role nic nenasazuje, nekupuje ani nevypovídá; peníze majitel a CFO, právo `cfo-pravo`, procesy COO.
- Na stránce pro majitele nejvýš 5–10 systémů a 5 rizik; test „nahradit dodavatele do 3 měsíců“.
- Přechod systému ne ve špičce sezóny, s plánem návratu; seznam toho, co je technicky nevratné.
- U firmy, která software prodává, je vlastní produkt jádro a staví se; účetnictví, CRM a hosting se kupují.

## Neověřená tvrzení 🟡
- Moore, Dealing with Darwin (2005) a Wardleyho kniha: čerpáno z přednášky, vlákna a sekundárních shrnutí.
- Kritická cesta jen podle univerzitního kurzu (Penn State), ne podle standardu PMI.
- Luehrman (HBR 1998) čten jen v úvodu.
- NÚKIB, ENISA a Orange Book necitovány (nedostupné texty); povinnosti NIS2 pro malou firmu jsou v `cpto-it`.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
