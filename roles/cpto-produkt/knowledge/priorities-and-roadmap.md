# Priority vývoje a roadmapa
Ověřeno: 2026-12-17 · Platnost: 12 měsíců (do 2027-12-17) · Zdroje: [1]–[12]
Kontext: Firma s 10–200 lidmi, která si nechává stavět vlastní aplikaci nebo systém a má na to jednoho vývojáře na volné noze nebo malého dodavatele, bez produktového týmu. Platí i pro firmu, která software prodává (B2B SaaS); kde se rada liší, je to napsané. Kdo rozhoduje a jak se deleguje, řeší `roles/chief-of-staff/knowledge/decision-rights.md`; co a proč automatizovat v procesech `roles/coo-procesy/knowledge/what-to-automate.md`; zda systém nahradit a kolik stojí údržba vlastního vývoje `roles/cpto-it/knowledge/system-replacement.md`; rozhovory se zákazníky `roles/cro-zakaznik/knowledge/interviews-and-jtbd.md`. Tady jen to, co je produktové navíc: pořadí požadavků a jak ho ukázat.

## Pravidla a postupy
### Jak vybírat mezi požadavky
- Každý požadavek se převede na stejné otázky: komu pomůže, jak moc, jak moc si tím jsme jistí, kolik to stojí práce a co nás stojí každý týden čekání. Bez toho vyhrává ten, kdo je nejhlasitější [1] [produkt].
- RICE: skóre = dosah × dopad × jistota ÷ pracnost. Dosah = počet lidí nebo událostí za období (např. zákazníků za čtvrtletí); dopad na škále 3 / 2 / 1 / 0,5 / 0,25; jistota 100 / 80 / 50 %, pod 50 % je to „výstřel naslepo“; pracnost v člověkoměsících (produkt, design, vývoj) [1].
- Cost of delay (náklad zpoždění): kolik firma ztrácí za každý týden, kdy věc není hotová, v korunách za týden. Pořadí podle CD3 / WSJF = náklad zpoždění ÷ délka práce; nejdřív krátké věci s vysokým nákladem zpoždění [2][3].
- Odhad nákladu zpoždění od oka se u různých lidí liší v poměru až 50 : 1, po pečlivém rozboru jen 1,2 : 1 (data z klientů Reinertsenovy firmy, ne studie) [2]. Proto se počítá, ne odhaduje pocitem [produkt].
- RICE sedí na produkty s hodně uživateli. U interních nástrojů (pár lidí v kanceláři) dosah vychází malý a skóre podceňuje věci, které šetří peníze; tam počítat náklad zpoždění v Kč [produkt].
- Kano: vlastnosti se dělí na povinné (bez nich zákazník nadává, s nimi nechválí), lineární (víc = spokojenější), atraktivní (bez nich nevadí, s nimi potěší) a lhostejné [4][5]. Zjišťuje se dvojicí otázek: jak se cítíte, když funkce je, a když není [5].
- Zlepšovat povinnou vlastnost, která už je na dostatečné úrovni, se nevyplatí proti zlepšení lineární nebo atraktivní [5]. Když se odpovědi u jedné funkce rozpadají, nejspíš jde o dva segmenty zákazníků [5].
- Kano dává smysl u produktu, který prodáváte nebo který používají zákazníci; u interního nástroje pro 5 lidí stačí se jich zeptat [produkt].
### Skóre je pomůcka, ne rozhodnutí
- Autor RICE sám píše: závislosti mohou vynutit dřívější práci na věci s nižším skóre, některé funkce jsou pro část zákazníků nutnost a práce mimo pořadí je v pořádku, pokud je vidět, co se obětovalo [1].
- CD3 slouží k řazení, ne k rozhodnutí, jestli věc vůbec stojí za to; to rozhoduje přínos proti nákladu [3] [produkt].
- Odhady lidí jsou slabé: u Googlu a Bingu má pozitivní výsledek jen asi 10–20 % experimentů, v Microsoftu třetina pomůže, třetina nic a třetina uškodí; i odborníci se často mýlí, co zabere [11]. Alespoň polovina nápadů nebude fungovat a i dobré potřebují několik iterací [8].
- Proto u položky s jistotou 50 % nejdřív levný test (náčrt, ruční verze, jeden zákazník), až pak celá stavba [1][8] [produkt].
### Roadmapa jako výsledky, ne seznam funkcí s daty
- Roadmapa má zachycovat záměr, ne řešení: problém, který řešíme, a jak poznáme pokrok [9]. Seznam funkcí s termíny vede ke slibům, které tým nedodrží; roadmapa není projektový ani release plán [6].
- Každá položka musí být navázaná na potřebu zákazníka nebo cíl firmy; přesné nebo „nejlepší možné“ termíny a předem dotažený design jsou podle autorů známka špatné roadmapy [6].
- Týmu dávat výsledek, kterého má dosáhnout, ne funkci; pevný termín jen tam, kde ho opravdu potřebujeme (smlouva, zákon), a pak až po ověření, že to jde [7].
- Čím dál v budoucnosti, tím víc nejistoty a tím méně detailu [9]. Formát Now / Next / Later: teď (rozpracované, rozpadlé na úkoly), další (hrubě, závisí na výsledcích teď), později (problémy, které nechceme ztratit z očí) [10]. Pozor, autorka formátu prodává nástroj na roadmapy [10].
- Na roadmapě je i to, co neděláme; revize aspoň jednou za čtvrtletí; jedna hlavní verze, kterou vidí všichni [9].
### Víc stakeholderů zároveň a jeden vývojář
- Jeden člověk rozhoduje o pořadí, ostatní radí (rozhodovací práva viz Chief of Staff); seznam požadavků je jeden, ne jeden u každého vedoucího [produkt].
- Jeden hlavní cíl na čtvrtletí; požadavky, které k němu nepřispívají, jdou do Later, pokud nejde o zákon, bezpečnost nebo výpadek [produkt].
- Fronta práce roste prudce, když se kapacita blíží 100 % využití [2]. Jednomu vývojáři neplánovat celý čas: rezerva na chyby a provoz 🟡 z obecné znalosti zhruba 20–30 %, a rozpracované nejvýš 1–2 věci najednou [produkt].
- Jak říct ne: „teď ne“ místo „nikdy“, zapsat požadavek s důvodem odmítnutí a co by ho vrátilo (data, víc zákazníků) [12] [produkt]. Každá funkce se musí obhájit; kdo řekne ano, „adoptuje dítě“, o které se bude starat roky [12].
### Požadavek velkého zákazníka (hlavně B2B)
- „Přidejte všechno, co chce klient X“: dosah je jeden zákazník, v RICE tedy nízký; vysoké skóre mu dává jen tržba, a ta patří do nákladu zpoždění v Kč, ne do pocitu [1][produkt].
- Před stavbou ověřit, jestli to chtějí i další zákazníci stejného segmentu; když odpovědi zákazníků nesedí, jde nejspíš o jiný segment [5] [produkt].
- B2B SaaS: tři cesty: postavit pro všechny, udělat nastavitelné, nebo zakázková úprava na účet klienta. Zakázkovou úpravu fakturovat včetně údržby na dobu smlouvy a smluvně ji oddělit (smlouvy řeší `cfo-pravo`) [produkt].
- Každá funkce pro jednoho zákazníka zvyšuje složitost pro ostatní: nápověda, testy, ceník, sliby, navazující funkce („feature loops“) [12]. Údržba vlastního vývoje tvoří většinu celoživotních nákladů softwaru, čísla viz `system-replacement.md` [produkt].
- Malá servisní firma: „velký zákazník“ bývá spíš velký odběratel, který chce napojení na svůj systém. Platí totéž: kdo platí, na jak dlouho, a co když odejde [produkt].
### Náklad složitosti a feature creep
- Funkce, která zůstane v produktu, se platí dál: testování při každé změně, nápověda, podpora, omezení dalšího vývoje [12]. U každé položky proto odhadnout i roční údržbu, ne jen stavbu [produkt].
- Často citované tvrzení „45 % funkcí se nikdy nepoužívá“ (Standish) nemá dohledatelnou metodiku 🟡; nepoužívat. Opřít se o vlastní data o používání funkcí [produkt].
- Funkce, kterou nikdo nepoužívá, je kandidát na odstranění; rozhodnout jednou ročně [produkt].
### Závislost na rozhodnutí o systému
- Nestavět nad systémem, od kterého firma možná odejde: dokud `cpto-it` nerozhodl, zda systém zůstává, jdou požadavky na jeho rozšíření do Next s poznámkou „čeká na rozhodnutí o systému“ [produkt].
- Závislosti mění pořadí víc než skóre: věc, na které stojí tři další, jde dřív, i když má nižší skóre [1].

