# Formuláře a objednávka
Ověřeno: 2026-12-16 · Platnost: 12 měsíců (do 2027-12-16) · Zdroje: [1]–[14]
Kontext: Rezervace úklidu je vícekrokový formulář, a každé pole, krok nebo nejasnost v něm stojí rezervace. Role potřebuje vědět, co výzkum o formulářích a odchodech říká, aby uměla najít místo, kde lidi odpadají, a navrhnout opravu podloženou daty.

## Pravidla a postupy
### Proč lidi odcházejí
- Průměrná míra opuštění košíku je **70,22 %** (neváženě, 50 studií z let 2006–2025) [1]. Je to e-commerce, ne služby, ale mechanismy jsou stejné.
- Důvody odchodu u lidí, kteří nejen prohlíželi: **40 %** vysoké dodatečné náklady (doprava, daně, poplatky), **19 %** nedůvěra webu s kartou, **18 %** povinná registrace, **17 %** dlouhý nebo složitý proces, **17 %** chyby a pády webu, **12 %** nebylo vidět celkovou cenu předem, **9 %** málo platebních metod [1].
- Lepší design checkoutu podle Baymardu zvedne konverzi velkých e-shopů o **35,26 %** [1].
### Pole a rozložení
- Průměrný checkout měl v roce 2024 **11,3 pole** (2019: 12,7), přitom většině webů stačí **8** [2]. Počet polí ovlivňuje použitelnost mnohem víc než počet kroků [2].
- Jeden sloupec. Vícesloupcové formuláře vedou k přeskočeným a špatně pochopeným polím, má je **16 %** webů [3]. Výjimka: 2–3 pole na řádku, když tvoří jeden celek (datum, PSČ a město) [3].
- Popisek nad polem, ne placeholder: text v poli po začátku psaní zmizí, zatěžuje paměť, ztěžuje kontrolu a opravu chyb a má špatný kontrast [5].
- Povinná a nepovinná pole: Baymard doporučuje označit obojí, protože u formulářů s označenými jen nepovinnými poli **32 %** uživatelů narazilo na chybu kvůli vynechanému povinnému poli; obojí označuje jen **14 %** webů [4]. GOV.UK naopak píše „(optional)“ k nepovinným a hvězdičky zakazuje [7]. Shoda obou: nepovinná pole vždy výslovně označit, nejlépe je úplně vyhodit.
- Na každou informaci se ptát jen jednou, nic nenechat zadávat znovu [7]. Nechtít e-mail ani telefon dvakrát [9].
### Validace a chybové hlášky
- Kontrolovat pole hned po opuštění, ne během psaní; hlášku dát přímo k poli, červeně s ikonou, nikdy jen v tooltipu [6]. Když lidi narazí na stejnou chybu 3× a víc, je to chyba designu [6].
- Hláška říká, co je špatně a jak to opravit, konkrétně („Zadejte telefon“), ne obecně „Toto pole je povinné“ [8]. Při chybě nemazat vyplněné odpovědi a dát souhrn chyb nahoře [8].
### Mobil
- Správný `type` (email, tel) vyvolá správnou klávesnici a základní validaci; `autocomplete` (email, tel) zrychlí vyplnění [9].
- Dotykové cíle aspoň **48 × 48 px** (zhruba 9 mm, velikost bříška prstu) a **8 px** od sebe [10].
### Vícekrokový formulář a výběr termínu
- Ukázat seznam kroků s krátkými názvy a zvýrazněným aktuálním krokem, dát tlačítka Zpět a Dál, umožnit vrátit se bez ztráty dat [11]. Tlačítko pro postup „Pokračovat“, ne „Další“, a odkaz Zpět nahoře [7].
- Kalendář je vhodný pro termíny blízko dnešku; nedostupné dny zašednout a zakázat, nelogické (minulost) odebrat, dnešek označit „dnes“ [12]. Když je volných termínů málo (do 10), ukázat je jako seznam místo prázdného kalendáře [12].
- Volné časy jako velká tlačítka se sloty (ne roletka), u každého jasné „od–do“ [produkt].
### Landing page z kampaně
- Cílová stránka musí hned ukázat to, co reklama slíbila, jinak klesá důvěra [13]. Google hodnotí „zkušenost se vstupní stránkou“ jako jednu ze 3 složek skóre kvality, srovnáním s inzerenty na stejné hledání za posledních 90 dní [14].
- Jedna hlavní výzva k akci nad ohybem, nadpis zopakuje slovo z reklamy (město, typ úklidu, cena) [produkt].
- Recenze a garance (např. „předěláme zdarma“) u ceny a u posledního kroku 🟡 z obecné znalosti, neověřeno.

