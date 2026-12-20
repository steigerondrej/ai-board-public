# Google Ads: osvědčené postupy a týdenní kontrola
Ověřeno: 2026-12-16 · Platnost: 3 měsíce · Zdroje: [1]–[12]
Kontext: malé české firmy s rozpočtem 20–200 tis. Kč měsíčně, málo konverzí na kampaň, cílení CZ a EU. Google své postupy píše pro účty s dostatkem dat; u malého účtu je hlavní riziko rozdrobení dat a předčasné závěry. Značení: **[Google]** = Google to uvádí, **[produkt]** = pravidlo palce produktu AI board, ne tvrzení Googlu.

## Pravidla a postupy
### Struktura účtu pro malý rozpočet
- [Google] Klíčová slova se stejným rozpočtem nebo cílem patří do jedné kampaně, slova se stejnou landing page nebo kreativou do jedné reklamní sestavy. Jednoslovné sestavy sloučit do tematických, shody jednoho slova nedublovat přes více sestav, nedělit kampaně podle zařízení („Smart Bidding už zařízení zohledňuje“). Smart Bidding funguje nejlépe při optimalizaci na jeden cíl [1].
- [Google] Kampaně s jedním cílem a přesná data o konverzích; Smart Bidding párovat s broad match a RSA; strategie testovat experimentem na velké a dlouho běžící kampani [2].
- [Google] Více kampaní se stejnou strategií může jet na portfolio strategii nebo sdíleném rozpočtu; když kampaně se sdíleným rozpočtem jedou na různých portfoliích, je strategie „misconfigured“ [5].
- [produkt] Při 20–200 tis. Kč měsíčně typicky 1–3 Search kampaně (brand, non-brand, případně druhá služba s jinou marží) a nanejvýš jedna PMax. Každá strategie s cílovou CPA nebo ROAS by měla mít aspoň zhruba 30 konverzí za 30 dní; pod tím radši Maximize conversions bez cíle nebo sloučit. 🟡 z obecné znalosti, neověřeno: Google na ověřených stránkách žádné pevné minimum konverzí pro Search neuvádí.
- [Google] Demand Gen s Target CPA: denní rozpočet aspoň 10× cílová CPA (viz kapitola 04). [produkt] Proto u rozpočtu pod zhruba 50 tis. Kč Demand Gen s CPA cílem nedoporučovat.

### Brand a non-brand
- [Google] Exact match v Search kampani má přednost před PMax; brand exclusions v PMax blokují značkové dotazy v inventáři Search, Shopping a YouTube search; vylučující slova a brand exclusions platí i pro search themes [8][12].
- [Google] Google na ověřených stránkách oddělení brand a non-brand výslovně nedoporučuje; říká jen, že segmentovat se má podle byznys cíle a sdíleného rozpočtu nebo cíle [1].
- [produkt] Brand oddělit do vlastní kampaně, protože má jiný cíl (CPA bývá násobně nižší) a smíchaný s non-brand by maskoval drahý non-brand. Na PMax pak dát brand exclusion na vlastní značku a reportovat brand a non-brand zvlášť.

### Změny cílů a vyhodnocení
- [Google] Bidder reaguje během minut, ale nový cíl se ustálí za 1–2 konverzní cykly (cyklus = typická doba od kliknutí ke konverzi). Nedělat víc změn cíle v jednom cyklu bez skutečného byznys důvodu. Velká změna cíle má podobně velký dopad na výdaje nebo objem. Hodnotit až po nahlášení 100 % konverzí [3].
- [Google] Vyhodnocovat za 2 konverzní cykly nebo 2 týdny, podle toho, co je delší; změna rozpočtu, cíle nebo kreativy nespouští learning status [4]. Konkrétní procento změny Google neuvádí [3][4].
- [produkt] Cíl CPA nebo ROAS měnit po krocích max. 10–20 % a nejvýš jednou za konverzní cyklus (min. 2 týdny).
- [Google] Od 17. 8. 2026 se kampaně s Target CPA a ROAS, které jsou „Limited by budget“, drží cíle přísněji; kampaně, které cíl překonávaly, mohou bez zásahu ztratit výkon. Google doporučuje nastavit cíl podle skutečné CPA/ROAS za minulý měsíc bez období zpoždění konverzí, nebo přejít na Maximize, nechat rezervu v rozpočtu a čekat 1–2 cykly; nedělat kvůli tomu data exclusions. Pod 7 konverzí Google cíl nedoporučí [5].
- [Google] U PMax použít stejné konverzní cíle jako v Search, cíl převzít z ostatních kampaní a při hodnocení vynechat posledních N dní zpoždění konverzí. Final URL expansion nechat zapnuté a vyloučit nevhodné URL (kariéra, FAQ) [8]. Slabé assety měnit nejdřív po 2–3 týdnech; doporučené počty: 11+ nadpisů, 2+ dlouhé nadpisy, 4+ popisy, 4+ obrázky 1,91:1 a 4+ 1:1, aspoň 1 video [9].

### Rozpočet a tempo čerpání
- [Google] Denní útrata může být až 2× průměrného denního rozpočtu, měsíčně se zaplatí max. 30,4× denní rozpočet. Po změně rozpočtu v půlce měsíce je strop nový denní rozpočet × zbývající kalendářní dny [6].
- [Google] „Limited by budget“: rozpočet je příliš nízký, nebo kampaň s Maximize clicks by s vyšším rozpočtem měla víc provozu. Doporučený rozpočet Google neukáže, když kampaň rozpočet málokdy vyčerpá nebo má málo dat [5].
- [produkt] Při omezeném rozpočtu nejdřív zúžit (lokace, rozvrh, vylučující slova, odebrat slabé sestavy), teprve potom navrhnout navýšení s odhadem CPA dalších konverzí.