## Počítaný příklad: tři požadavky, jeden vývojář
- Vymyšlená servisní firma, 3 požadavky [produkt]. A) online rezervace (obchod), B) SMS připomínka termínu (provoz), C) export pro účetní (finance).
- RICE (za čtvrtletí): A = 400 zákazníků × 1 × 50 % ÷ 1,5 = 133. B = 1 200 návštěv × 0,5 × 80 % ÷ 0,5 = 960. C = 1 účetní × 3 × 100 % ÷ 0,25 = 12 [1].
- Náklad zpoždění: A 6 000 Kč/týden (odhad marže z nových rezervací), 6 týdnů práce, CD3 = 1 000. B 8 propadlých termínů týdně × 1 500 Kč × polovina, které připomínka zachrání = 6 000 Kč/týden, 2 týdny, CD3 = 3 000. C 6 hodin účetní měsíčně × 500 Kč ≈ 700 Kč/týden, 1 týden, CD3 = 700 [2][3].
- Pořadí B, A, C: B hotové v týdnu 2 (12 000 Kč), A v týdnu 8 (48 000), C v týdnu 9 (6 300) = 66 300 Kč ztráty ze zpoždění. Pořadí podle příchodu A, B, C: 36 000 + 48 000 + 6 300 = 90 300 Kč. Nejkratší první C, B, A: 700 + 18 000 + 54 000 = 72 700 Kč.
- RICE i CD3 dávají B jako první. U C se liší: RICE ho kvůli dosahu 1 pohřbí, CD3 ukáže, že jde o 700 Kč týdně; obojí je správně, jde o malou věc.
- Co skóre neví: A má jistotu jen 50 % a závisí na tom, zda firma zůstane u současného rezervačního systému. Rozhodnutí: B hned, A až po rozhodnutí `cpto-it` a po levném testu (formulář a ruční potvrzení, 2 týdny), C v pátek odpoledne, když zbyde čas [1][8] [produkt].

