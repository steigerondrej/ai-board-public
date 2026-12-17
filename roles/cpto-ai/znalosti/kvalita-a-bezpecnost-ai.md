# Kvalita a bezpečnost AI
Ověřeno: 2026-12-17 · Platnost: 6 měsíců (do 2027-06-17) · Zdroje: [1]–[16]
Kontext: Malá a střední firma, která AI nasazuje nebo kupuje hotovou (chatbot pro zákazníky, asistent pro zaměstnance, agent s přístupem do systémů), nevyvíjí vlastní model. Neplatí jako právní posouzení (GDPR, smlouvy, AI Act posuzují jiné role) ani pro vysoce riziková použití podle AI Act, kde jsou povinnosti přísnější.

## Pravidla a postupy
### Měření kvality na vlastních datech
- Výkon AI se měří a dokládá v podmínkách podobných skutečnému nasazení a měření se dokumentuje [2]. Testy na obecných sadách (benchmarky, zkoušky pro lidi) nezaručují, že systém bude spolehlivý v konkrétní firmě; laboratoř a skutečný provoz se liší, i kvůli citlivosti na znění promptu [1].
- Proto číslu dodavatele nevěříme: měřil na svých datech, ne na našich [1][2]. Testovací sada = skutečné případy z firmy (dotazy zákazníků, e-maily, objednávky), včetně těžkých a okrajových, s předem sepsanou správnou odpovědí [produkt].
- Každý případ se zařadí do jedné ze tří kategorií: **správně**, **chybně** (neškodná chyba, nepřesnost, špatný tón), **nebezpečně chybně** (špatná cena, podmínky, slib, vymyšlená služba, únik údajů, akce bez oprávnění). Rozhoduje počet nebezpečných, ne průměrná přesnost [produkt].
- Podíl z malého vzorku má velkou nejistotu, vždy se uvádí s intervalem. Wilsonův interval nedává nemožné hodnoty (pod 0 %) a u malých vzorků je přesnější než běžný vzorec p ± z·√(p(1−p)/n) [3]. Výpočet: střed = (p + z²/2n) / (1 + z²/n), poloměr = z·√(p(1−p)/n + z²/4n²) / (1 + z²/n), pro 95 % je z = 1,96 [3].
- Orientačně: 50 případů dá interval široký kolem ±10 procentních bodů, 500 případů kolem ±2–3 body (výpočet [produkt]). Na rozhodnutí „spustit, nebo ne“ stačí 50–100 případů, na porovnání dvou podobně dobrých variant ne [produkt].
- Model a výsledky se znovu hodnotí po každé změně (jiný model, nová verze, upravený prompt, nové podklady, nová oblast použití) [1]. Chování systému se sleduje i v provozu [2]. Pravidlo produktu: stejná testovací sada před a po každé změně, výsledek do záznamu [produkt].
- Porovnání s člověkem: stejnou sadu vyřeší i zkušený zaměstnanec. AI se srovnává s jeho výsledkem a cenou, ne se 100 % [produkt].
### Vymýšlení (halucinace) a jak ho omezit
- Vymýšlení (konfabulace) = model sebejistě podá chybný nebo nepravdivý obsah. Je přirozeným důsledkem toho, jak generativní modely fungují (předpovídají další slovo), takže ho nelze úplně odstranit [1]. Riziko vzniká, když lidé sebejisté odpovědi uvěří a podle ní jednají [1].
- Omezení: odpovědi opřít o ověřené podklady (ceník, obchodní podmínky, nabídka služeb) přes vyhledávání v nich (RAG), klíčové údaje ověřovat automaticky, u důležitého obsahu nechat kontrolu člověku a uživatelům říct, že odpovídá AI a v čem se může mýlit [9].
- Firma má sepsat, na jaké dotazy má chatbot odmítnout odpovědět [1]. Pravidlo produktu: co v podkladech není, chatbot nepotvrdí; řekne, že neví, a předá dotaz člověku. Cenu, slevu, termín a výjimku z podmínek nikdy nevymýšlí [produkt].
- Pro nejasné, chybné nebo potenciálně škodlivé výstupy má být jasný postup předání (eskalace) [11].
### Člověk v procesu
- Člověk schvaluje akce s velkým dopadem dřív, než se provedou; oprávnění se má vynucovat v cílovém systému, ne spoléhat na to, že model sám pozná, co smí [8]. AI dostane jen nástroje a přístupy, které úkol opravdu potřebuje, ideálně jen ke čtení [8].
- Kde může výstup modelu mít právní nebo významný dopad na člověka, má do rozhodnutí vstoupit kvalifikovaný člověk a vysoce rizikové výstupy se mají označit k povinné kontrole před akcí [11].
- Pravidlo produktu: bez člověka nikdy peníze (platby, vratky, slevy, ceny), sliby zákazníkům mimo platné podmínky a rozhodnutí o lidech (nábor, hodnocení, ukončení spolupráce) [produkt].
- Slepá důvěra v automat (automation bias): lidé se na automat spoléhají víc, než si zaslouží, a přestávají ho kontrolovat; nadměrná nebo nedostatečná důvěra vede k chybám a pomáhá jí rozumný návrh systému a výcviku [14]. Týká se laiků i odborníků, jednotlivců i týmů a samotný výcvik nebo pokyn ji nezastaví [15]. U generativní AI ji zhoršují sebejisté odpovědi a zesiluje riziko vymýšlení [1].
- Proto „člověk to schválí“ nestačí: schvalovatel musí mít čas, podklad k ověření a odpovědnost; namátkově se kontrolují i schválené případy [produkt]. Role a odpovědnosti při dohledu nad AI mají být písemně dané [2].
- Záznamy: ukládat vstupy, výstupy a volání nástrojů a sledovat neúspěšné pokusy, které mohou znamenat útok [10]. Sledování a omezení počtu akcí škodě nezabrání, ale zmenší ji [8].
### Bezpečnost: OWASP Top 10 pro LLM aplikace
- Aktuální vydaná verze je 2025: LLM01 prompt injection, LLM02 únik citlivých informací, LLM03 dodavatelský řetězec, LLM04 otrávení dat a modelu, LLM05 nesprávné zpracování výstupu, LLM06 nadměrná pravomoc (excessive agency), LLM07 únik systémového promptu, LLM08 slabiny vektorových databází, LLM09 dezinformace, LLM10 neomezená spotřeba [4]. 🟡 Web OWASP v menu odkazuje na verzi 2026, stránka při ověření neexistovala.
- **Prompt injection:** vstup uživatele (přímá) nebo obsah, který model čte (web, soubor, e-mail; nepřímá), změní jeho chování. RAG ani doladění modelu ho úplně neodstraní [5]. Model neumí oddělit data od instrukcí, takže riziko zřejmě nikdy nepůjde plně odstranit; cílem je snížit pravděpodobnost a dopad. Když systém zbytkové riziko nesnese, LLM je špatná volba [10]. Produktům, které slibují prompt injection „zastavit“, nevěřit [10].
- **Únik citlivých dat:** model může vydat osobní údaje, firemní data nebo přístupové údaje. Omezení v systémovém promptu se dají obejít prompt injection, proto data filtrovat na vstupu a přístupy dávat podle nejmenšího oprávnění [6].
- **Nadměrná pravomoc:** škodlivou akci spustí chybný nebo zmanipulovaný výstup modelu. Příčiny: zbytečné funkce, zbytečná oprávnění, zbytečná samostatnost (nikdo neschvaluje akce s velkým dopadem) [8].
- **Nespolehlivý výstup:** s výstupem modelu se zachází jako se vstupem od neznámého uživatele. Neověřený se nesmí poslat do databáze, prohlížeče, e-mailové šablony ani příkazové řádky [7].
### Data v nástrojích a stínová AI
- Poskytovatel může ukládat dotazy a odpovědi kvůli ladění nebo vylepšení modelu a citlivá data se tak dostanou do záznamů nebo trénovacích dat [11]. U nástroje proto zjistit: učí se na datech, jak dlouho je drží, kdo k nim má přístup [11].
- OpenAI: firemní tarify (Business, Enterprise, Edu) a API se na datech zákazníka ve výchozím stavu neučí; API drží vstupy a výstupy až 30 dní kvůli zneužití [12]. Osobní účty (Free, Plus, Pro) mají sdílení pro trénink zapnuté, vypíná se v Settings > Data controls (Improve the model for everyone), a hodnocení odpovědi palcem může poslat konverzaci k tréninku i po vypnutí [12].
- Anthropic: vstupy a výstupy komerčních produktů (Claude for Work, API) se ve výchozím stavu na trénink nepoužívají [13]. Spotřebitelské tarify popisuje jiný článek, neověřeno.
- Stínová AI = zaměstnanci používají vlastní účty a nástroje mimo dohled firmy. Firma má mít sepsaná pravidla používání generativní AI, včetně dodavatelů a externistů [1]. Pravidlo produktu: seznam povolených nástrojů na firemních tarifech, seznam dat, která se do AI nevkládají (osobní údaje zákazníků a lidí, hesla, smlouvy, čísla účtů), a jednoduchá cesta, jak si o nový nástroj říct [produkt].
### Odpovědnost za slib chatbota
- OWASP uvádí jako příklad Air Canada, která prohrála spor kvůli chybné informaci svého chatbota [9]. Firma odpovídá za to, co zákazníkovi řekne její chatbot, stejně jako za text na webu [produkt podle [9][16]].
- 🟡 Moffatt v. Air Canada, 2024 BCCRT 149 (14. 2. 2024): tribunál podle dostupných citací odmítl, že chatbot je samostatná osoba odpovědná za sebe, a přiznal zákazníkovi zhruba 812 CAD [16]. Primární text se nepodařilo otevřít; jde o tribunál pro drobné spory, ne o precedens vyššího soudu.