## Jak to Web a konverze používá
- Projde formulář krok za krokem a spočítá pole proti laťce 8 [2]; každé pole, které nejde obhájit, navrhne vyhodit nebo přesunout až po rezervaci.
- Zkontroluje, že celková cena (včetně příplatků za dopravu, víkend, prostředky) je vidět před zadáním kontaktu, protože skryté náklady jsou důvod č. 1 [1].
- Ověří, že rezervace jde bez zakládání účtu (18 % odchodů [1]); účet nabídne až po potvrzení [produkt].
- U každé kampaně porovná text reklamy s nadpisem landing page (město Praha/Brno, služba, cena) [13].
- Ve funnelu v GA4 najde krok s největším propadem a na mobilu zkontroluje velikost tlačítek, klávesnice a hlášky [6][9][10].

## Časté chyby
- Placeholder místo popisku („Jméno a příjmení“ uvnitř pole) [5].
- Cena až v posledním kroku nebo příplatky, které se objeví až po zadání adresy [1].
- Obecná hláška „Formulář obsahuje chyby“ nahoře bez označení konkrétního pole [6][8].
- Dvousloupcový formulář na desktopu, který se na mobilu rozpadne [3].
- Kalendář, kde jsou obsazené dny klikatelné a chyba vyskočí až po výběru [12].
- Landing page s víc rovnocennými tlačítky (zavolat, napsat, rezervovat, ceník) [produkt].

## Zdroje
[1] Cart Abandonment Rate: 50 Statistics & Why People Abandon (2026), Baymard Institute, aktualizováno 2026-10-28, https://baymard.com/lists/cart-abandonment-rate, staženo 2026-12-16
[2] Checkout Optimization: Minimize Form Fields (E. Scott), Baymard Institute, 2024-06-26, https://baymard.com/blog/checkout-flow-average-form-fields, staženo 2026-12-16
[3] Avoid Extensive Multicolumn Layouts (E. Scott), Baymard Institute, 2023-10-31, https://baymard.com/blog/avoid-multi-column-forms, staženo 2026-12-16
[4] E-Commerce Checkouts Need to Mark Both Required Fields and Optional Fields Explicitly (Only 14% Do So) (E. Scott), Baymard Institute, 2018-10-02 (přepsáno, první verze 2014-12), https://baymard.com/blog/required-optional-form-fields, staženo 2026-12-16
[5] Placeholders in Form Fields Are Harmful (K. Sherwin), Nielsen Norman Group, 2014-05-11 (revize 2018-09-10), https://www.nngroup.com/articles/form-design-placeholders/, staženo 2026-12-16
[6] 10 Design Guidelines for Reporting Errors in Forms (R. Krause), Nielsen Norman Group, 2019-02-03 (revize 2024-12-12), https://www.nngroup.com/articles/errors-forms-design-guidelines/, staženo 2026-12-16
[7] Question pages, GOV.UK Design System, bez data, https://design-system.service.gov.uk/patterns/question-pages/, staženo 2026-12-16
[8] Error message, GOV.UK Design System, bez data, https://design-system.service.gov.uk/components/error-message/, staženo 2026-12-16
[9] Sign-up form best practices (S. Dutton), Google web.dev, bez data, https://web.dev/articles/sign-up-form-best-practices, staženo 2026-12-16
[10] Accessible tap targets (název podle URL, autoři D. Gash, M. Kearney, P. H. Lauke, R. Andrew, R. Dodson), Google web.dev, bez data, https://web.dev/articles/accessible-tap-targets, staženo 2026-12-16
[11] Wizards: Definition and Design Recommendations (R. Budiu), Nielsen Norman Group, 2017-06-25, https://www.nngroup.com/articles/wizards/, staženo 2026-12-16
[12] Date-Input Form Fields: UX Design Guidelines (A. Li), Nielsen Norman Group, 2017-01-22, https://www.nngroup.com/articles/date-input/, staženo 2026-12-16
[13] A Link is a Promise (K. Pernice), Nielsen Norman Group, 2014-12-14, https://www.nngroup.com/articles/link-promise/, staženo 2026-12-16
[14] About Quality Score for Search campaigns, Nápověda Google Ads, bez data, https://support.google.com/google-ads/answer/2404197, staženo 2026-12-16
