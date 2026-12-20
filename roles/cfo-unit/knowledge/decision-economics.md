# Ekonomika rozhodnutí
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[9]
Kontext: Jak spočítat dopad jednoho rozhodnutí (sleva firmě, zakázka navíc, nábor, bonus, nahrazení brigádníků stálými lidmi) v malé servisní firmě, kde hlavní omezení je počet hodin lidí. Čísla v příkladech jsou vymyšlená (úklid, cena bez DPH). Plný náklad práce je v kapitole `margin-and-labor-costs.md`.

## Pravidla a postupy
### Relevantní (rozdílové) náklady a výnosy
- Relevantní jsou jen budoucí výnosy a náklady, které se mezi variantami liší [1]. Utopené náklady (už zaplacené) do rozhodnutí nepatří [1][8].
- Test: změní rozhodnutí peníze, které firmě přijdou nebo odejdou? Jestli ne, položka není relevantní [8]. Odpisy a účetní hodnoty nejsou peněžní tok [8].
- Rozpočítaná režie se rozhodnutím nemění; relevantní je jen fixní náklad, který rozhodnutí nově vyvolá (další auto, další dispečer) [2][8].
- Ušlá příležitost (výnos, o který volbou přijdu) relevantní je [8].
- Práce: když lidé mají placené volné hodiny, jejich použití nic navíc nestojí; hodiny navíc nad volnou kapacitu stojí to, co je potřeba doplatit (brigádník, vyšší sazba) [8]. Když se člověk přesune z jiné práce, náklad = mzda + příspěvek z práce, která odpadne [8].
### Mezní náklad, mezní příjem a bod zvratu
- Rozhodnutí o objemu stojí na rozdílu: o kolik vzroste příjem proti tomu, o kolik vzrostou náklady [1]. Mezní náklad hodiny navíc je u nás variabilní náklad, dokud nepřekročíme kapacitu; pak k němu přibude skok (další člověk, auto) [9]. Pojmy „mezní náklad / mezní příjem“ v ekonomickém smyslu 🟡 z obecné znalosti, neověřeno.
- Bod zvratu v jednotkách = fixní náklady / příspěvek na jednotku; v Kč = fixní náklady / poměr příspěvku; cílový zisk: (fixní + zisk) / příspěvek [5].
- Předpoklady: náklady jdou rozdělit na fixní a variabilní, cena se s objemem nemění, platí v relevantním rozsahu, mix služeb je stálý [5].
- Víc služeb: počítá se vážený příspěvek podle mixu; posun mixu k méně maržovým službám zvedne bod zvratu i při stejných tržbách [7].
- Příklad: fixní náklady 300 000 Kč měsíčně, průměrná cena 420 Kč/h, příspěvek 150 Kč/h (35,7 %). Bod zvratu **2 000 h** u zákazníka = **840 000 Kč** tržeb = **200 zákazníků** při 10 h na zákazníka měsíčně (výpočet [produkt]).
- Skokové fixní náklady (další koordinátor, auto) bod zvratu po překročení kapacity posunou [9].
### Zakázka se slevou (speciální objednávka)
- Speciální objednávka = jednorázová zakázka za nižší cenu, která krátkodobě neovlivní běžný prodej [2].
- Při volné kapacitě rozhodují jen variabilní náklady: cena nad nimi přidá příspěvek, fixní náklady jsou pro rozhodnutí nerelevantní [2].
- Bez volné kapacity se přičtou nové fixní náklady (směna navíc, vedoucí) a ušlý příspěvek z běžných zakázek, které zakázka vytlačí [2].
- Kvalitativně: stávající zákazníci se mohou cítit poškozeni nižší cenou pro jiného a odejít, přesčasy a brigádníci mohou zhoršit morálku, levnější varianta může poškodit pověst [2].
- Sleva pro jednoho se snadno stane novým ceníkem; v ČR je rizikem spíš precedens u ostatních firemních zákazníků než zákon (Robinson-Patman v [2] je americký) [produkt].
### Omezený zdroj: hodiny lidí
- Při omezeném zdroji se zakázky řadí podle příspěvku na jednotku omezeného zdroje, ne podle příspěvku na jednotku výrobku [4]. Zisk (po rozpočtení fixních nákladů) na jednotku omezení je zavádějící, protože fixní náklady se krátkodobě nemění 🟡 z obecné znalosti, neověřeno.
- Hodnota hodiny omezeného zdroje navíc = příspěvek na tuto hodinu u zakázky, která čeká; přesčas se vyplatí, když stojí méně [4] (odvozeno z [4], výslovně to tam nestojí).
- Omezení jde uvolnit: přesčas, přesun nebo nábor lidí, subdodávka, méně oprav a opakované práce [4].
- U úklidu je omezením hodina pracovníka včetně přejezdu, ne hodina u zákazníka [produkt]. Příklad (práce 220 Kč za placenou hodinu, prostředky 20 Kč/h u zákazníka): domácnost 2 h za 450 Kč + 1 h přejezd → příspěvek 200 Kč na 3 h = **67 Kč/h kapacity**. Firma 8 h za 380 Kč + 0,5 h přejezd → 1 010 Kč na 8,5 h = **119 Kč/h**. Levnější firemní hodina je pro omezenou kapacitu lepší (výpočet [produkt]).
- Tatáž firma chce slevu na 320 Kč: příspěvek 530 Kč na 8,5 h = 62 Kč/h. S volnými lidmi přidá 530 Kč za návštěvu; při plné kapacitě, kdy by vytlačila domácnosti (67 Kč/h), firmě ubere (výpočet [produkt]).
- Čísla nestačí: zákazníci, kteří kupují víc služeb dohromady, můžou odejít, když jednu z nich omezíme [4].
### Nahradit brigádníky stálými lidmi, nábor, bonus
- Make or buy: relevantní jsou jen vyhnutelné náklady; fixní náklad, který zůstane v obou variantách, se nepočítá [3]. Kvalitativně: kvalita, spolehlivost, kontrola, závislost na dodavateli [3].
- DPP proti HPP porovnat na náklad **hodiny u zákazníka**, s pojistným, dovolenou a neprodanými placenými hodinami. HPP se platí i při prázdném kalendáři, DPP ne, ale DPP má limit 300 h ročně a náklad skočí nad rozhodnou částkou [produkt] (sazby v kapitole o nákladech práce).
- Nábor HPP s plným nákladem 40 140 Kč měsíčně, příspěvek před prací 400 Kč/h (cena 420 − prostředky 20) → zaplatí se od **100 prodaných hodin měsíčně**, které by jinak firma neprodala (výpočet [produkt]).
- Bonus 1 500 Kč pro 20 lidí na HPP = 40 140 Kč měsíčně i s pojistným; při příspěvku 150 Kč/h ho musí zaplatit **268 hodin navíc** nebo úspora (méně storen, menší fluktuace) stejné velikosti (výpočet [produkt]).
### Scénáře a citlivost
- Citlivostní analýza ukáže, co se stane, když se změní cena, objem, variabilní nebo fixní náklady; vyšší cena bod zvratu snižuje, vyšší variabilní nebo fixní náklady ho zvyšují [6].
- Plošná sleva 10 % (420 → 378 Kč) sníží příspěvek ze 150 na 108 Kč/h; bod zvratu vzroste z 2 000 na **2 778 h (+39 %)** (výpočet [produkt]).
- Každé rozhodnutí se ukazuje ve třech scénářích (pesimistický, střední, optimistický) a s hodnotou, při které se výsledek otočí [produkt].

