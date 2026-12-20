# Úzká místa a tok práce
Ověřeno: 2026-12-17 · Platnost: 24 měsíců (do 2028-12-17) · Zdroje: [1]–[7]
Kontext: Role má najít, kde se práce hromadí a proč čeká. K tomu potřebuje tři nástroje: Littleův zákon (kolik práce je rozdělané a jak dlouho čeká), teorii front (proč plně vytížený člověk znamená dlouhé čekání) a hledání úzkého místa.

## Pravidla a postupy
### Littleův zákon
- L = λW: průměrný počet položek v systému = průměrný příchod za jednotku času × průměrná doba v systému; poprvé dokázal Little 1961 (Operations Research 9(3)) [1].
- V provozním řízení se píše jako TH = WIP / CT (průchod = rozpracovaná práce / průběžná doba) [1].
- Platí i při nerovnoměrném příchodu (ráno málo, v poledne špička) a nezávisle na pořadí obsluhy (kdo dřív přijde, priority) [1].
- Vyšší výkon jde získat jen víc rozpracované práce, nebo kratší průběžnou dobou, pokud se nezmění samotný proces [1].
- Zákon slouží k měření z minulých dat, ne k předpovědi; pro prognózu je potřeba sbírat data za víc dní [1].
- Příklad: kancelář má průměrně 30 otevřených reklamací a vyřeší 10 denně, takže reklamace čeká průměrně 3 dny (W = L/λ) [1].
### Vytížení a čekání (teorie front)
- Průměrné čekání ve frontě ≈ doba obsluhy × ρ/(1 − ρ) × (C²(A) + C²(S))/2, kde ρ je vytížení a C² rozptyl příchodů a obsluhy (Allen-Cunneenova aproximace) [2].
- Při běžném rozptylu (C² = 1) je čekání v násobcích doby obsluhy: při vytížení 50 % 1×, 80 % 4×, 90 % 10×, 95 % 19× [2].
- Aproximace je přesná pro M/G/1, jinak horní mez, a zpřesňuje se, když se vytížení blíží 100 % [2].
- Kingman (1961): při vysokém vytížení má čekací doba exponenciální rozdělení, tedy občas extrémně dlouhá čekání [2].
- Stejný vzorec se v provozním řízení běžně nazývá Kingmanova nebo VUT rovnice 🟡 z obecné znalosti, neověřeno.
- Druhá páka vedle vytížení je rozptyl: nerovnoměrné příchody a různě dlouhá práce prodlužují čekání stejně jako vytížení [2].
### Úzké místo (teorie omezení, Goldratt)
- Každý systém má aspoň jedno omezení, které určuje jeho výkon [4].
- Pět kroků: 1) najdi omezení, 2) vytěž ho naplno, 3) podřiď mu všechno ostatní, 4) rozšiř ho, 5) nedovol, aby se omezením stala setrvačnost, a vrať se ke kroku 1 [3].
- Po rozšíření se omezení přesune jinam; proto je to neustálý cyklus [3].
### Plýtvání v Lean
- Muda je každá činnost, která spotřebuje zdroje a nepřidá hodnotu pro zákazníka [6].
- Sedm druhů (Ohno): nadvýroba, čekání, zbytečný přesun, zbytečné zpracování, zásoby, zbytečný pohyb, opravy (kontrola, předělávky, zmetky) [5].
- Nadvýroba je nejhorší, protože živí ostatních šest [5].
- Mura je nerovnoměrnost (rozvrh řízený systémem, ne poptávkou), muri přetížení lidí nad jejich možnosti [6].
### Mapa toku hodnoty (stručně)
- Diagram všech kroků toku práce i informací od objednávky po dodání; kreslí se současný a cílový stav [7].
### Přeplánování a změny na poslední chvíli
- Každá změna termínu je nová položka ve frontě dispečinku a zvyšuje rozptyl, takže prodlužuje čekání všech ostatních (odvozeno z [2]) [produkt].
- Změna méně než 24 h předem by měla mít pevný postup: kdo ji přijme, kdo potvrdí uklízečce, kdo klientovi [produkt].
- Podíl zakázek změněných méně než 24 h předem stojí za sledování jako samostatné číslo [produkt].
### Měření průběžné doby
- Měř od vzniku požadavku po jeho uzavření, ne jen dobu samotné práce; rozdíl je čekání [produkt].
- Stačí tři čísla týdně: počet otevřených položek (L), počet uzavřených (λ) a průměrná doba (W); musí sedět přes L = λW [1].

## Jak to Procesy a úkoly používá
- Jednou týdně spočítá pro kancelář L, λ a W u reklamací, nových zakázek a náboru z ClickUpu (čas ve stavech) a z rezervačního systému.
- Hledá úzké místo: kde je nejvíc položek ve stavu "čeká" a kdo je vytížený nad 80 %. Typicky jeden dispečer, přes kterého jde všechno přeplánování v Praze i Brně.
- U úzkého místa navrhne nejdřív kroky 2 a 3 (ochránit čas dispečera, ostatní mu posílají kompletní podklady), až potom najmout dalšího člověka (krok 4).
- Plán uklízeček nenavrhuje na 100 %: rezerva 10–20 % kapacity na nemoci a změny klientů [produkt].
- Přeplánování na poslední chvíli sleduje jako samostatné číslo a navrhne, kdo ho vlastní; nic sám nemění v rezervačním systému.
- Mapu toku kreslí jen pro jeden proces najednou (např. od poptávky klienta po první úklid).

## Časté chyby
- Hodnotit lidi podle vytížení a tlačit ho k 100 %; čekání pak roste skokově [2].
- Zrychlovat krok, který není úzkým místem; systém tím nezrychlí [3].
- Měřit jen dobu samotné práce a ne čekání mezi kroky [1].
- Brát přeplánování jako normální provoz a nepočítat ho [produkt].
- Zahájit víc věcí naráz "aby se něco dělo"; víc rozdělané práce při stejném výkonu znamená delší čekání [1].
- Kreslit velkou mapu celé firmy, která skončí v šuplíku [produkt].

## Zdroje
[1] Little J. D. C., Little's Law as Viewed on Its 50th Anniversary, Operations Research 59(3):536–549, 2011, https://doi.org/10.1287/opre.1110.0940 (plný text čten z kopie https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf), staženo 2026-12-17
[2] Technion, Service Engineering, Class 11: GI/GI/1, GI/GI/n, Exact & Approximate Analysis (přednáškové slajdy), nedatováno, https://serveng.technion.ac.il/files/Lectures/Lecture_GGQ's_FULL_Marked.pdf, staženo 2026-12-17
[3] TOC Institute, The Five Focusing Steps, 2021, https://www.tocinstitute.org/five-focusing-steps.html, staženo 2026-12-17
[4] TOC Institute, Theory of Constraints, 2021, https://www.tocinstitute.org/theory-of-constraints.html, staženo 2026-12-17
[5] Lean Enterprise Institute, Lexicon: Seven Wastes, nedatováno, https://www.lean.org/lexicon-terms/seven-wastes/, staženo 2026-12-17
[6] Lean Enterprise Institute, Lexicon: Muda, Mura, Muri, nedatováno, https://www.lean.org/lexicon-terms/muda/, staženo 2026-12-17
[7] Lean Enterprise Institute, Lexicon: Value-Stream Mapping, nedatováno, https://www.lean.org/lexicon-terms/value-stream-mapping/, staženo 2026-12-17
