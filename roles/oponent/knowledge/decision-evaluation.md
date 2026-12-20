# Kontrola velkého rozhodnutí po termínu: hodnotit proti předem daným kritériím
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[12]
Kontext: Oponent v termínu Kontroly porovná velké rozhodnutí (nad 50 tis. Kč měsíčně, změna cen nebo podmínek, nové město, cokoli nevratného) s Úspěchem a Stopkou, které majitel schválil předem. Platí pro malou a střední firmu (10–200 lidí), kde je záznam rozhodnutí řádek v logu a podklad k němu. Jak se Úspěch a Stopka nastavují, je v `roles/cro/knowledge/owner-recommendations.md`, premortem v `roles/cro/knowledge/conflicts-and-opinion-synthesis.md`, rozbor práce rolí v `roles/retro/knowledge/blameless-review.md`. Tady je jen to, co je navíc pro kontrolu rozhodnutí. Neplatí pro průběžné týdenní řízení ani pro hodnocení lidí.

## Pravidla a postupy
### Kvalita rozhodnutí není kvalita výsledku
- V 5 studiích lidé hodnotili stejné rozhodnutí jako lépe promyšlené a rozhodujícího jako schopnějšího, když dopadlo dobře, i když měli všechny informace jako on. Dělali to, i když sami říkali, že by výsledek brát v úvahu neměli (zkreslení výsledkem, outcome bias) [1].
- Samo vědomí, že výsledek hodnocení kazí, nestačí. Pomáhá rozebrat rozhodnutí znovu z pohledu rozhodujícího v době, kdy rozhodoval [1].
- Výsledek je oprávněná informace jen tam, kde napovídá, co rozhodující věděl a hodnotitel ne [1]. Když log říká, co se vědělo, tahle výjimka skoro odpadá [produkt].
- Annie Duke tomu říká „resulting“: příliš těsná vazba mezi kvalitou výsledku a kvalitou rozhodnutí. Výsledek je směs dovednosti a štěstí a nikdo neřekne, kolik čeho [2].
- Kvalitu rozhodnutí jde posoudit už v době rozhodnutí podle šesti požadavků: vhodný rámec, tvořivé alternativy, relevantní a spolehlivé informace, jasné hodnoty a kompromisy, rozumná úvaha, závazek k provedení. Rozhodnutí je jen tak dobré jako jeho nejslabší článek [3].
- Dobré rozhodnutí může pokazit špatné provedení nebo nepředvídatelná událost, špatné může zachránit štěstí [3].
- Proto má kontrola dvě oddělené známky: **výsledek** (vyšlo / částečně / nevyšlo) a **kvalita rozhodnutí** (který ze šesti článků byl slabý podle toho, co se vědělo tehdy) [3] [produkt].
### Zpětný pohled a proč je potřeba záznam
- Kdo zná výsledek, považuje ho za pravděpodobnější, než by ho odhadl předem, a o tomto vlivu většinou neví. Přeceňuje, co by sám věděl bez znalosti výsledku (zpětný pohled, hindsight bias) [4].
- Má tři úrovně: zkreslená paměť (co jsem si tehdy myslel), nevyhnutelnost (muselo to tak dopadnout) a předvídatelnost (já to věděl). Brání učení a zvyšuje přehnanou jistotu [5].
- Pomáhá promyslet opak: jak se mohlo stát to, co nenastalo [5].
- Očekávání a předpoklady jednotlivých lidí zapsat před rozhodnutím a pak je porovnávat se skutečností. Ukáže to opakované chyby a slepá místa týmu i vedoucího [6].
- Kontrola proto stojí jen na zápisu z doby rozhodnutí: Úspěch, Stopka, termín, předpoklady, rizika, kdo nesouhlasil a proč. Co v zápisu chybí, se nedoplňuje z paměti, píše se „nezapsáno“ [produkt].
### Postup kontroly
1. **Kritéria:** tabulka Úspěch a Stopka | práh | skutečnost | splněno. Práh doslova z logu, číslo měřené stejnou definicí jako při rozhodnutí; když se definice změnila, napsat to [produkt].
2. **Předpoklady:** každý z podkladu označit platil / neplatil / neověřeno, s číslem [produkt].
3. **Rizika a nesouhlas z doby rozhodnutí:** naplnila se? Bez známkování, kdo „měl pravdu“ [produkt].
4. **Signály mimo kritéria:** co se stalo a kritérium to nezachytilo. Zapíše se jako **nové kritérium s datem** pro další kontrolu, staré kritérium ani práh se nepřepisují [produkt]. Kritérium vzniklé z dat, která už známe, je hypotéza, ne test; důvěru měnit jen podle dat, ze kterých nevzniklo [12].
5. **Verdikt:** vyšlo / částečně / nevyšlo, kvalita rozhodnutí, co dál (pokračovat, upravit, vrátit). Připíše se do stejného řádku logu jako „· **Výsledek d. m.:** …“ [produkt].

Vzor: nové město Brno od 1. 9., rozpočet 80 tis. Kč měsíčně, kontrola 1. 12. [produkt]

