# Hodnota zákazníka a návratnost CAC
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[7]
Kontext: Kolik je zákazník firmě opravdu hodný a za jak dlouho se vrátí peníze dané za jeho získání. Pro malou servisní firmu s pravidelnými zákazníky (domácnosti bez smlouvy na dobu určitou, firmy s ročními smlouvami) a placenou reklamou. Modely z recenzované literatury bereme jako postup, ne jako hotová čísla: oborové hodnoty retence ani „správný“ poměr LTV:CAC pro úklidové služby nemáme ověřené.

## Pravidla a postupy
### Hodnota zákazníka se počítá z marže
- Hodnota zákazníka (CLV, LTV) je současná hodnota budoucích zisků ze zákazníka po dobu vztahu s firmou [5]; v modelu Gupty a kol. vstupuje do výpočtu marže na zákazníka za období, ne tržby [1].
- Marže = příspěvek na úhradu: tržby bez DPH − variabilní náklady zakázky (práce v terénu, doprava, prostředky) [produkt]. LTV z tržeb nadsadí hodnotu zhruba o převrácenou hodnotu poměru příspěvku, při příspěvku 30 % více než trojnásobně (výpočet [produkt]).
- Jednoduchý vzorec při stálé retenci r a diskontu i: LTV = m · r / (1 + i − r) [1]. Autoři ho výslovně berou jako zjednodušení, retence ve skutečnosti stálá být nemusí [1].
- Převést retenci na „očekávanou dobu života“ a sečíst marži za tu dobu je chyba: při marži 100 USD, retenci 80 % a diskontu 12 % vychází LTV 250 USD, ale přes „5 let života“ 360 USD, tedy nadsazení o 44 % [1].
- Příklad: domácnost, marže 720 Kč měsíčně, měsíční odchod 8 %, diskont 1 % měsíčně. Marže / odchod = 720 / 0,08 = 9 000 Kč; vzorec [1] dá 720 · 0,92 / 0,09 = 7 360 Kč (výpočet [produkt]).
### Retence po kohortách, ne jeden průměrný odchod
- Retence za období t = podíl zákazníků aktivních na konci t − 1, kteří jsou aktivní i na konci t; podíl přeživších S(t) je součin retencí, očekávaná doba vztahu je plocha pod S(t) [2].
- U kohorty (zákazníci získaní ve stejném měsíci) retence s věkem obvykle roste [3]. Vysvětlení je hlavně třídění v nestejnorodé skupině: ti s vysokou pravděpodobností odchodu odejdou brzy, zůstanou věrnější [2][3].
- Proto jeden průměrný odchod klame oběma směry: (a) zbylá hodnota stávající báze vyjde z jedné souhrnné retence systematicky **podhodnocená**, v příkladu autorů o 38 %, v dalších případech o 12–41 % [3]; (b) souhrnný odchod z báze plné starých věrných zákazníků je nižší než odchod nové kohorty, takže LTV nového zákazníka **nadsadí** (výpočet [produkt]).
- Natažení křivky přeživších regresí (lineární, kvadratická, exponenciální) za konec dat selhává: v příkladu autorů chyba přežití v 12. roce −81 %, −30 % a +92 %, přitom do 7. roku seděly dobře [2].
- Pravděpodobnostní model shifted-beta-geometric (sBG) jde postavit v Excelu a přežití v 12. roce v témž příkladu nadsadil jen o 4 % a 2 % [2].
### Smluvní a nesmluvní vztah
- Smluvní (předplatné, roční smlouva): odchod zákazníka firma vidí, protože musí vypovědět nebo neobnovit; dává smysl mluvit o retenci a odchodu [2][3]. Model: sBG [2][3].
- Nesmluvní: firma odchod nevidí, zákazník prostě přestane objednávat [3]. Pro budoucí nákupy se používá Pareto/NBD nebo jednodušší BG/NBD, který jde odhadnout v Excelu a dává velmi podobné výsledky [4].
- Firemní klienti s ročními smlouvami jsou smluvní vztah. Domácnosti bez smlouvy na dobu určitou jsou na pomezí: pokud se odhlašují, je to smluvní; pokud jen přestanou objednávat, nesmluvní a „odchod“ musí definovat pravidlo (např. 60 dní bez úklidu) [produkt].
### Diskont, horizont a malé kohorty
- Diskont odráží cenu kapitálu; Gupta a kol. použili 12 % ročně [1]. U malé firmy stačí jeden zvolený diskont uvedený vedle výsledku [produkt].
- Horizont: LTV počítat na pevné okno 12 nebo 24 měsíců a nekonečný horizont uvádět jen jako doplněk, protože data za okrajem okna se musí projektovat [2] [produkt]. V příkladu výše dá 24 měsíců 7 783 Kč bez diskontu, 7 148 Kč s diskontem (výpočet [produkt]).
- Nejistota podílu: chyba ± z · √(p(1 − p) / n), použitelné jen když n·p i n·(1 − p) jsou nad 5 [7]. Kohorta 40 domácností s retencí 70 % po 3 měsících má 95% interval asi ±14 procentních bodů (výpočet [produkt]).
- Pravidlo produktu: kohortu pod 30 zákazníků neukazovat samostatně, sloučit sousední měsíce a interval vždy uvést [produkt].
### CAC, návratnost a poměr LTV:CAC
- CAC na první nákup = náklady na reklamu (a další přímé náklady získání) / počet prvních zákazníků. CAC na pravidelného = CAC na první / podíl prvních, kteří přejdou na pravidelný úklid [produkt]. Příklad: 1 500 Kč a konverze 40 % → 3 750 Kč (výpočet [produkt]).
- Doba návratnosti CAC = počet měsíců, za které kumulovaná marže přeživších pokryje CAC. Při 720 Kč a odchodu 8 % je to 7 měsíců; bez odchodů by vyšlo 5,2 měsíce (výpočet [produkt]).
- Poměr LTV:CAC: rozvaha rizikového kapitálu bere 3 a víc jako znak zdravého byznysu, má mnoho variant a LTV se má počítat z marže, po kohortách a po segmentech [6]. Pro malou servisní firmu to není ověřená norma [produkt].
- Past: LTV z tržeb a nekonečného horizontu proti CAC na první nákup dá v příkladu 30 000 / 1 500 = 20 : 1; poctivě (marže, 24 měsíců, CAC na pravidelného) 7 783 / 3 750 = 2,1 : 1 (výpočet [produkt]).
### Průměr přes segmenty
- LTV a CAC určovat po segmentech zákazníků, ne z průměru [6].
- Příklad: město A odchod 5 %, město B 12 %, stejně zákazníků. Z průměrného odchodu 8,5 % vyjde LTV 8 471 Kč, průměr LTV měst je 10 200 Kč a rozpětí 14 400 proti 6 000 Kč zmizí (výpočet [produkt]).

