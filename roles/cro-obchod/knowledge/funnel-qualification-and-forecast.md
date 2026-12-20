# Obchodní trychtýř, kvalifikace a prognóza
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[9]
Kontext: Role má říct, kolik klientů reálně podepíšeme do konce 2027 a na které firmy má jediný obchodník vsadit čas. Bez čistého trychtýře a prognózy z vlastních dat je cíl 40 klientů jen přání.

## Pravidla a postupy
### Trychtýř
- Fáze pro úklid kanceláří: kontakt → kvalifikovaný (potřeba + rozhodovatel) → prohlídka prostor → nabídka odeslaná → vyjednávání → podpis. Každá fáze má mít jasné vstupní kritérium, jinak obchodník fáze vykládá po svém a pravděpodobnosti ztrácí smysl [3] 🟡 (detail z textu článku přes vyhledávač, WebFetch vrátil jen úvod) [produkt].
- Firmy s formálně definovaným obchodním procesem měly podle průzkumu Jordana a Kellyho (62 B2B firem) o 18 % vyšší růst tržeb, při aspoň 3 hodinách měsíčně na revizi pipeline jednoho obchodníka o 11 % vyšší [1] 🟡 (čísla ze souhrnu, plný text za paywallem).
- Měř tři věci: konverzi mezi každými dvěma fázemi, dobu cyklu (dny od kvalifikace do podpisu) a počet obchodů ve fázi. Konverze počítej z uzavřených obchodů (vyhrané i prohrané), ne z otevřených [produkt].
### Kvalifikace
- BANT (Budget, Authority, Need, Timeframe) je rámec IBM: v partnerských šablonách IBM je obchodní příležitost bez popisu rozpočtu, rozhodovatele, potřeby a termínu odmítnutá jako neúplná [8] 🟡 (šablony na public.dhe.ibm.com nalezeny, ale nepodařilo se je otevřít; datace vzniku v 50. letech se opakuje jen v blozích, neověřeno).
- MEDDIC (Metrics, Economic buyer, Decision criteria, Decision process, Identify pain, Champion) vznikl kolem roku 1996 v PTC 🟡 (z obecné znalosti, neověřeno, zdroje jsou jen prodejci školení).
- Pro malou firmu stačí čtyři otázky: Má reálný problém se současným úklidem nebo nová kancelář? Kdo podepisuje (office manager, nebo jednatel)? Má rozpočet ve výši našeho ceníku? Kdy končí jeho současná smlouva? Bez odpovědi na rozhodovatele a termín obchod do fáze „kvalifikovaný“ nepouštěj [produkt].
### Vážená prognóza
- Vzorec: prognóza = Σ (roční hodnota smlouvy × pravděpodobnost fáze). Pravděpodobnost fáze = podíl obchodů, které z té fáze historicky skončily podpisem (ne pocit obchodníka) [3] 🟡.
- HBR upozorňuje, že prognózy obchodu bývají soustavně příliš optimistické a že příčinou je lidské chování, ne algoritmus [3]; pod tlakem na cíl roste „wishful thinking“ [4].
- Na seminářích Eda Wallace zvedli ruku všichni finanční ředitelé na otázku, zda každý měsíc krátí prognózu obchodu o 25 % a víc; důvody: nespolehlivá historie, neúplná data v CRM [2].
- Prognóza z pipeline je spolehlivá jen tehdy, když jsou obchod a marketing sladěné na definicích (co je lead, co je kvalifikovaný obchod) [5].
- Malý počet obchodů = velký rozptyl. Příklad: 10 nabídek, každá s 30 % šancí → očekávané 3 podpisy, směrodatná odchylka √(10 × 0,3 × 0,7) ≈ 1,4; s pravděpodobností asi 15 % podepíšeš 0 nebo 1 [9]. Proto prognózu dávej jako rozpětí (pesimistická / střední / optimistická), ne jedno číslo [produkt].
### Zombie obchody a velikost obchodu
- Čím déle je obchod otevřený, tím menší šance na podpis; vyhrané obchody se uzavírají rychleji než prohrané [3] 🟡 (z textu článku přes vyhledávač). Pravidlo: obchod starší než 2× medián doby cyklu bez dalšího kroku v kalendáři přesunout do „spí“ a vyřadit z prognózy [produkt].
- Velikost obchodu měř roční hodnotou smlouvy (měsíční paušál × 12), ne jednorázovou zakázkou. U 34 klientů je dobré znát medián i spodní a horní čtvrtinu [produkt].
### Odchod klientů
- Získat nového zákazníka stojí podle studie a oboru 5–25× víc než udržet stávajícího; Reichheld (Bain) uvádí, že +5 % retence zvedne zisk o 25–95 % [6] (spotřebitelské i B2B obory, číslo pro úklid neověřeno). Vychází z linie výzkumu „Zero Defections“ [7].
- Cíl 40 klientů je čistý stav: potřebné podpisy = (40 − 34) + očekávané odchody do konce 2027. Při odchodu 10 % ročně (3–4 klienti) je potřeba zhruba 10 nových podpisů, ne 6 [produkt].