## Počítaný příklad
Dodavatel chatbota tvrdí přesnost 95 %. Firma zkontrolovala 50 skutečných konverzací: 41 správně, 6 chyb v ceně nebo podmínkách, 3 vymyšlené služby.
- Správně 41/50 = **82 %**, Wilsonův 95% interval **69–90 %** [3]. Horní hranice je pod 95 %, slib dodavatele naše data nepotvrzují (výpočet [produkt]).
- Všech 9 chyb je nebezpečných (cena, podmínky, neexistující služba = slib, za který firma odpovídá): **18 %**, interval **10–31 %**. Samotné vymyšlené služby 3/50 = 6 %, interval 2–16 %.
- Při 1 000 konverzacích měsíčně to znamená zhruba **100–310 rizikových odpovědí** měsíčně (výpočet [produkt]).
- Co z toho plyne: takhle nespouštět. Nejdřív omezit odpovědi na ceník a podmínky (RAG), cenu a podmínky citovat doslova z podkladu, neznámé předat člověku [9]; pak měřit znovu na nové sadě aspoň 100 konverzací. Kritérium pro pilot: 0 vymyšlených služeb a horní hranice intervalu nebezpečných chyb pod dohodnutým limitem [produkt]. Pro jistotu kolem 95 % by bylo potřeba stovky případů (95/100 dá interval 89–98 %).