## Jak to Unit economics a ceny používá
- U každé otázky „vyplatí se to?“ sepíše varianty a spočítá jen to, co se mezi nimi liší; rozpočítanou režii vynechá a napíše proč [1][8].
- Nejdřív zjistí, zda jsou volné hodiny lidí. Podle toho počítá slevu buď jen proti variabilním nákladům, nebo i proti ušlému příspěvku [2][4].
- Zakázky porovnává podle příspěvku na hodinu kapacity pracovníka včetně přejezdů [4] [produkt].
- Ke každému výpočtu přidá bod zvratu rozhodnutí (kolik hodin, zákazníků, Kč) a citlivost na cenu a využití [5][6].
- Vyjmenuje kvalitativní rizika (precedens slevy, ostatní zákazníci, morálka, závislost) a rozhodnutí nechá majiteli [2][3].
- Nic nezapisuje, ceny ani nabídky nemění.

## Časté chyby
- Odmítnout zakázku, protože po přičtení režie vychází ve ztrátě, i když při volné kapacitě přidá příspěvek [2][8].
- Přijmout slevu při plné kapacitě a nezapočítat vytlačené lepší zakázky [2][4].
- Řadit zakázky podle ceny nebo příspěvku na hodinu u zákazníka místo na hodinu omezeného zdroje [4].
- Ignorovat přejezdy, takže krátké zakázky vypadají lépe, než jsou [produkt].
- Počítat použití volných placených hodin jako náklad navíc, nebo naopak přesunutou práci jako zdarma [8].
- Počítat do rozhodnutí utopené náklady (už koupené stroje, náborová kampaň) [1][8].
- Brát bod zvratu jako pevný, když se mění mix zákazníků [7].
- Počítat bonus nebo nábor bez pojistného zaměstnavatele [produkt].
- Ukázat jedno číslo bez scénářů a bez hodnoty, kdy se výsledek otočí [6] [produkt].
- Vynechat kvalitativní dopady slevy na ostatní zákazníky a ceník [2].

