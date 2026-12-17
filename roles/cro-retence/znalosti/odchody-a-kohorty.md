# Odchody a kohorty: jak měřit, kolik pravidelných domácností ztrácíme
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[8]
Kontext: Bez přesně změřeného odchodu nejde říct, jestli se retence zlepšuje, ani kolik smí stát její udržení. U 1 900 domácností s předplatným bez smlouvy je každý měsíc rozdíl v desetinách procenta znát v tržbách.

## Pravidla a postupy
### Měsíční a roční odchod
- Retence (podíl zákazníků, kteří zůstali) je základní veličina každého byznysu na předplatné nebo smlouvu [1].
- Měsíční odchod = počet domácností, které za měsíc zrušily, / počet aktivních domácností k 1. dni měsíce. Noví zákazníci z daného měsíce se do jmenovatele ani čitatele nepočítají [produkt].
- Roční odchod ≠ 12 × měsíční. Platí roční = 1 − (1 − m)^12 (výpočet): při m = 2 % je to 21,5 % (ne 24 %), při 3 % je to 30,6 % (ne 36 %), při 5 % je to 46,0 % (ne 60 %).
- Pauza (dovolená, nemoc) není odchod. Vést ji zvlášť a počítat odchod až po uplynutí pauzy bez obnovení, jinak léto a Vánoce uměle nafouknou čísla [produkt].
### Kohorty: proč průměr lže
- Kohorta = domácnosti, které začaly ve stejném měsíci. Retenční křivka ukazuje, kolik % kohorty je aktivních po 1, 2, 3… měsících [1].
- Retence kohorty s časem roste, i když se žádný zákazník nestává věrnějším: ti s vysokým sklonem k odchodu odpadnou brzy a zůstanou ti stabilnější. Fader a Hardie tomu říkají třídicí efekt v heterogenní populaci [1].
- Model shifted-beta-geometric (sBG) tohle popisuje: každý zákazník má stálou pravděpodobnost odchodu, ta se ale mezi zákazníky liší (beta rozdělení). Jde spočítat v Excelu [2] a v článku na 7 letech dat přesně předpověděl retenci až do 12. roku [1].
- Běžné proložení křivky regresí (lineární, exponenciální) dává pro budoucnost špatné předpovědi [1], [2].
- Novější práce: rostoucí retenci kohorty nejde automaticky číst jako „zákazníci s námi sílí“; individuální sklon k odchodu spíš neklesá, jak se obecně předpokládá [3].
- Důsledek: celkový měsíční odchod firmy je mix starých (stabilních) a nových (rizikových) kohort. Když roste nábor, celkový odchod vzroste, i když se služba nezhoršila. Proto vždy porovnávat kohortu s kohortou ve stejném měsíci života [1] (aplikace na nás: [produkt]).
### Dobrovolný a nedobrovolný odchod
- Dobrovolný: zákazník sám zruší. Nedobrovolný: služba skončí, protože neprošla platba (expirovaná karta, nedostatek peněz) nebo se zákazník stěhuje mimo Prahu a Brno. Sledovat zvlášť, každý má jiné řešení (proces upomínek a nová karta vs. práce se službou) [produkt].
- Podíl neúspěšných plateb na odchodu u předplatných 🟡 z obecné znalosti, neověřeno: bývá nezanedbatelný; spočítat z vlastních dat, nepřebírat cizí čísla.
### Malé vzorky: kdy je změna jen šum
- Interval pro podíl (normální aproximace): p ± 1,96 × √(p(1 − p)/n) [4]. U malého počtu odchodů je lepší Wilsonův interval, který nedá zápornou dolní mez [4].
- Příklad (výpočet): 9 zrušení z 300 domácností v Brně = 3 %, 95% interval (Wilson) zhruba 1,6–5,6 %. Celá firma 57 z 1 900 = 3 %, interval 2,3–3,9 %.
- Brněnská 4 % z 300 domácností (interval zhruba 2,3–6,9 %, výpočet) se tedy od pražských 3 % statisticky odlišit nemusí. Nevyvozovat závěr z jednoho měsíce u skupiny pod zhruba 500 domácností, raději sčítat 3 měsíce [produkt].
### CLV / LTV
- Hodnota zákazníka = očekávaný součet budoucích diskontovaných zisků z něj [6].
- Gupta a Lehmann ukázali, že CLV jde odhadnout jednoduchým vzorcem z veřejně dostupných dat [5]. Konkrétní tvar m × r / (1 + i − r) (m marže, r retence, i diskont; stálá marže a retence, nekonečný horizont) 🟡 z obecné znalosti, neověřeno v plném textu.
- Pro rychlý odhad u nás: LTV ≈ hrubá marže za měsíc / měsíční odchod (bez diskontu). Příklad: 600 Kč marže, 3 % odchodu → zhruba 20 000 Kč [produkt].
- Omezení: Fader a Hardie považují učebnicový vzorec se stálou retencí za málo použitelný v praxi [7] a upozorňují, že průměrná doba života ≠ 1 / míra odchodu [8]. Při rostoucí retenci kohorty [1] jedna průměrná míra odchodu hodnotu zkresluje (výpočet z [1]).
- Citlivost: 1% zlepšení retence zvedlo v jejich datech hodnotu firmy asi o 5 %, 1% zlepšení marže asi o 1 %, 1% zlevnění akvizice asi o 0,1 % [6].

