# Přístupnost
Ověřeno: 2026-12-16 · Platnost: 12 měsíců (do 2027-12-16) · Zdroje: [1]–[8]
Kontext: Rezervační formulář, který nejde vyplnit čtečkou, palcem nebo se slabším zrakem, ztrácí rezervace stejně jako pomalý web. Od 28. 6. 2025 k tomu u části firem přibyla zákonná povinnost, takže role musí umět říct, kdy jde o konverze a kdy i o riziko pokuty.

## Pravidla a postupy
### WCAG 2.2
- WCAG 2.2 vyšlo 5. 10. 2023 [2]; aktuální text je doporučení W3C s datem 12. 12. 2024 [1]. Úrovně A, AA, AAA; běžný cíl je AA [1]. Kritérium 4.1.1 Parsing bylo vyřazeno [2].
- Nová kritéria 2.2 důležitá pro formulář [2]:
  - **2.5.8 Velikost cíle (minimum), AA:** klikací prvky aspoň **24 × 24 CSS px**, nebo tak daleko od sebe, aby se kruhy o průměru 24 px nepřekrývaly; výjimky: stejná funkce jinde na stránce, odkaz ve větě, prvek ve výchozí podobě prohlížeče, nezbytná nebo právně daná podoba [1].
  - **3.3.7 Nadbytečné zadávání, A:** co člověk už v tomtéž procesu zadal, se má předvyplnit nebo nabídnout k výběru [1][2].
  - **3.3.8 Přístupné přihlášení (minimum), AA:** žádný krok přihlášení nesmí stát na paměti, hádance nebo přepisování, pokud není alternativa nebo pomůcka [1][2].
  - **2.4.11 Fokus nezakrytý (minimum), AA:** prvek s fokusem z klávesnice musí zůstat aspoň částečně vidět, nesmí ho úplně zakrýt obsah webu (lepicí lišta, chat, cookie banner) [2].
  - Dále 3.2.6 Konzistentní nápověda (A) a 2.5.7 Tažení (AA): ke všemu, co jde jen tahem (posuvník, kalendář), musí existovat ovládání jedním klikem [2].
### Kontrast
- Text: aspoň **4,5:1**, velký text (od 18 bodů, nebo 14 bodů tučně) aspoň **3:1** (1.4.3, AA) [1].
- Netextové prvky (okraj pole, tlačítko, ikona, stav zaškrtnutí): aspoň **3:1** vůči okolí (1.4.11, AA) [1].
### Popisky a chybové hlášky
- Pole musí mít popisek nebo instrukci (3.3.2, A); chybné pole musí být označené a chyba popsaná textem (3.3.1, A); kde to jde, nabídnout opravu (3.3.3, AA) [1].
- Název a role prvku musí jít zjistit programově (4.1.2, A); stavové zprávy („Odesláno“, „2 chyby“) musí čtečka ohlásit bez přesunu fokusu (4.1.3, AA) [1].
- Prakticky: `<label for>` svázaný s `id` pole, ne atribut `title`; na mobilu nechat popisky viditelné [8].
- Chyby: souhrn nahoře s odkazy na pole, `role="alert"` u chyb bez načtení stránky, `aria-describedby` mezi polem a hláškou, ne jen barva, fokus na první chybné pole, jasné potvrzení úspěchu [7].
- 🟡 1.3.5 Účel vstupu (AA) chce u polí jako jméno, e-mail, telefon a adresa správný `autocomplete` (z obecné znalosti, neověřeno).
### Zákon 424/2023 Sb. a Akt o přístupnosti
- Zákon provádí směrnici (EU) 2019/882 [4] a je účinný od **28. 6. 2025** (§ 29) [3]. 🟡 Směrnice je ze 17. 4. 2019 (EUR-Lex mi stránku neotevřel, neověřeno).
- Služby v působnosti (§ 2 odst. 2): elektronické komunikace, audiovizuální služby, finanční služby, **elektronické obchodování**, e-knihy, vybraná doprava osob [3].
- Definice (§ 3 odst. 1 písm. i): služby poskytované na dálku přes web nebo mobilní zařízení, elektronicky, na individuální žádost spotřebitele, s cílem uzavřít spotřebitelskou smlouvu [3].
- Výjimka: zákon se nevztahuje na služby poskytovatele, který je **mikropodnik** (§ 2 odst. 3 písm. a)) [3], tedy **méně než 10 zaměstnanců a roční obrat nebo bilanční suma do 2 mil. EUR** [4]; definice odkazuje na nařízení (EU) 651/2014 [3].
- Kdo se dovolává výjimky kvůli nepřiměřené zátěži nebo zásadní změně (§ 15), musí to oznámit ČOI datovou schránkou a doložit posouzení [3][4].
- Dozor nad elektronickým obchodováním vykonává **Česká obchodní inspekce** (§ 19) [3].
- Pokuta za nezajištění přístupnosti služby až **10 000 000 Kč** (§ 25 odst. 7 písm. a), odst. 8); za lehčí porušení 1 nebo 2 mil. Kč [3].
- Smlouvy uzavřené před účinností lze plnit v nezměněné podobě nejdéle do 28. 6. 2030 (§ 28 odst. 5) [3].
- Normy: zákon konkrétní normu nejmenuje, splnění harmonizované normy se bere jako splnění požadavků (§ 16) [3]; MPO u webů a aplikací odkazuje na **EN 301 549** [6]. 🟡 Platná verze EN 301 549 v3.2.1 se opírá o WCAG 2.1 AA, ne 2.2 (z obecné znalosti, neověřeno).
### Týká se to online objednávky úklidu?
- Podle znění definice ano: rezervace úklidu domácnosti přes web je služba na dálku, elektronicky, na žádost spotřebitele, za účelem spotřebitelské smlouvy [3].
- Nejasné: (a) jestli stačí formulář „poptávky“, kdy smlouva vzniká až po telefonu; (b) úklid firem (B2B) spotřebitelská smlouva není [3]; (c) jestli je firma mikropodnik: Praha plus Brno snadno přesáhne 10 lidí a 🟡 jak se do počtu započítávají brigádníci a DPP, říká nařízení 651/2014, které jsem neotevřel. Výklad ČOI nebo MPO přímo k objednávkám služeb jsem nenašel [4][5].