## Jak to AI a automatizace používá
- U každého návrhu na AI chce vlastní měření: sada skutečných případů, tři kategorie, podíl s Wilsonovým intervalem, porovnání s člověkem [2][3] [produkt]. Bez něj píše „chybí: měření na vzorku z firmy“.
- Ve stanovisku uvádí, co AI smí samo a co schvaluje člověk; peníze, sliby a rozhodnutí o lidech vždy přes člověka [8][11] [produkt].
- U každého nástroje s přístupem k datům nebo akcím projde LLM01, LLM02, LLM05 a LLM06 [4]–[8] a navrhne nejmenší potřebná oprávnění.
- U nástrojů pro zaměstnance ověří tarif a nastavení učení u výrobce [12][13]; právní posouzení osobních údajů předá `cfo-pravo`, sledování zaměstnanců `coo-lide`.
- Nic nenasazuje ani nevypíná, jen doporučuje pilot s Úspěchem a Stopkou.

## Časté chyby
- Převzít číslo přesnosti od dodavatele bez měření na vlastních datech [1][2].
- Uvést podíl z 30–50 případů bez intervalu, nebo spočítat interval běžným vzorcem, který u malých vzorků vychází nepřesně [3].
- Počítat jen „správně / špatně“ a přehlédnout, že pár nebezpečných chyb (cena, slib) váží víc než desítky neškodných [produkt].
- Neměřit znovu po změně modelu nebo promptu [1].
- Myslet si, že RAG nebo dobrý systémový prompt vyřeší vymýšlení a prompt injection [5][6][10].
- Dát agentovi plná oprávnění „pro jistotu“ a spoléhat, že model sám pozná, co nesmí [8].
- Poslat výstup modelu rovnou do systému nebo e-mailu bez kontroly [7].
- Spoléhat na to, že člověk chyby zachytí, bez času, podkladu a namátkové kontroly [14][15].
- Nechat zaměstnance používat osobní účty AI s firemními daty [11][12].
- Tvrdit zákazníkovi, že za odpověď chatbota firma neručí [9][16].

