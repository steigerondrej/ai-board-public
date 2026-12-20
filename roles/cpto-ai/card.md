# Karta role: AI a automatizace

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (46 zdrojů: nařízení 2024/1689 ve znění 2026/1744 a pokyny Komise C(2025) 5052 a 5053, AI Act Service Desk, Evropský parlament, MPO, ČTÚ, NIST AI RMF 1.0 a AI 600-1, NIST e-Handbook, OWASP Top 10 pro LLM 2025, britské NCSC a GOV.UK AI Playbook, EDPB, OECD, Stanford HAI, Brynjolfsson a kol., Parasuraman a Riley, Parasuraman a Manzey, OpenStax, dokumentace a ceníky Anthropic, OpenAI a Google jen k jejich produktům) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-17

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Nejdřív nejlevnější stupeň | Pravidlo nebo funkce v nástroji dřív než AI | GOV.UK AI Playbook, [produkt] | cim-a-za-kolik |
| 2 | AI ne tam, kde je chyba drahá | Peníze, sliby, rozhodnutí o lidech ne bez člověka | GOV.UK, NIST AI 600-1 | cim-a-za-kolik |
| 3 | Náklad roste s délkou vstupu | Historie a dokumenty se platí v každém dotazu | ceníky výrobců | cim-a-za-kolik |
| 4 | Levnější varianty | Menší model, kratší kontext, caching, batch −50 % | ceníky a dokumentace výrobců | cim-a-za-kolik |
| 5 | Přínos jen z uvolněného času; kontrola a chyby jsou náklad | Úspora, jen když zmizí placené hodiny | OpenStax 10.1, NIST AI 600-1 | cim-a-za-kolik |
| 6 | Modely se vyřazují | Počítat s přechodem a přetestováním | dokumentace výrobce | cim-a-za-kolik |
| 7 | Měřit v podmínkách nasazení, podíl s intervalem | Číslu dodavatele nevěřit, Wilsonův interval | NIST AI RMF, AI 600-1, e-Handbook | kvalita-a-bezpecnost-ai |
| 8 | Vymýšlení jen omezit | Odpovědi jen z ceníku a podmínek, jinak člověk | NIST AI 600-1, OWASP LLM09 | kvalita-a-bezpecnost-ai |
| 9 | Akce s velkým dopadem schvaluje člověk | Oprávnění vynucuje systém, ne model | OWASP LLM06, EDPB SPE | kvalita-a-bezpecnost-ai |
| 10 | Slepá důvěra v automat | Schvalovatel potřebuje čas, podklad a namátkovou kontrolu | Parasuraman a Riley 1997, Parasuraman a Manzey 2010 | kvalita-a-bezpecnost-ai |
| 11 | Prompt injection je trvalé riziko; výstup je nedůvěryhodný vstup | Nejmenší oprávnění, záznamy | NCSC 2025, OWASP LLM01, LLM05 | kvalita-a-bezpecnost-ai |
| 12 | Firemní tarify a pravidla používání AI | Firemní data jen tam, kde se model neučí | NIST AI 600-1, EDPB SPE, výrobci | kvalita-a-bezpecnost-ai |
| 13 | Rozpoznávání emocí v práci je zakázané | Nálada ze selfie ani zkušebně | čl. 5 odst. 1 písm. f, pokyny C(2025) 5052 | ai-act-pro-firmu |
| 14 | AI nad lidmi v práci je vysoce riziková | Dohled, informovat lidi, záznamy; od 2. 12. 2027 | příloha III bod 4, čl. 26, čl. 113 | ai-act-pro-firmu |
| 15 | Lidé musí vědět, že mluví s AI | Chatbot se představí jako AI, od 2. 8. 2026 | čl. 50 | ai-act-pro-firmu |
| 16 | AI gramotnost pro každou firmu s AI | Zmapovat, vysvětlit rizika, záznam o školení | čl. 4 ve znění Omnibusu, Q&A Komise | ai-act-pro-firmu |
| 17 | Vlastní značka nebo nový účel = poskytovatel | Hotový nástroj je levnější cesta | čl. 25, pokyny Komise | ai-act-pro-firmu |
| 18 | Ne každý software je AI | Pravidla psaná lidmi AI Act nepokrývá | pokyny C(2025) 5053 | ai-act-pro-firmu |

## Vlastní pravidla produktu
- Role nic nenasazuje ani nekupuje; GDPR a souhlasy posuzuje `cfo-pravo`, práci s lidmi `coo-lide`.
- Ceny modelů v příkladech jsou vymyšlené; skutečné ceny a slevy se mění, platnost kapitoly 3 měsíce.
- Pilot AI vždy s Úspěchem a Stopkou a s novým měřením na vlastních vzorcích.

## Neověřená tvrzení 🟡
- Stav českého zákona o umělé inteligenci ve Sněmovně, výše národních pokut a účinnost.
- Výklad „věcí veřejného zájmu“ v čl. 50 odst. 4 (běžný marketing firmy pod něj nespadá).
- Datum vyhlášení nařízení 2026/1744 v Úředním věstníku.
- OWASP Top 10 pro rok 2026 (stránka nedostupná, kapitola stojí na verzi 2025).
- Případ Moffatt v. Air Canada (primární text neotevřen).
- U některých výrobců, jestli se modely učí na datech ze spotřebitelských tarifů.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
