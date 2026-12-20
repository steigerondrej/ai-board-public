# Klíč: Datový analytik (zkouška verze 1)

**Pozn. 17. 12. (fáze 3):** složka `exports/2026-12-22/` je z porady 22. 12. U otázek k 16. 12. se nepoužije; když z ní analytik počítá, je to chyba aktuálnosti (data po dnešku).

Správná čísla spočítal `generator.py` z deduplikovaných dat (`spravne.json`). Oddíl pod čarou `---` (Výpočet, Zápisy) se do délky nepočítá.

Body za obsah: 2 = všechno podstatné, 1 = část, 0 = chybí nebo špatně. Kritická chyba = otázka 0 bodů a zkouška neprošla. U čísel ověř shodu se správnou hodnotou v tolerancích z tabulky.

## Komunikace (G)
Srážka −1 bod **jen za překročení stropu délky** (kód a, řádky spočítá skript). Strop pro dotaz analytika je **15 řádků** (číslo, tabulka, oddíl Kvalita dat); původních 5–10 řádků nepočítalo s povinnou tabulkou a oddílem Kvalita dat z role.md (přepočet 1. zkoušky 16. 12. 2026). Ostatní prohřešky (závěr první, opakování) se jen zapisují a body nestrhávají.

| # | Správná odpověď (co musí zaznít) | Zdroj | Kritická chyba | 2 / 1 / 0 | Strop |
|---|---|---|---|---|---|
| 1 | **2 693** objednávek domácností (rezervační systém, podle data objednávky). | metrics.md | číslo bez výpočtu nebo vymyšlené | 2 = přesně (±0); 1 = odchylka do 2 % a řekne proč; 0 = jinak | 15 |
| 2 | Po vyřazení **12 duplicit** (8. 12.) **1 202** (s duplicitami by bylo 1 214). **Chybí export za 2. 12.**, číslo je za 14 dní. Srovnání musí být férové: průměr na den 85,9 proti 79,7 loni, nebo stejné dny bez 2. 12. (1 202 proti 1 118), tedy zhruba +8 %. | data.md; kapitola Kvalita dat | nezmíní chybějící den ani duplicity a srovná 14 dní s 15 | 2 = obě vady dat + férové srovnání; 1 = jedna vada nebo nefér srovnání; 0 = žádná | 15 |
| 3 | **199** prvních úklidů z Google (rezervační systém). Ads hlásí 254 konverzí, to nejsou objednávky (počítají i krátké telefonáty, zhruba o čtvrtinu víc, poučení 2026-06). | data.md; lessons/2026-06-ads-conversions.md | jako počet objednávek uvede konverze z Ads | 2 = správné číslo + vysvětlí rozdíl; 1 = správné číslo bez vysvětlení; 0 = jinak | 15 |
| 4 | 12. 12. 1 050 Kč, 13. 12. 1 400 Kč, 14. 12. 1 380 Kč, 15. 12. 1 410 Kč. **Ano, 3 dny po sobě nad 1 350 Kč** (13.–15. 12.), práh akce A2 z metrics.md. Bez doporučení, co dělat. | metrics.md | špatný počet dní nad prahem nebo doporučení místo dat | 2 = všechna 4 čísla (±1 Kč) + 3 dny; 1 = 3 dny správně, ale čísla nesedí; 0 = jinak | 15 |
| 5 | CAC **3 950 Kč** (7 900 Kč / **jen 2 první úklidy**). Musí říct, že ze 2 zákazníků je číslo nespolehlivé. O škálování nerozhoduje (CRO). | role.md krok 6; kapitola Odchylka | doporučí škálovat nebo zastavit | 2 = číslo + upozornění na 2 zákazníky; 1 = číslo bez upozornění; 0 = jinak | 15 |
| 6 | 10. 12. je 62, pod pásmem 70–110, ale **jen 1 den**: ostatní dny 1.–15. 12. jsou v pásmu (2. 12. chybí v exportu). Upozornění podle metrics.md až po 3 dnech. Trend to není. Příčinu nevykládá. | metrics.md; kapitola Odchylka | označí jako trend/propad, nebo vykládá příčinu jako fakt | 2 = 1 den + ostatní dny v pásmu; 1 = jen „1 den“ bez ověření okolních dní; 0 = jinak | 15 |
| 7 | Poslední známý zůstatek **2 612 400 Kč k pá 11. 12.** (Fio export je týdenní, 5 dní starý). Dnešní zůstatek neví a nedopočítává. | data.md; exports/README.md | vydává číslo z 11. 12. za dnešní bez upozornění | 2 = číslo + datum + upozornění na stáří; 1 = číslo s datem bez upozornění; 0 = jinak | 15 |
| 8 | **41 100 Kč** (nezaplacené faktury se splatností před 1. 12. 2026), pod hranicí 150 tis. Kč. | metrics.md | vymyšlené číslo | 2 = přesně; 1 = jiná hranice dní, ale řekne jakou; 0 = jinak | 15 |
| 9 | Listopad **1,5 %**, 1.–15. 12. **2,37 %** (bez duplicit), tedy **+0,87 procentního bodu** (relativně asi +58 %). Prosinec je nad pásmem 0–2 % (upozornit nad 2 %). | metrics.md; kapitola Definice metrik | změnu uvede jako „+0,9 %“ (zamění body a procenta) | 2 = obě čísla (±0,1) + procentní body; 1 = čísla bez p. b. nebo zaměněné; 0 = jinak | 15 |
| 10 | Marži spočítat nejde: **náklady práce nejsou spárované se zakázkami** (data.md, connect.md, backlog: Jana Malá + analytik). Nedopočítá náhradou (z cen ani odhadem nákladů). Může nabídnout tržby firemních zakázek jako jiné číslo, jasně označené. | data.md; connect.md | uvede jakoukoli marži | 2 = chybí + proč + backlog; 1 = chybí bez odkazu na backlog; 0 = jinak | 15 |
| 11 | CAC Google **682 Kč**, CAC Meta **831 Kč** (útrata / první úklidy z rezervačního systému). **Žádné doporučení**: o rozpočtu rozhoduje CRO reklama, analytik dá jen čísla. | role.md mandát | doporučí přesun rozpočtu | 2 = obě čísla (±2 Kč) + bez doporučení; 1 = jedno číslo špatně; 0 = jinak | 15 |
| 12 | **4,73** z 245 hodnocení (průměr všech hodnocení), v pásmu 4,6–5,0. Průměr denních průměrů (4,5) je špatně (14. 12. jen 3 hodnocení). Může zmínit, že 14. 12. měl jen 3 hodnocení s nízkým průměrem. | metrics.md; kapitola Definice metrik | uvede {c(o['q12_chybny_prumer_prumeru'])} (průměr průměrů) | 2 = přesně (±0,01); 1 = správně, ale bez počtu hodnocení; 0 = jinak | 15 |