| Kritérium (log 2. 9.) | Práh | Skutečnost k 1. 12. | Splněno |
|---|---|---|---|
| Úspěch: noví stálí zákazníci v Brně | 25 do 30. 11. | 19 | ne |
| Úspěch: příspěvek pobočky po přímých nákladech | kladný od listopadu | +14 tis. Kč v listopadu | ano |
| Stopka: cena poptávky | nad 900 Kč 4 týdny po sobě | nejvýš 780 Kč | nespadla |
| Předpoklad: 2 úklidové týmy do 30. 9. | 2 týmy | 1 tým, druhý od 3. 11. | neplatil |
| Riziko (nesouhlas CFO): odchod pražských zákazníků | víc než 5 ze 140 | 2 ze 140 | nenaplnilo se |
| Nový signál, nebyl kritériem: storna do 30 dnů | nic | 18 % (Praha 6 %) | nové kritérium od 1. 12. |

Verdikt: **částečně**. Úspěch v zákaznících nesplněn hlavně kvůli předpokladu o náboru (slabý článek: informace), Stopka nespadla, nové kritérium storen se zkontroluje 1. 3. [produkt]
### Rozbor po akci a deník rozhodnutí
- Rozbor po akci (after action review) podle TC 25-20 je profesní diskuse o události zaměřená na standardy výkonu, kde účastníci sami zjistí, co se stalo, proč, a jak udržet silné a zlepšit slabé stránky [7]. Má probíhat v nepostihové atmosféře [7].
- Čtyři otázky z armádní příručky: co jsme chtěli udělat, co se skutečně stalo, co bylo správně nebo špatně a proč, co uděláme příště jinak [8].
- Zásady z praxe: konat ho brzy, ale ne hned; nevede ho vedoucí akce, ale někdo s odstupem; je to nástroj učení, ne vyvozování odpovědnosti; závěry rychle zapsat a předat dál [8].
- Post-mortem pitvá minulost pro zprávu. Rozbor po akci se plánuje předem, dívá se dopředu a končí plánem pro další podobnou akci [9]. Do firem to přenesli Darling, Parry a Moore [10].
- Deník rozhodnutí je u nás řádek v logu plus podklad. Kontrola do něj jen připisuje, nikdy nepřepisuje původní text [6] [produkt].
### Bez hledání viníka: hranice s Retrem
- Oponent hodnotí rozhodnutí proti jeho kritériím, ne práci rolí ani majitele. Postup bez viníka je v kapitole Retra, zde se neopakuje [produkt].
- Když slabý článek leží v podkladu (chyběla alternativa, neověřený předpoklad), Oponent to předá Retru jednou větou a dál to nerozebírá [produkt].
- Hodnotit má někdo, kdo za původní rozhodnutí neodpovídá: kdo rozhodl, má sklon obhajovat minulé kroky [11]. Proto Oponent běží mimo board [produkt].
### Kdy kontrola znamená nové rozhodnutí
- **Spadlá Stopka** vždy otevírá nové rozhodnutí pro majitele (pokračovat, upravit, vrátit), ne „počkáme další měsíc“ [produkt].
- Po neúspěchu mají lidé sklon přidávat peníze, aby ztrátu dohnali (eskalace závazku), hlavně když musí obhájit své dřívější rozhodnutí [11]. Pomáhá rada od někoho, kdo za předchozí ztráty neodpovídá, a hodnocení mířené dopředu místo obhajoby minulosti [11].
- **Nová data**, která vyvrací předpoklad (cena vstupu, zákon, platforma, konkurent), otevírají rozhodnutí i bez spadlé Stopky [produkt].
- **Neotevírá se**, když Stopka nespadla a nepřišla nová data, jen zklamal výsledek nebo má někdo jiný názor. To je zkreslení výsledkem [1][2] [produkt].

## Jak to Oponent používá
- Před kontrolou si vytáhne jen zápis z doby rozhodnutí a nová čísla. Výsledek čte až po tom, co si přečetl předpoklady a rizika [1][4] [produkt].
- Vyplní tabulku kritérií, předpokladů a rizik, nic v ní nedopočítává z paměti [6] [produkt].
- Dává dvě známky: výsledek a kvalitu rozhodnutí podle šesti článků. „Nevyšlo, ale rozhodnutí bylo dobré“ je platný verdikt [3].
- Ke každému „nevyšlo“ napíše aspoň jedno vysvětlení, které nesouvisí s kvalitou rozhodnutí (náhoda, provedení, vnější událost), a zváží ho [5].
- Signál mimo kritéria přidá jako nové kritérium s datem, nikdy nemění starý práh [12] [produkt].
- Při spadlé Stopce předloží majiteli nové rozhodnutí se třemi možnostmi a upozorní na riziko eskalace [11]. Sám nerozhoduje.

