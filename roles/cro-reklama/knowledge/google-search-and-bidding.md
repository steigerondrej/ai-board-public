# Google Ads: vyhledávání a nabídky
Ověřeno: 2026-12-16 · Platnost: 3 měsíce (do 2027-03-16) · Zdroje: [1]–[8]
Kontext: platí pro vyhledávací kampaně a Performance Max malých CZ firem s rozpočtem zhruba 20–200 tis. Kč měsíčně. Neplatí pro účty s velkým počtem konverzí (stovky týdně), tam se dá rozhodovat rychleji. Čísla jsou z nápovědy Google Ads k datu ověření, Google je mění často.

## Pravidla a postupy
- Shody klíčových slov jsou tři: volná (výchozí, nejširší, ukáže se i na související dotazy), frázová (v uvozovkách, dotaz musí obsahovat význam slova) a přesná (v hranatých závorkách, stejný význam nebo záměr, nejmenší dosah) [1].
- Volnou shodu Google výslovně páruje s chytrými nabídkami: bez Smart Bidding volnou shodu nepoužívat [1].
- Vylučující slova nechytají blízké varianty: synonyma a jednotné či množné číslo je nutné přidat ručně, překlepy a velikost písmen se řeší samy [2]. Volná vylučující shoda blokuje jen dotazy se všemi slovy, frázová jen ve stejném pořadí, přesná jen přesně ten dotaz [2]. Slovo za 16. slovem dlouhého dotazu se neuplatní [2].
- Přehled hledaných výrazů neukazuje dotazy s malým objemem (ochrana soukromí), takže nikdy nevidíme vše, za co platíme [3]. Nerelevantní výrazy z něj přidávat jako vylučující slova [3].
- Smart Bidding: Maximalizace konverzí a Cílová CPA (co nejvíc konverzí při daném rozpočtu nebo ceně za konverzi), Maximalizace hodnoty konverzí a Cílová ROAS (hodnota a návratnost) [4]. K vyhodnocení Google doporučuje posledních 30 dní a aspoň **30 konverzí** (u Cílové ROAS **50**) [4].
- Stav „Učení“ trvá **nejvýš 7 dní** a spouští ho jen strukturální změny: nová nebo znovu zapnutá strategie, přidání či odebrání kampaní, sestav nebo klíčových slov, změna cílů konverzí [5]. Změny rozpočtu, cílové CPA/ROAS, cílení a reklam ho **nespouštějí** [5].
- Výkon se po změně cíle ustálí za **1–2 konverzní cykly**; hodnotit za **2 konverzní cykly nebo 2 týdny** (co je delší) a se započtením zpoždění konverzí [5]. Víc změn cíle v jednom konverzním cyklu nedělat bez jasného důvodu [5]. Konkrétní procento „bezpečné“ změny rozpočtu nebo cíle Google na této stránce neuvádí [5].
- Rozpočet je průměrný denní: v jednom dni může kampaň utratit **až 2× denní rozpočet**, za měsíc **nejvýš 30,4× denní rozpočet** [6].
- Performance Max je kampaň řízená cílem přes všechny kanály Google (Vyhledávání, YouTube, Display, Discover, Gmail, Mapy); Google ji doporučuje při jasném konverzním cíli (prodej, leady) a když nechcete omezovat umístění [7]. Vyhledávací kampaň s **přesnou shodou** má před PMax přednost, témata vyhledávání PMax mají stejnou prioritu jako frázová a volná shoda [7]. Nejnižší navržený rozpočet je podle Google „minimum doporučené“ [7].
- Měření konverzí: Google tag na webu (stav „Aktivní“ až po první konverzi nebo testovací události), v EHP správně nastavený Consent Mode; import offline konverzí jen s GCLID **do 90 dní**, zpracování **24–48 h** [8]. Chybné nastavení konverzí brání Smart Bidding optimalizovat [8].

## Jak to Výkonnostní reklama používá
- Před každým návrhem na chytré nabídky ověří, že v posledních 30 dnech je v kampani aspoň 30 konverzí z firemního systému; pod tím navrhne spíš sloučení kampaní nebo dočasně Maximalizaci konverzí bez cíle a označí to jako málo dat.
- Volnou shodu navrhne jen tam, kde běží Smart Bidding a měření konverzí je ověřené [1][8]; jinak frázová a přesná.
- Každý týden projde hledané výrazy, navrhne vylučující slova včetně variant (jednotné, množné číslo, synonyma) [2][3] a zapíše, kolik útraty šlo na dotazy, které se nedají zobrazit.
- Návrhy změn cíle CPA dává nejvýš jednou za konverzní cyklus a výsledek hodnotí až po 2 týdnech [5]; ve vlastní kontrole drží „datum poslední změny“ u každé kampaně.
- Výkyv útraty v jednom dni do 2× denního rozpočtu nebere jako chybu; hlídá měsíční součet proti 30,4× [6].
- PMax navrhne jen při funkčním měření konverzí a rozpočtu aspoň na úrovni nejnižšího doporučení; brand a klíčové dotazy chrání přesnou shodou ve vyhledávání [7].
- 🟡 Velikost jednorázové změny rozpočtu nebo cíle (běžně uváděných ±15–20 %) Google na ověřených stránkách neuvádí; jde o produktovou opatrnost, ne pravidlo platformy.

## Časté chyby
- Volná shoda s ručními CPC: platí se za široké a nerelevantní dotazy [1].
- Vylučující slovo v jednom tvaru a víra, že pokrývá i ostatní [2].
- Hodnocení kampaně den nebo dva po změně cíle, místo 2 týdnů [5].
- Rozdělení malého rozpočtu do mnoha kampaní, kde žádná nedosáhne 30 konverzí za 30 dní [4].
- Spuštění PMax bez ověřeného tagu a Consent Mode [7][8].

## Zdroje
[1] About keyword matching options, Google Ads Help, https://support.google.com/google-ads/answer/7478529, staženo 2026-12-16
[2] About negative keywords, Google Ads Help, https://support.google.com/google-ads/answer/2453972, staženo 2026-12-16
[3] About the search terms report, Google Ads Help, https://support.google.com/google-ads/answer/2472708, staženo 2026-12-16
[4] About Smart Bidding, Google Ads Help, https://support.google.com/google-ads/answer/7065882, staženo 2026-12-16
[5] About Smart Bidding learning, Google Ads Help, https://support.google.com/google-ads/answer/13020501, staženo 2026-12-16 (shodně About bid strategy statuses, https://support.google.com/google-ads/answer/6263057)
[6] About overdelivery and your average daily budget, Google Ads Help, https://support.google.com/google-ads/answer/2375423, staženo 2026-12-16
[7] About Performance Max campaigns, Google Ads Help, https://support.google.com/google-ads/answer/10724817, staženo 2026-12-16
[8] About conversion measurement, Google Ads Help, https://support.google.com/google-ads/answer/1722022, staženo 2026-12-16