### Experimenty
- [Google] Vlastní experimenty jdou pro Search, Display, Video a Hotel, ne pro App a Shopping. Inzerent volí podíl rozpočtu; Search umí rozdělení podle cookies nebo podle hledání. Naplánovat jde až 5 experimentů, běží vždy jeden. Výsledek jde uplatnit do původní kampaně nebo převést na novou [7].
- [Google] Nechat běžet 2–3 týdny. Statisticky významný výsledek označí modrá hvězdička; důvody, proč chybí: krátká doba, málo provozu, malý podíl rozpočtu, nebo změna žádný rozdíl neudělala. Hladinu jistoty jde v reportu upravit [7].
- [produkt] Testovat jen jednu velkou změnu (strategie, landing page, broad match), ne drobnosti; při pár desítkách konverzí měsíčně počítat s 4–6 týdny a s tím, že významnost nemusí přijít.

### Týdenní kontrola (pondělí, cca 30 minut)
1. Hledané výrazy a vylučující slova včetně search terms v PMax (postup v kapitole 01) [8].
2. Zamítnuté a omezené reklamy v Policy manageru: odvolání max. 3× na reklamu, mezi odvoláními aspoň 24 hodin; po neúspěchu drobně upravit text nebo URL kvůli novému procházení. Od 21. 7. 2026 se z účtu nedá odvolat rozhodnutí starší 6 měsíců [10].
3. Zdraví měření: počet konverzí podle akce proti minulému týdnu; při výpadku hned navrhnout data exclusion na dny kliknutí [11].
4. Tempo čerpání: útrata proti 30,4× dennímu rozpočtu, stav „Limited by budget“ [5][6].
5. Historie změn za týden (kdo, co, kdy, 2 roky zpět) a co z toho udělalo auto-apply [12].
6. Doporučení Googlu: projít, nic neaplikovat bez vyhodnocení dopadu na CPA.

## Jak to Výkonnostní reklama používá
- Každý návrh značí, jestli stojí na tvrzení Googlu, nebo na pravidle palce produktu, aby majitel věděl, co je fakt.
- Před změnou cíle zjistí konverzní cyklus a navrhne změnu až po 2 cyklech nebo 2 týdnech dat.
- U malých účtů navrhuje slučování, ne další dělení; nová kampaň jen pro jiný rozpočet, cíl nebo trh.
- Brand reportuje zvlášť a upozorní, když PMax nebo non-brand začne sbírat značkové dotazy.
- Týdenní kontrolu vede jako checklist v pevném pořadí a hlásí jen odchylky a návrhy na schválení.
- Experiment navrhuje jen tam, kde objem dat dává šanci na výsledek; jinak doporučí sledovat před a po s výslovným upozorněním na nejistotu.

## Časté chyby
- Rozdrobit malý rozpočet do mnoha kampaní a sestav, takže žádná strategie nemá dost konverzí.
- Měnit cíl CPA každých pár dní a hodnotit výsledky dřív, než se nahlásí zpožděné konverze.
- Nechat po 17. 8. 2026 kampaně Limited by budget se starým cílem, který dřív překonávaly.
- Míchat brand a non-brand v jedné kampani a chválit „levné CPA“, které tvoří hlavně značka.
- Vyhlásit vítěze experimentu po týdnu bez hvězdičky významnosti.
- Panikařit při denní útratě nad rozpočtem; rozhoduje měsíční strop 30,4×.
- Opakovaně odvolávat zamítnutí bez úpravy reklamy.

## Zdroje
[1] The ABCs of Account Structure, Google Ads Help, bez data, https://support.google.com/google-ads/answer/14752782, staženo 2026-12-16
[2] Finding success with Smart Bidding, Google Ads Help, bez data, https://support.google.com/google-ads/answer/6167140, staženo 2026-12-16
[3] How to make target adjustments with Search Smart Bidding, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10433846, staženo 2026-12-16
[4] About Smart Bidding learning, Google Ads Help, bez data, https://support.google.com/google-ads/answer/13020501, staženo 2026-12-16
[5] Frequently asked questions about changes to Target-based bid strategies (https://support.google.com/google-ads/answer/17125145) a Fix "Limited by budget" status (https://support.google.com/google-ads/answer/6385220), Google Ads Help, bez data, staženo 2026-12-16; o „misconfigured“ sdíleném rozpočtu viz About bid strategy statuses, https://support.google.com/google-ads/answer/6263057 (🟡 jen z výsledku vyhledávání, stránka nestažena)
[6] About spending limits, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10486637, staženo 2026-12-16
[7] Set up a custom experiment (https://support.google.com/google-ads/answer/6261395) a Monitor your experiments (https://support.google.com/google-ads/answer/6318747), Google Ads Help, bez data, staženo 2026-12-16
[8] Multiply conversions with Performance Max (https://support.google.com/google-ads/answer/11189316) a About Performance Max campaigns (https://support.google.com/google-ads/answer/10724817), Google Ads Help, bez data, staženo 2026-12-16
[9] Best practices for asset groups in Performance Max campaigns, Google Ads Help, bez data, https://support.google.com/google-ads/answer/14528220, staženo 2026-12-16
[10] Fix a disapproved ad or appeal a policy decision, Google Ads Help, bez data, https://support.google.com/google-ads/answer/9338593, staženo 2026-12-16
[11] Use data exclusions for conversion data outages, Google Ads Help, bez data, https://support.google.com/google-ads/answer/10276486, staženo 2026-12-16
[12] About change history (https://support.google.com/google-ads/answer/19888) a Apply brand exclusions to Performance Max or Search campaigns (https://support.google.com/google-ads/answer/14505308), Google Ads Help, bez data, staženo 2026-12-16