## Jak to Obchod a CRM používá
- Každý týden spočítá váženou prognózu do konce 2027 ve třech variantách a porovná ji s potřebou ~10 podpisů (6 + náhrada odchodů).
- Pravděpodobnosti fází přepočítává čtvrtletně z vlastních uzavřených obchodů; dokud jich je pod 20, píše k číslu „orientačně“.
- U každého nového kontaktu navrhne, které ze čtyř kvalifikačních otázek chybí, a obchod bez rozhovoru s rozhodovatelem nepovýší.
- Hlídá zombie obchody: seznam „bez dalšího kroku přes 2× medián cyklu“ dá obchodníkovi a majiteli, sám nic nemaže ani nepřesouvá.
- Doporučuje cílit firmy, kterým končí smlouva s konkurencí, a velikost obchodu podle mediánu roční hodnoty stávajících klientů.
- Sleduje odchody stávajících klientů zvlášť: každý udržený klient je pro cíl 40 stejně cenný jako nový podpis.

## Časté chyby
- Pravděpodobnost fáze podle pocitu obchodníka („tohle dáme na 80 %“) místo historie.
- Jedno číslo prognózy u deseti obchodů; rozptyl je tak velký, že zavádí.
- Nechávat v pipeline obchody bez dalšího kroku, které nafukují prognózu.
- Počítat cíl 40 bez odchodů, tedy plánovat 6 podpisů místo ~10.
- Kvalifikovat podle zájmu office managera, i když podepisuje jednatel.
- Měřit velikost obchodu jednorázovými zakázkami místo roční hodnoty smlouvy.

## Zdroje
[1] Jason Jordan, Robert Kelly, Companies with a Formal Sales Process Generate More Revenue, Harvard Business Review, 2015, https://hbr.org/2015/01/companies-with-a-formal-sales-process-generate-more-revenue, staženo 2026-12-17 (otevřena jen hlavička, čísla ze souhrnu)
[2] Ed Wallace, To Maximize Growth, Get Sales and Finance in Sync, Harvard Business Review, 2021, https://hbr.org/2021/03/to-maximize-growth-get-sales-and-finance-in-sync, staženo 2026-12-17
[3] Bob Suh, Sales Teams Aren't Great at Forecasting. Here's How to Fix That., Harvard Business Review, 2019, https://hbr.org/2019/03/sales-teams-arent-great-at-forecasting-heres-how-to-fix-that, staženo 2026-12-17 (paywall, otevřen úvod)
[4] Lisa Earle McLeod, Elizabeth Lotardo, 3 Ways to Improve Sales Forecasts When the Future Is Unclear, Harvard Business Review, 2020, https://hbr.org/2020/09/3-ways-to-improve-sales-forecasts-when-the-future-is-unclear, staženo 2026-12-17 (paywall, otevřen úvod)
[5] Lou Shipley, How to Make Your Sales Forecasts More Accurate, Harvard Business Review, 2019, https://hbr.org/2019/08/how-to-make-your-sales-forecasts-more-accurate, staženo 2026-12-17 (paywall, otevřen úvod)
[6] Amy Gallo, The Value of Keeping the Right Customers, Harvard Business Review, 2014, https://hbr.org/2014/10/the-value-of-keeping-the-right-customers, staženo 2026-12-17
[7] Frederick F. Reichheld, W. Earl Sasser Jr., Zero Defections: Quality Comes to Services, Harvard Business Review, 1990, https://hbr.org/1990/09/zero-defections-quality-comes-to-services, staženo 2026-12-17 (otevřen jen úvod)
[8] IBM, Budget Authority Need Timeframe (BANT) Criteria Template, IBM PartnerWorld, cca 2009–2010, https://public.dhe.ibm.com/software/pwuploads/BANTTemplate.doc, nalezeno 2026-12-17, stránku se nepodařilo otevřít 🟡
[9] Výpočet rozptylu: binomické rozdělení, vlastní výpočet (bez externího zdroje)