## Zdroje
[1] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.1 Identify Relevant Information for Decision-Making, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-1-identify-relevant-information-for-decision-making, staženo 2026-12-17
[2] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.2 Evaluate and Determine Whether to Accept or Reject a Special Order, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-2-evaluate-and-determine-whether-to-accept-or-reject-a-special-order, staženo 2026-12-17
[3] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.3 Evaluate and Determine Whether to Make or Buy a Component, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-3-evaluate-and-determine-whether-to-make-or-buy-a-component, staženo 2026-12-17
[4] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 10.6 Evaluate and Determine How to Make Decisions When Resources Are Constrained, 2019, https://openstax.org/books/principles-managerial-accounting/pages/10-6-evaluate-and-determine-how-to-make-decisions-when-resources-are-constrained, staženo 2026-12-17
[5] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 3.2 Calculate a Break-Even Point in Units and Dollars, 2019, https://openstax.org/books/principles-managerial-accounting/pages/3-2-calculate-a-break-even-point-in-units-and-dollars, staženo 2026-12-17
[6] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 3.3 Perform Break-Even Sensitivity Analysis for a Single Product Under Changing Business Situations, 2019, https://openstax.org/books/principles-managerial-accounting/pages/3-3-perform-break-even-sensitivity-analysis-for-a-single-product-under-changing-business-situations, staženo 2026-12-17
[7] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 3.4 Perform Break-Even Sensitivity Analysis for a Multi-Product Environment Under Changing Business Situations, 2019, https://openstax.org/books/principles-managerial-accounting/pages/3-4-perform-break-even-sensitivity-analysis-for-a-multi-product-environment-under-changing-business-situations, staženo 2026-12-17
[8] ACCA (Association of Chartered Certified Accountants), Relevant costs, technický článek ke zkoušce Performance Management (PM), bez data, https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f5/technical-articles/relevant-costs.html, staženo 2026-12-17
[9] M. Franklin, P. Graybeal, D. Cooper (OpenStax, Rice University), Principles of Accounting, Volume 2: Managerial Accounting, 2.2 Identify and Apply Basic Cost Behavior Patterns, 2019, https://openstax.org/books/principles-managerial-accounting/pages/2-2-identify-and-apply-basic-cost-behavior-patterns, staženo 2026-12-17
