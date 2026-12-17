# Napojení firmy (onboarding)

Vede ho **Antikonzultant** (`antikonzultant`). Umí všechno, co tým z velké poradenské firmy: rozhovor s vedením, převzetí podkladů, nastavení procesů. Jen po sobě nenechá 200 slajdů a fakturu za hodiny juniorů, ale fungující board.

Napojení není jednorázová akce. Začne tím, co jde hned, a zbytek se dotahuje průběžně.

**Antikonzultant je průvodce majitele, dokud firmu nepřevezme Chief of Staff.** Do ostrého startu je jediný kontakt. Od ostrého startu běží porady a fronta přes Chief of Staff a Antikonzultant majiteli vysvětluje, jak board používat, a dolaďuje nastavení. **Předání** nastane, když je ostrý start podepsaný, aspoň 2 porady za sebou proběhly bez kritického nálezu kontrolora a majitel aspoň jednou rozhodl přes frontu. Antikonzultant pak napíše předávací zápis do `napojeni.md` a dál se stará jen o backlog napojení.

## Čtyři způsoby, jak začít

| Způsob | Kdy | Co Antikonzultant potřebuje | Jak dlouho |
|---|---|---|---|
| **Z podkladů** | firma má prezentaci, dokument nebo celý second brain | soubory; vytěží z nich, co jde, a zeptá se jen na mezery | jedna session |
| **Rozhovor** | podklady nejsou | majitele na rozhovor podle osnovy v příručce Antikonzultanta (`roles/antikonzultant/znalosti/`) | jedna až dvě session |
| **Jedna pozice** | firma chce jen jednoho člena boardu (třeba jen CPTO nebo CFO) | minimum o firmě + kontext, data a poučení jen pro tu roli | kratší |
| **Celá firma** | ostrý start celého boardu | všechno níže | několik session, pak průběžně |

U jedné pozice běží jen Chief of Staff v minimální podobě (fronta, souhrn) a vybraná role se svými specialisty. Ostatní role se doplní později stejným postupem.

## Co všechno napojení zahrnuje

| Oblast | Co se nastaví | Kam |
|---|---|---|
| **Firma** | byznys, cíle, metriky a jejich stropy, co je „velké rozhodnutí“, limit peněz pro Chief of Staff, jak majitel rozhoduje | `firma.md` |
| **Moduly** | kteří členové boardu a specialisté se zapnou | `firma.md` |
| **Tým** | lidé, jejich role, kdo co rozhoduje, kdo od boardu co dostává (agenda, úkoly, podklady) | `firma.md`, sekce Lidé |
| **Rytmus** | kdy porada boardu a týdenní souhrn, kdy Ranní káva, jestli se velká strategická témata řeší týdně nebo měsíčně, kanál (soubor, Slack, e-mail), porady týmu, na které board připravuje podklady | `rytmus.md` |
| **Data** | zdroje, přístup jen pro čtení se zkušebním dotazem, známé chytáky (dělá s Datovým analytikem) | `data.md` |
| **Znalosti firmy** | poučení podle rolí a rozhodnutí včetně zamítnutých, vždy se zdrojem | `pouceni/`, `rozhodnuti.md` |
| **Proaktivita** | metriky k hlídání a jejich pásma, katalog akcí, oprávnění pro naplánované běhy; všechny typy rozhodnutí začínají v režimu „učí se“ | `metriky.md`, `akce.md`, `autonomie.md` |

## Průběžné napojení

Všechno hned napojit nepůjde. Proto má každá firma **backlog napojení** (`napojeni.md`):

| Co chybí | Které role to omezuje | Co to stojí (čím jsou doporučení slabší) | Kdo dodá | Priorita | Stav |
|---|---|---|---|---|---|

- **Role to hlásí samy:** když při práci narazí na „chybí data / kontext / přístup“, zapíše se to do backlogu automaticky (dělá knihovník).
- **Chief of Staff** dává v týdenním souhrnu jeden řádek: co nejvíc chybí a o kolik by s tím byla doporučení lepší.
- **Antikonzultant** projde backlog po 30 dnech a pak čtvrtletně, nebo když majitel řekne „napoj X“. Napojuje po kouscích, každý kousek se zkušebním během.
- **Při velké změně firmy** (nový produkt, nový systém, nový člověk ve vedení) se pouští jen dotčená část.

## Kontrolní seznam pro ostrý start (pro každou zapnutou roli)

- [ ] Role ví, co firma dělá a jaké jsou cíle a stropy jejích metrik
- [ ] Data, která role potřebuje, mají úspěšný zkušební dotaz jen pro čtení, nebo jsou v backlogu jako chybějící
- [ ] Existující poučení a rozhodnutí k oboru role převedená, se zdrojem
- [ ] Rytmus nastavený, spouštěče otestované bez přítomnosti majitele ([proaktivita.md](proaktivita.md))
- [ ] Zkušební běh (porada nebo dotaz) prošel bez kritické chyby kontrolora
- [ ] Majitel ví, kde najde frontu a souhrny, a podepsal ostrý start (`napojeni.md`)
