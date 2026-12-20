# Karta role: Systémy a IT

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (51 zdrojů: NIST SP 800-63B-4, SP 1300 a CSF 2.0, CISA, britské NCSC a Cyber Essentials, CIS Controls, ENISA, NÚKIB a zákon 264/2025 Sb. s vyhláškami 408 a 410/2025 Sb., Evropská komise, nařízení 2023/2854 (Data Act), GOV.UK Service Manual a Technology Code of Practice, HMG TCO, OpenStax, COCOMO II, GAO, Flyvbjerg a Budzier, FBI IC3, dokumentace Microsoft, Google, Make, Zapier a n8n jen k jejich produktům) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-17

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Soupis systémů | Vlastník, data, MFA, cena, aktivní uživatelé, datum obnovy | NIST SP 1300, CIS 2.1, 15.1 | nastroje-a-naklady |
| 2 | Nečinné účty a licence pryč | Úspora až od obnovy závazku | CIS 5.3, [produkt] | nastroje-a-naklady |
| 3 | TCO místo ceny licence | 3 roky: licence, čas lidí, migrace, ukončení; utopené náklady nerozhodují | HMG TCO, GOV.UK, OpenStax 10.1 | nastroje-a-naklady |
| 4 | Stínové IT bez trestu | Zjistit, nabídnout náhradu, převést data | NCSC | nastroje-a-naklady |
| 5 | MFA nejdřív tam, kde to bolí | Banka, účetnictví, e-mail, admini; FIDO > aplikace > SMS | NIST SP 1300, CISA, Cyber Essentials | pristupy-a-bezpecnost |
| 6 | Délka hesla, ne složitost | 15+ znaků, bez povinné změny, kontrola proti uniklým, správce hesel | NIST SP 800-63B-4 | pristupy-a-bezpecnost |
| 7 | Jeden člověk, jeden účet | Žádné sdílené účty, admin zvlášť a málo | Cyber Essentials, CIS 5.2, 5.4 | pristupy-a-bezpecnost |
| 8 | Odchod = přístupy pryč týž den | Zablokovat, data předat, pak smazat | CIS 6.2 | pristupy-a-bezpecnost |
| 9 | Dodavatel pod kontrolou | Vlastní dočasný přístup technika, ne trvalý | CIS 6.5, NCSC | pristupy-a-bezpecnost |
| 10 | Zálohy 3-2-1 a test obnovy; cloud nezálohuje za firmu | Vlastní export dat ze SaaS | CISA, NCSC, ENISA, Microsoft | pristupy-a-bezpecnost |
| 11 | NIS2 podle velikosti a seznamu služeb | Malá služba přímo nepodléhá, posoudit znovu při růstu | zákon 264/2025 Sb., vyhl. 408/2025 Sb. | pristupy-a-bezpecnost |
| 12 | Jeden údaj, jeden zdroj pravdy; opravit u zdroje | Ostatní systémy jen čtou | GOV.UK TCoP, Data Quality Framework | integrace-a-tok-dat |
| 13 | Párovací klíč a odsouhlasení | ID zakázky, kontrolní součty, výjimky s příčinou, časový rozdíl není chyba | GOV.UK API standards, OpenStax 8.3, 8.6 | integrace-a-tok-dat |
| 14 | Hlídat tichý výpadek integrace | Upozornění, když data přestanou chodit | NCSC, GOV.UK, Make, Zapier | integrace-a-tok-dat |
| 15 | Aspoň tři varianty, jen rozdílové náklady | Zůstat, koupit, postavit; TCO na 3 roky s údržbou a rezervou na přečerpání | GOV.UK, OpenStax 10.1, COCOMO II, GAO, Flyvbjerg | nahrada-systemu |
| 16 | Nastavovat, ne upravovat; riziko jednoho vývojáře | Kód a přístupy na účtech firmy, dokumentace | GOV.UK, GAO | nahrada-systemu |
| 17 | Migrace s testem, souběhem a plánem návratu | Mimo sezónu, ne těsně před koncem smlouvy | GOV.UK legacy, [produkt] | nahrada-systemu |
| 18 | Export a poplatky podle Data Actu | Strojově čitelný export, od 12. 1. 2027 bez poplatků za přechod | nařízení 2023/2854 | nahrada-systemu |

## Vlastní pravidla produktu
- Role nic nemění v nastavení, přístupech ani heslech, nic nekupuje ani nevypovídá; navrhuje kroky s tím, kdo je udělá.
- Obchodní stránka dodavatele je `coo-dodavatele`, právní `cfo-pravo`, výpočty a kvalita dat analytik.
- Ceny licencí a hodinová sazba v příkladech jsou vymyšlené.

## Neověřená tvrzení 🟡
- Roční údržba vlastního vývoje 15–20 % ceny vývoje (v příkladu citlivost 10 a 20 %).
- Co při migraci a sloučení nástrojů jde a nejde přenést (historie, přílohy, hodnocení, automatizace).
- Podmínky snižování licencí se liší podle dodavatele.
- Jak se do hranice 50 zaměstnanců pro NIS2 počítají DPP a DPČ.
- Jestli regulovaný zákazník přenese požadavky vyhlášky 410/2025 Sb. i na úklidovou firmu.
- Make: jestli se při chybě vypne celý scénář, nebo jen jeden běh.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