## Časté chyby
- Soudit rozhodnutí podle výsledku: „nevyšlo, takže to byla chyba“ [1][2].
- Opačně: dobrý výsledek brát jako důkaz dobrého rozhodnutí, i když ho zachránila náhoda [3].
- Rekonstruovat předpoklady z paměti po výsledku; „vždyť jsme to čekali“ [4][5].
- Posunout práh nebo přepsat kritérium, aby verdikt vyšel [12] [produkt].
- Měřit skutečnost jinou definicí čísla než při rozhodnutí a nenapsat to [produkt].
- Při spadlé Stopce „dát tomu ještě čas“ a přidat rozpočet bez nového rozhodnutí majitele [11].
- Otevřít uzavřené rozhodnutí jen proto, že zklamalo, bez nových dat [1] [produkt].
- Udělat z kontroly hledání viníka nebo rozbor práce rolí (to je Retro) [8] [produkt].
- Psát dlouhou zprávu o minulosti bez kroku dopředu [9].

## Zdroje
[1] Jonathan Baron, John C. Hershey, Outcome Bias in Decision Evaluation, Journal of Personality and Social Psychology 54(4), 569–579, 1988, https://bear.warrington.ufl.edu/brenner/mar7588/Papers/baron-hershey-jpsp1988.pdf (abstrakt, úvod a závěr o praktických důsledcích), staženo 2026-12-17
[2] Stuart Firestein, rozhovor s Annie Duke „The Resulting Fallacy Is Ruining Your Decisions“, Nautilus, 2017-11-30, https://nautil.us/the-resulting-fallacy-is-ruining-your-decisions-236901 (definice „resulting“, dovednost a štěstí; kniha Thinking in Bets, Portfolio 2018, otevřena nebyla), staženo 2026-12-17
[3] Carl Spetzler, Hannah Winter, Jennifer Meyer, Closing the Decision Quality Gap (shrnutí knihy Decision Quality, Wiley 2016), ChangeThis 139.04, 2016-03-16, https://sdg.com/wp-content/uploads/2024/03/Closing-the-Decision-Quality-Gap_gn3.pdf (dobré rozhodnutí proti dobrému výsledku, šest požadavků, nejslabší článek), staženo 2026-12-17
[4] Baruch Fischhoff, Hindsight ≠ foresight: the effect of outcome knowledge on judgment under uncertainty, Journal of Experimental Psychology: Human Perception and Performance 1(3), 288–299, 1975; přetisk Quality & Safety in Health Care 2003, https://pmc.ncbi.nlm.nih.gov/articles/PMC1743746 (abstrakt), staženo 2026-12-17
[5] Neal J. Roese, Kathleen D. Vohs, Hindsight Bias, Perspectives on Psychological Science 7(5), 411–426, 2012; tisková zpráva Association for Psychological Science 2012-09-06, https://www.psychologicalscience.org/news/releases/i-knew-it-all-along-didnt-i-understanding-hindsight-bias.html (tři úrovně, důsledky, promyslet opak; plný text nedostupný, 403), staženo 2026-12-17
[6] Ken Favaro, Manish Jhunjhunwala, Why Teams Should Record Individual Expectations, MIT Sloan Management Review, 2018-11-30, https://sloanreview.mit.edu/article/why-teams-should-record-individual-expectations (zápis očekávání a předpokladů předem, srovnání se skutečností), staženo 2026-12-17
[7] U.S. Army Research Institute for the Behavioral and Social Sciences, After Action Review: Methods and Tools, kolem 2000–2003, https://webharvest.gov/peth04/20041018161417/http://www.hqda.army.mil/ari/pdf/aa_review.pdf (citace definice z TC 25-20, nepostihová atmosféra), staženo 2026-12-17
[8] Gregory Sims, Learning in the Mud: The Case for After Action Reviews in Intelligence, Studies in Intelligence 65(1), CIA, 2021, https://cia.gov/resources/csi/static/Article_TheCaseForAfterActionReports.pdf (čtyři otázky podle A Leader's Guide to After Action Reviews, HQDA 2013; zásady), staženo 2026-12-17
[9] Charles S. Parry, Marilyn J. Darling, Emergent Learning in Action: The After Action Review, The Systems Thinker 12(8), Pegasus Communications, 2001, https://thesystemsthinker.com/wp-content/uploads/pdfs/120801pk.pdf (otázky, rozdíl post-mortem a AAR), staženo 2026-12-17
[10] Marilyn Darling, Charles Parry, Joseph Moore, Learning in the Thick of It, Harvard Business Review, 2005 (červenec–srpen), https://hbr.org/2005/07/learning-in-the-thick-of-it (jen anotace a autoři, paywall), staženo 2026-12-17
[11] Barry M. Staw, The Escalation of Commitment to a Course of Action, Academy of Management Review 6(4), 577–587, 1981, https://www.gwern.net/doc/psychology/cognitive-bias/sunk-cost/1981-staw.pdf (úvod a závěr: rada nezávislých, hodnocení dopředu), staženo 2026-12-17
[12] Alison Ledgerwood, The preregistration revolution needs to distinguish between predictions and analyses, PNAS 115(45), 2018, https://escholarship.org/uc/item/6m94342k (data použitá k sestavení předpovědi ji nemohou testovat; reakce na Nosek a kol., PNAS 2018, ten text otevřen nebyl), staženo 2026-12-17