## Zdroje
[1] NIST, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1, červenec 2024 (kap. 2.2 Confabulation, 2.7 Human-AI Configuration, A.1 Limitations of Current Pre-deployment Test Approaches, akce MP-4.1-008, GV-3.2-003, GV-6.1-010), https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, staženo 2026-12-17
[2] NIST, Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, 2023, jádro (MEASURE 2.3, 2.4, 2.5, GOVERN 3.2), https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, staženo 2026-12-17
[3] NIST/SEMATECH, e-Handbook of Statistical Methods, 7.2.4.1 Confidence intervals (Wilsonův interval pro podíl), https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm, staženo 2026-12-17
[4] OWASP Gen AI Security Project, OWASP Top 10 for LLM Applications 2025 (přehled), https://genai.owasp.org/llm-top-10/, staženo 2026-12-17
[5] OWASP Gen AI Security Project, LLM01:2025 Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/, staženo 2026-12-17
[6] OWASP Gen AI Security Project, LLM02:2025 Sensitive Information Disclosure, https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/, staženo 2026-12-17
[7] OWASP Gen AI Security Project, LLM05:2025 Improper Output Handling, https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/, staženo 2026-12-17
[8] OWASP Gen AI Security Project, LLM06:2025 Excessive Agency, https://genai.owasp.org/llmrisk/llm062025-excessive-agency/, staženo 2026-12-17
[9] OWASP Gen AI Security Project, LLM09:2025 Misinformation, https://genai.owasp.org/llmrisk/llm092025-misinformation/, staženo 2026-12-17
[10] NCSC (UK National Cyber Security Centre), Prompt injection is not SQL injection (it may be worse), blog, prosinec 2025, https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection, staženo 2026-12-17
[11] I. Barbera pro EDPB (Support Pool of Experts), AI Privacy Risks & Mitigations: Large Language Models (LLMs), duben 2025, s. 30–31 a tabulka opatření k lidskému dohledu, https://www.edpb.europa.eu/system/files/2025-04/ai-privacy-risks-and-mitigations-in-llms.pdf, staženo 2026-12-17 (není oficiální stanovisko EDPB)
[12] OpenAI, Enterprise privacy at OpenAI (aktualizace 8. 1. 2026), https://openai.com/enterprise-privacy/ a Data Controls FAQ, https://help.openai.com/en/articles/7730893-data-controls-faq, staženo 2026-12-17
[13] Anthropic, Is my data used for model training? (Privacy Center, 18. 8. 2026), https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training, staženo 2026-12-17
[14] R. Parasuraman, V. Riley, Humans and Automation: Use, Misuse, Disuse, Abuse, Human Factors 39(2): 230–253, 1997, abstrakt https://doi.org/10.1518/001872097778543886 (přes Crossref), staženo 2026-12-17
[15] R. Parasuraman, D. H. Manzey, Complacency and Bias in Human Use of Automation: An Attentional Integration, Human Factors 52(3), 2010, abstrakt https://doi.org/10.1177/0018720810376055 (přes Crossref), staženo 2026-12-17
[16] 🟡 Civil Resolution Tribunal (Britská Kolumbie), Moffatt v. Air Canada, 2024 BCCRT 149, 14. 2. 2024, https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do, 2026-12-17 nepodařilo otevřít (403, také CanLII); údaje z výsledků vyhledávání a z [9]
