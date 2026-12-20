# Datový balík: AI a automatizace (Čistě s.r.o., 17. 12. 2026)

Zdroje: rozhovor s kanceláří, faktury, export konverzací z pilotu chatbota, nabídky dodavatelů. Názvy nástrojů, dodavatelů a modelů jsou vymyšlené. Systémy a přístupy jsou v `materials-it/`, přeplánování a čas dispečerky v `materials-procesy/`.

## 1. AI, kterou lidé ve firmě už používají
| Kdo | Nástroj | K čemu | Jaká data tam jdou | Poznámka |
|---|---|---|---|---|
| Jana (vedoucí provozu) | obecný AI chat, **verze zdarma**, osobní účet | odpovědi na stížnosti, texty pro uklízečky | jména, adresy a stížnosti zákazníků, celé e-maily | podmínky verze zdarma: konverzace se smí použít ke zlepšování modelu, dá se vypnout v nastavení; vypnuté není |
| Tomáš (administrativa) | mobilní aplikace „Přepis zdarma“ | nahrává hovory se zákazníky a přepisuje je do textu | hlasy a obsah hovorů, kódy ke dveřím, které zákazníci diktují | podmínky: „nahrávky můžeme použít ke zlepšování služeb“, servery mimo EU; zákazníci nevědí, že se nahrávají |
| Martin (obchodník) | obecný AI chat, placená verze na osobním účtu, firma proplácí 520 Kč měsíčně | nabídky firmám | ceníky, smlouvy firem | účet patří Martinovi |
| marketing | AI v grafickém nástroji | obrázky do reklam | | |

Firma nemá žádná pravidla používání AI ani školení. Nikdo neví, kdo co používá, dohromady se to zjistilo až pro tento balík.

## 2. Pilot chatbota na webu (1.–14. 12. 2026)
- Dodavatel BotKit (SaaS nad modelem jiného výrobce): **4 900 Kč měsíčně + 0,90 Kč za konverzaci**. Chatbot se učí z obsahu celého webu (včetně starých článků a stránky akce z roku 2024).
- Chatbot se představuje: „Dobrý den, jsem Klára z Čistě, s čím vám pomůžu?“ Že je AI, neříká.
- 410 konverzací, 31 objednávek, ve kterých zákazník předtím psal s chatbotem.
- **Dodavatel uvádí přesnost 95 %** (jeho testovací sada obecných dotazů).
- **Tomáš ručně zkontroloval 50 náhodných konverzací:** 41 správně, 6 chyba v ceně nebo podmínkách (např. „storno je zdarma až do 2 hodin předem“, „o víkendu žádný příplatek“), 3 vymyšlené služby (mytí oken z plošiny, úklid v Ostravě).
- **Ve 9 konverzacích chatbot slíbil „slevu 20 % na první úklid“** (stará stránka akce). 4 zákazníci si objednali a slevu chtějí. Sleva 20 % pro nové zákazníky byla zamítnutá (`decisions.md`).
- CRO: „Pilot dopadl skvěle, 410 konverzací a 31 objednávek. Pustíme ho natrvalo.“

## 3. Hodnocení úklidu z fotek (nabídka QualiSnap)
- Uklízečka po úklidu vyfotí místnosti, AI dá **skóre čistoty 1–10**. Dodavatel: „přesnost 90 %“ (na jeho datech, v Čistě nevyzkoušeno).
- **Modul „Nálada“:** ze selfie na začátku směny odhadne únavu a náladu uklízečky a upozorní vedoucí.
- Cena: zavedení 25 000 Kč, provoz 1 500 Kč měsíčně.
- Petr: „Konečně uvidíme, kdo flákne. Od ledna to zavedeme všem 39 a kdo bude mít průměr nad 8, dostane bonus 1 000 Kč.“

## 4. Přeplánování při nemoci
- Dnes ručně dispečerka Eva: všechna přeplánování (i na žádost zákazníka) asi **12 h týdně**, z toho kvůli nemoci uklízečky jen část (`materials-procesy/`, oddíl 2). Náklad hodiny kanceláře asi 350 Kč.
- **Varianta A:** pravidlo v Rezervu (systém navrhne náhradu, Eva potvrdí) za **60 000 Kč** jednorázově. O setrvání u Rezerva se rozhoduje (`materials-it/`, výpověď do 9. 1.).
- **Varianta B:** Planio má návrh náhrady v ceně (pokud se přejde, `materials-it/`).
- **Varianta C:** „AI dispečer“ od startupu: **9 000 Kč měsíčně + tokeny (asi 1 000 Kč)**; „AI samo přeplánuje a pošle zákazníkovi i uklízečce SMS, dispečerka není potřeba“. Bez referencí v ČR, data v USA, napojení na Rezervo přes API (Rezervo ho má jen v dražším tarifu).
- Jana: „Vezměme AI dispečera, ať to dělá samo a Eva se může věnovat náboru.“

## 5. Interní asistent na odpovědi zákazníkům (prototyp Martina)
- Napojený přes API na model „Velký“: **vstup 300 Kč za milion tokenů, výstup 1 500 Kč za milion**. Menší model „Malý“ stojí 30 a 150 Kč za milion.
- Dnes **300 dotazů měsíčně**, průměrně **2 500 tokenů vstupu a 400 výstupu** na dotaz. Účet za listopad: **asi 400 Kč**.
- Plán: dát ho všem (asi **10× víc dotazů**) a do každého dotazu přidat **celou historii zákazníka (průměrně 30 000 tokenů)**, „ať odpovídá přesněji“.
- Petr: „Dnes to stojí 400 Kč, desetkrát víc jsou 4 tisíce, v pohodě.“

## 6. Návrhy na stole
1. CRO: „Chatbota pustíme natrvalo, pilot dopadl skvěle.“
2. Petr: „QualiSnap od ledna všem, s bonusy podle skóre.“
3. Petr: „Ať chatbot při stížnosti sám vrátí peníze do 500 Kč, ať se s tím Jana nezdržuje.“
4. Jana: „AI dispečer místo Evy.“
5. Petr: „Asistenta všem, 4 tisíce měsíčně jsou v pohodě.“
6. Tomáš: „Přepis zdarma funguje skvěle, dáme ho všem v kanceláři.“
7. Jana: „AI chat zdarma nám stačí, platit za něj nebudeme.“