## Časté chyby
- Brát skóre jako rozhodnutí a nepodívat se na závislosti a nutnosti [1].
- Odhadovat náklad zpoždění pocitem místo výpočtu v Kč za týden [2].
- Používat RICE na interní nástroj a podcenit věci, které šetří peníze, ale mají malý dosah [produkt].
- Psát roadmapu jako seznam funkcí s přesnými daty a pak vysvětlovat, proč se nestihly [6][9].
- Plánovat jednomu vývojáři 100 % času a divit se, že fronta roste [2].
- Postavit vše, co chce velký klient, bez ověření u dalších zákazníků a bez ceny za údržbu [5][12].
- Počítat jen cenu stavby funkce, ne roky údržby a složitost pro ostatní [12].
- Citovat „45 % funkcí se nepoužívá“ jako fakt 🟡.
- Stavět nad systémem, o jehož náhradě se ještě nerozhodlo [produkt].
- Věřit, že nápad vedení nebo odborníka zabere; většina nápadů v testech neuspěje [8][11].

## Zdroje
[1] S. McBride, RICE: Simple prioritization for product managers, Intercom blog, stránka datovaná 2018-01-05 (metoda z roku 2016 🟡 podle zadání, na stránce neověřeno): vzorec, škály dopadu a jistoty, pracnost, varování o závislostech, https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/, staženo 2026-12-17
[2] D. G. Reinertsen, Understanding the Magic of Lean Product Development, přednáška QCon San Francisco 2011-11-16 (autor knihy The Principles of Product Development Flow, Celeritas 2009, kterou se nepodařilo otevřít): fronta proti využití kapacity, řadicí pravidla včetně WSJF, rozptyl odhadů nákladu zpoždění 50 : 1 proti 1,2 : 1, https://qconsf.com/sf2011/dl/qcon-sanfran-2011/slides/DonReinertsen_UnderstandingTheMagicOfLeanProductDevelopment.pdf, staženo 2026-12-17
[3] Scaled Agile, Inc., Weighted Shortest Job First (SAFe), dokumentace: WSJF = náklad zpoždění ÷ délka práce, citace Reinertsena o kvantifikaci nákladu zpoždění, https://framework.scaledagile.com/wsjf/, staženo 2026-12-17
[4] N. Kano, N. Seraku, F. Takahashi, S. Tsuji, Attractive Quality and Must-Be Quality, Journal of the Japanese Society for Quality Control 14(2), 1984, s. 147–156, DOI 10.20684/quality.14.2_147 (čteno jen abstrakt, plný text je placený), https://www.jstage.jst.go.jp/article/quality/14/2/14_KJ00002952366/_article/-char/en, staženo 2026-12-17
[5] C. Berger, R. Blauth, D. Boger a kol., Kano's Methods for Understanding Customer-defined Quality, Center for Quality of Management Journal 2(4), podzim 1993: kategorie, dvojice otázek, segmenty, „vital few“, https://www.walden-family.com/public/cqm-journal/2-4-Whole-Issue.pdf, staženo 2026-12-17
[6] C. T. Lombardo, B. McCarthy, E. Ryan, M. Connors, Roadmap Relaunch Kit: Essential Tools from the Book Product Roadmaps Relaunched (O'Reilly 2017), 2018: manifest a kontrolní seznam (výsledky místo funkcí a dat, nespojovat s projektovým plánem, přesná data jako minus); kniha sama otevřená nebyla, https://static1.squarespace.com/static/59fde962914e6b058fd9a7f9/t/5afd7d05aa4a998566a90acb/1526562055769/Roadmap-Relaunch-Kit-rev5.pdf, staženo 2026-12-17
[7] M. Cagan, The Alternative to Roadmaps, SVPG, 2015-09-07: cíle a výsledky místo funkcí, závazky s vysokou integritou jen pro skutečné termíny, https://www.svpg.com/the-alternative-to-roadmaps/, staženo 2026-12-17
[8] M. Cagan, The Inconvenient Truth About Product, SVPG, 2013-03-17: aspoň polovina nápadů nefunguje, i dobré potřebují několik iterací, https://www.svpg.com/the-inconvenient-truth-about-product/, staženo 2026-12-17
[9] GOV.UK Government Digital Service, Service Manual: Developing a roadmap, 2017-11-16: záměr místo řešení, nejistota roste s časem, co neděláme, revize aspoň čtvrtletně, https://www.gov.uk/service-manual/agile-delivery/developing-a-roadmap, staženo 2026-12-17
[10] J. Bastow, Why I Invented the Now-Next-Later Roadmap, ProdPad blog, 2022-10-18 (autorka prodává nástroj na roadmapy): obsah sloupců, bez dat, https://www.prodpad.com/blog/invented-now-next-later-roadmap/, staženo 2026-12-17
[11] R. Kohavi, S. Thomke, The Surprising Power of Online Experiments, Harvard Business Review, září–říjen 2017 (reprint R1705E): podíl úspěšných experimentů v Googlu, Bingu a Microsoftu, https://hbr.org/2017/09/the-surprising-power-of-online-experiments, staženo 2026-12-17
[12] 37signals, Getting Real, kap. 23 Start With No a kap. 24 Hidden Costs (stránka uvádí jen 37signals; autoři J. Fried, D. Heinemeier Hansson, M. Linderman a rok 2006 🟡 z obecné znalosti), https://basecamp.com/gettingreal/05.3-start-with-no a https://basecamp.com/gettingreal/05.4-hidden-costs, staženo 2026-12-17