## Jak to Web a konverze používá
- Nejdřív zjistit stav firmy: počet zaměstnanců a obrat proti limitu mikropodniku; výsledek zapsat jako rozhodnutí majitele, ne jako závěr role [4][produkt].
- Formulář projít na mobilu palcem: tlačítka a výběr termínu aspoň 24 × 24 px, chat ani cookie lišta nezakrývají pole s fokusem [1][2].
- Kontrast šedých placeholderů, okrajů polí a CTA proti 4,5:1 a 3:1; u reklamních landing pages s fotkou na pozadí zvlášť [1].
- Chybové hlášky přepsat tak, aby říkaly, co a jak opravit, byly u pole i v souhrnu a čtečka je ohlásila [1][7].
- Ve vícekrokové rezervaci nechtít znovu adresu nebo telefon (3.3.7) a nezamykat zákaznický účet za CAPTCHA bez alternativy (3.3.8) [1][2].
- Právní otázku (vztahuje se zákon?) vždy předat k potvrzení právníkovi; role jen připraví podklad [produkt].

## Časté chyby
- Placeholder místo popisku: po kliknutí do pole zmizí [produkt]; zdroj chce popisky viditelné i na mobilu [8].
- Chyba jen červeným rámečkem bez textu [1][7].
- Výběr termínu jen tažením nebo drobnými políčky kalendáře [1][2].
- Spoléhat na výjimku pro mikropodniky bez spočítání zaměstnanců a obratu [4].
- Brát „máme overlay plugin na přístupnost“ jako splnění WCAG; zdroj to neřeší, je to [produkt] varování.
- Zaměnit WCAG 2.2 AA s EN 301 549; zákon odkazuje na harmonizované normy, ne přímo na WCAG [3][6].

## Zdroje
[1] Web Content Accessibility Guidelines (WCAG) 2.2, W3C, 12. 12. 2024, https://www.w3.org/TR/WCAG22/, staženo 2026-12-16
[2] What's New in WCAG 2.2, W3C WAI, 5. 10. 2023, https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/, staženo 2026-12-16
[3] Zákon č. 424/2023 Sb., o požadavcích na přístupnost některých výrobků a služeb, Zákony pro lidi (AION CS), aktuální znění, https://www.zakonyprolidi.cz/cs/2023-424, staženo 2026-12-16
[4] Přístupnost výrobků a služeb (pro podnikatele), Česká obchodní inspekce, bez data, https://coi.gov.cz/pro-podnikatele/pristupnost-vyrobku-a-sluzeb-pro-podnikatele/, staženo 2026-12-16
[5] Zákon č. 424/2023 Sb., o požadavcích na přístupnost některých výrobků a služeb, MPO, 2. 2. 2024, https://mpo.gov.cz/cz/podnikani/standardizace/pristupnost-vyrobku-a-sluzeb/zakon-c--424-2023-sb---o-pozadavcich-na-pristupnost-nekterych-vyrobku-a-sluzeb--279601/, staženo 2026-12-16
[6] Návodné dokumenty k požadavkům zákona č. 424/2023 Sb. (přehled), MPO, 24. 3. 2026, https://mpo.gov.cz/assets/cz/podnikani/pristupnost-vyrobku-a-sluzeb/2026/3/Navodne-dokumenty-k-pozadavkum-zakona-c--424_2023-Sb--o-pozadavcich-na-pristupnost-nekterych-vyrobku-a-sluzeb-_1__1.pdf, staženo 2026-12-16
[7] User Notifications (Forms Tutorial), W3C WAI, 3. 6. 2022, https://www.w3.org/WAI/tutorials/forms/notifications/, staženo 2026-12-16
[8] Labeling Controls (Forms Tutorial), W3C WAI, 13. 5. 2024, https://www.w3.org/WAI/tutorials/forms/labels/, staženo 2026-12-16