## Jak to Unit economics a ceny používá
- LTV vždy z marže, na okno 12 a 24 měsíců, s diskontem a s intervalem nejistoty; zvlášť domácnosti a firmy, zvlášť města [1][6][7] [produkt].
- Retenci ukazuje jako tabulku kohort (měsíc získání × věk), ne jedno číslo; projekci za konec dat dělá sBG, ne regresní křivkou [2][3].
- CAC uvádí ve dvou verzích (na první nákup a na pravidelného) a k návratnosti píše, z jaké konverze a odchodu vychází [produkt].
- Poměr LTV:CAC dává jen s rozpisem vstupů a se zmínkou, že hranice 3 je pravidlo investorů, ne zákon [6].
- Čísla bere z datového balíku, nic nezapisuje; o rozpočtu na reklamu a cenách rozhoduje majitel.

## Časté chyby
- Počítat LTV z tržeb (nebo z tržeb s DPH) místo z marže [1].
- Brát jeden průměrný odchod celé báze pro nového zákazníka a tím nadsadit jeho LTV [3] (výpočet [produkt]).
- Ocenit stávající bázi jednou souhrnnou retencí a podhodnotit ji [3].
- Převést retenci na „dobu života“ a sečíst marži bez pravděpodobnosti odchodu [1].
- Natáhnout regresní křivku přeživších daleko za data [2].
- Plést smluvní a nesmluvní vztah: u domácností bez smlouvy nemít definici odchodu [3][4] [produkt].
- Porovnávat LTV z nekonečného horizontu s CAC na první nákup [produkt].
- Brát poměr 3 : 1 jako ověřenou normu pro malou firmu [6].
- Vyvozovat závěry z kohorty 20 zákazníků bez intervalu [7].
- Ukázat průměr za obě města a přehlédnout, že jedno se nevyplácí [6].

## Zdroje
[1] S. Gupta, D. R. Lehmann, J. A. Stuart, Valuing Customers, Journal of Marketing Research 41(1), 7–18, 2004 (předtisková verze, rovnice 2 a pozn. 3), https://business.columbia.edu/sites/default/files-efs/pubfiles/534/Valuing_Customers--JMR_2003.pdf, staženo 2026-12-17
[2] P. S. Fader, B. G. S. Hardie, How to Project Customer Retention, Journal of Interactive Marketing 21(1), 76–90, 2007 (čteno z pracovní verze 2006), https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Fader_hardie_jim_07.pdf, staženo 2026-12-17
[3] P. S. Fader, B. G. S. Hardie, Customer-Base Valuation in a Contractual Setting: The Perils of Ignoring Heterogeneity, Marketing Science 29(1), 85–93, 2010, https://www.brucehardie.com/papers/022/fader_hardie_mksc_10.pdf, staženo 2026-12-17
[4] P. S. Fader, B. G. S. Hardie, K. L. Lee, „Counting Your Customers“ the Easy Way: An Alternative to the Pareto/NBD Model, Marketing Science 24(2), 2005 (abstrakt), https://www.brucehardie.com/papers/018/, staženo 2026-12-17
[5] S. Gupta, D. Hanssens, B. Hardie a kol., Modeling Customer Lifetime Value, Journal of Service Research 9(2), 139–155, 2006, https://doi.org/10.1177/1094670506293810, staženo 2026-12-17 (plný text nedostupný, ověřena jen citace a definice CLV z výtahu)
[6] V. Taneja, M. Roberge (BCG), The One Ratio Every Subscription Business Needs to Know, 2017, https://www.bcg.com/publications/2017/corporate-development-one-ratio-subscription-business-needs-to-know, staženo 2026-12-17
[7] B. Illowsky, S. Dean (OpenStax, Rice University), Introductory Statistics 2e, 8.3 A Population Proportion, 2023, https://openstax.org/books/introductory-statistics-2e/pages/8-3-a-population-proportion, staženo 2026-12-17