## Jak to Retence a péče používá
- Každý měsíc spočítá odchod zvlášť pro Prahu a Brno, týdenní a 14denní frekvenci, dobrovolný a nedobrovolný, a k číslu vždy připíše počet zákazníků a interval.
- Udržuje kohortní tabulku podle měsíce nástupu; varování dává jen tehdy, když je nová kohorta horší než předchozí ve stejném měsíci života, ne když se hýbe celkový průměr.
- Sleduje první 2–3 měsíce každé kohorty zvlášť, protože tam odchází nejvíc lidí [1]; tam má smysl hledat chybu v náboru nebo prvních úklidech [produkt].
- LTV uvádí jen tehdy, když má od firmy potvrzenou marži na domácnost; jinak píše „LTV nelze spočítat, chybí marže“ a dál nepokračuje.
- Pauzy a sezónu (léto, Vánoce) hlásí zvlášť, aby se nezaměnily za trvalý odchod.

## Časté chyby
- Násobit měsíční odchod dvanácti a strašit ročním číslem (36 % místo 30,6 %).
- Vyhlásit zhoršení nebo úspěch akce z rozdílu 1 procentního bodu u pár set domácností.
- Číst celkový odchod bez kohort: po náborové kampani vypadá firma hůř, i když se služba nezměnila.
- Počítat LTV s vymyšlenou marží nebo s odchodem z jednoho měsíce a pak z něj odvozovat, kolik smí stát udržení.
- Míchat pauzu, stěhování a neprošlou platbu s dobrovolným zrušením.

## Zdroje
[1] Peter S. Fader, Bruce G. S. Hardie, How to Project Customer Retention, Journal of Interactive Marketing 21(1), 76–90, 2007, https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Fader_hardie_jim_07.pdf, staženo 2026-12-17 (plný text)
[2] Peter S. Fader, Bruce G. S. Hardie, How to Project Customer Retention (stránka článku a pracovní verze 2006), brucehardie.com, 2006, https://www.brucehardie.com/papers/021/, staženo 2026-12-17
[3] Fader, Hardie, Liu, Davin, Steenburgh, "How to Project Customer Retention" Revisited: The Role of Duration Dependence, Journal of Interactive Marketing 43, 1–16, 2018, https://brucehardie.com/papers/037, staženo 2026-12-17 (abstrakt)
[4] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (proportion), NIST, https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, staženo 2026-12-17
[5] Sunil Gupta, Donald R. Lehmann, Customers as Assets, Journal of Interactive Marketing 17(1), 9–24, 2003, https://doi.org/10.1002/dir.10045, staženo 2026-12-17 (jen abstrakt přes OpenAlex, paywall)
[6] Sunil Gupta, Donald R. Lehmann, Jennifer Ames Stuart, Valuing Customers, Journal of Marketing Research 41(1), 7–18, 2004, https://doi.org/10.1509/jmkr.41.1.7.25084, staženo 2026-12-17 (jen abstrakt přes OpenAlex, paywall)
[7] Peter S. Fader, Bruce G. S. Hardie, What's Wrong With This CLV Formula?, brucehardie.com, 2014, https://www.brucehardie.com/notes/033/, staženo 2026-12-17 (přečtena 1. strana)
[8] Average Lifetime ≠ 1/Churn Rate (poznámka, autoři v náhledu neuvedeni), brucehardie.com, 2026, https://www.brucehardie.com/notes/049/, staženo 2026-12-17 (jen anotace)
