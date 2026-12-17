# Bezpečné a postupné zavádění
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[7]
Kontext: platí pro připojování dat a spouštění AI rolí v malé firmě. Neplatí pro firmy v regulovaných oborech (zdravotnictví, finance), kde jsou navíc oborové povinnosti, a nenahrazuje právní posouzení (GDPR, AI Act).

## Pravidla a postupy
- Nejmenší nutné oprávnění: jen přístupy nutné pro daný úkol, a to i pro procesy jednající za uživatele. Na to vznikají samostatné role a účty [1].
- Tajné údaje (hesla, API klíče, tokeny) nepatří do kódu, konfigurace ani e-mailu a SMS. Patří do správce tajemství s auditem a rotací [2].
- Co nejméně lidí s přímým přístupem k tajným údajům, předání automaticky [2].
- Při podezření na únik: zneplatnit, vyměnit, odstranit a projít záznamy přístupů [2].
- Začni nejjednodušším řešením a složitost nebo autonomii přidávej, jen když prokazatelně zlepší výsledek [3].
- Autonomie znamená vyšší náklady a riziko, že se chyby nasčítají. Proto kontrolní body u člověka, limity (např. max. počet kroků) a testy v izolovaném prostředí [3].
- Role a odpovědnosti v dohledu člověka nad AI mají být sepsané a procesy dohledu definované, ověřené a zdokumentované [4] (GOVERN 3.2, MAP 3.5).
- Míra opatření odpovídá tomu, jaké riziko je firma ochotná nést [4] (GOVERN 1.3).
- Kontrolní seznam na pevných zastávkách funguje: 19 bodů WHO ve třech okamžicích (před anestezií, před řezem, před odchodem ze sálu) [5]. V 8 nemocnicích klesla úmrtnost z **1,5 %** na **0,8 %** a komplikace z **11,0 %** na **7,0 %** (3 733 vs. 3 955 pacientů) [6]. Šlo o srovnání před a po, ne o randomizovanou studii [6].
- Seznam upravit na místní podmínky je žádoucí [5].
- Nejdřív zkoušet nápady na prototypech a nejrizikovější předpoklady (alfa), pak ostrý provoz s omezenou skupinou (soukromá beta), a teprve po vyhodnocení pro všechny [7]. Starý způsob nech běžet, dokud nový není ostrý [7].

## Jak to Antikonzultant používá
- **Data jen pro čtení, po jednom zdroji** [1]: pro každý systém samostatný účet nebo klíč s nejužším rozsahem, ověřený testovacím dotazem. Zápis se nezapíná při nastavení vůbec (volba produktu).
- **Žádné heslo v chatu ani v dokumentu** [2]: majitel vloží přístup sám do správce tajemství nebo přes OAuth. Když heslo do chatu přesto napíše, Antikonzultant ho nepoužije a doporučí ho vyměnit [2].
- **Režim „učení“ pro každý typ rozhodnutí** [3][4]: role navrhuje, majitel rozhoduje. Autonomii pro daný typ zvedá až po sérii správných návrhů (práh je volba produktu) a jen do limitu peněz pro Chief of Staff.
- **Kdo dohlíží, je napsané** [4]: v kartě firmy je u každé role, co smí sama, co navrhuje a kdo schvaluje.
- **Kousek po kousku se zkouškou** [7]: každé připojení (zdroj dat, porada, akce z katalogu) má zkušební běh na skutečných datech, než se zapne naostro. Tvrdé číslo z běhu se porovná s tím, co zná majitel.
- **Go live jen přes checklist** [5][6]: pevné zastávky (po připojení dat, před první poradou, před zapnutím proaktivity) a body, které musí projít: testovací dotaz, metriky s pásmy, hranice velkého rozhodnutí, limit peněz, zkouškové otázky splněné. Co neprojde, jde do backlogu.
- **Cesta zpět** [7]: dosavadní způsob řízení (Excel, porady) běží souběžně, dokud board neprojde prvním měsícem.

## Časté chyby
- Dát „pro jistotu“ administrátorský přístup nebo zápis místo čtení [1].
- Nechat si poslat heslo do chatu nebo ho uložit do karty firmy [2].
- Zapnout plnou autonomii hned, protože „model je chytrý“ [3].
- Checklist jako formalita na konci místo pevných zastávek během zavádění [5].
- Spustit všechno naráz bez zkušebního běhu a bez možnosti návratu [7].
- Tvrdit, že checklist „zaručuje“ výsledek: studie [6] ukazuje souvislost, ne důkaz příčiny.

## Zdroje
[1] Security and Privacy Controls for Information Systems and Organizations, SP 800-53 Rev. 5, kontrola AC-6 Least Privilege, NIST Joint Task Force, 2020 (katalog OSCAL verze 5.2.0), https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final (text AC-6 z https://github.com/usnistgov/oscal-content), staženo 2026-12-16
[2] Secrets Management Cheat Sheet, OWASP Cheat Sheet Series, bez data, https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, staženo 2026-12-16 (výslovně zmiňuje e-mail a SMS; chat a dokumenty jsou naše analogie)
[3] Building effective agents, Erik Schluntz a Barry Zhang, Anthropic, 2024, https://www.anthropic.com/engineering/building-effective-agents, staženo 2026-12-16
[4] Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1, NIST, 2023, https://airc.nist.gov/airmf-resources/airmf/5-sec-core/, staženo 2026-12-16
[5] WHO Surgical Safety Checklist (Tool and resources), Světová zdravotnická organizace, 2009, https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery/tool-and-resources, staženo 2026-12-16
[6] A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population, Haynes AB, Weiser TG, Berry WR, Lipsitz SR, … Gawande AA, NEJM 360(5):491–499, 2009, https://doi.org/10.1056/NEJMsa0810119, staženo 2026-12-16 (ověřeno přes Crossref a abstrakt PubMed)
[7] How the alpha phase works a How the beta phase works, GOV.UK Service Manual (Government Digital Service), bez data, https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works a https://www.gov.uk/service-manual/agile-delivery/how-the-beta-phase-works, staženo 2026-12-16
