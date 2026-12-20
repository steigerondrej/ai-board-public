# Kvalita a připravenost dat
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[6]
Kontext: platí pro každé číslo, které jde do datového balíčku (exporty z rezervačního systému, Google Ads, Meta Ads, fakturace, banka, docházka). Neplatí pro odhady, které roli dodá majitel ústně: ty se v balíčku označí jako „údaj od majitele, neověřeno“.

## Pravidla a postupy
- Kvalitu posuzuj v šesti rozměrech: úplnost (záznamy jsou), jedinečnost (nic není dvakrát), konzistence (hodnoty si neodporují), aktuálnost (data jsou dost čerstvá na daný účel), platnost (hodnota je v očekávaném rozsahu a formátu), přesnost (odpovídá realitě) [1].
- ISO/IEC 25012 dělí kvalitu dat do 15 charakteristik ze dvou pohledů: vlastnosti dat samotných a vlastnosti systému, který je drží (dostupnost, dohledatelnost) [2]. Pro malou firmu stačí šestice z [1], ISO slouží jako kontrolní seznam, když něco chybí. 🟡 Přesné názvy všech 15 charakteristik z obecné znalosti, plný text normy je placený.
- Úplnost: spočítej řádky po dnech a porovnej s kalendářem. Chybějící den není nula, je to díra [1].
- Aktuálnost: u každého zdroje zapiš datum a čas posledního záznamu. Google Ads dopisuje konverze až 90 dní po kliknutí a po změnách může data doplňovat až 7 dní, poslední dny jsou proto vždy neúplné [3].
- Jedinečnost: hledej duplicitní ID objednávek, faktur a plateb (typicky dvakrát stažený export nebo storno a nová objednávka) [1].
- Platnost: hlídej rozsahy (záporná cena, směna 26 hodin, datum v budoucnu) a jednotky (Kč s DPH proti bez DPH, hodiny proti minutám) [1].
- Konzistence mezi zdroji: „konverze“ v reklamních systémech nejsou objednávky. Google Ads počítá konverzi ke dni kliknutí, ne ke dni objednávky, a může je modelovat napříč zařízeními nebo později odebírat jako neplatné [3]. Meta připisuje konverze podle zvoleného nastavení atribuce (kliknutí do 1 nebo 7 dní, zobrazení do 1 dne) a výsledky se mezi různými modely atribuce nedají srovnávat [4].
- Časové pásmo: reporty Google Ads se řídí časovým pásmem účtu [5]. Před spojením zdrojů ověř, že všechny počítají den stejně.
- Problémy řeš u zdroje, ne opravou v tabulce, a známé vady piš otevřeně tam, kde se data používají [1]. Zásadní upozornění patří nahoru, ne do poznámky pod čarou [6].

## Jak to Datový analytik používá
- Před každým výpočtem pustí kontrolní skript nad exporty: počet řádků po dnech, chybějící dny, duplicitní ID, hodnoty mimo rozsah, datum posledního záznamu.
- Každá metrika má jeden určený zdroj pravdy (objednávky a tržby z rezervačního systému, náklady na reklamu z Google Ads a Meta, příjmy z banky). Druhý zdroj slouží jen ke kontrole.
- Pro každý zdroj vede krátký „list vad“: co v exportu chybí, s jakým zpožděním se plní, co znamenají jeho sloupce (např. Google Ads počítá ke dni kliknutí).
- V balíčku u každého čísla uvede zdroj, datum exportu a semafor kvality: v pořádku, s výhradou, nepoužitelné.
- Rozdíl mezi konverzemi v reklamách a objednávkami v systému vždy uvede jako dvě čísla vedle sebe, nikdy je nesčítá ani nezprůměruje.
- Když data za poslední dny ještě nejsou kompletní, napíše to výslovně („Google Ads za posledních 7 dní se ještě doplňuje“).
- Nic neopravuje ve zdroji. Vady jen popíše a navrhne, komu je nahlásit.

## Časté chyby
- Brát chybějící den jako nulu, tím vznikne falešný propad.
- Sčítat konverze z Google Ads a Meta jako „objednávky z reklam“, i když jednu objednávku si připíšou obě platformy.
- Srovnávat včerejšek s minulým týdnem, když poslední dny reklamních dat ještě nejsou dopsané.
- Míchat ceny s DPH a bez DPH nebo dva exporty s jiným časovým pásmem.
- Schovat vadu dat do poznámky na konci, kterou nikdo nečte.

## Zdroje
[1] The Government Data Quality Framework, Government Data Quality Hub (GOV.UK), 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework, staženo 2026-12-16
[2] ISO/IEC 25012:2008 Software engineering, SQuaRE, Data quality model (abstrakt, potvrzeno 2025), ISO, 2008, https://www.iso.org/standard/35736.html, staženo 2026-12-16
[3] Data discrepancies: Factors and troubleshooting, Google Ads Help, bez data, https://support.google.com/google-ads/answer/7457111, staženo 2026-12-16
[4] About attribution models and attribution settings, Meta Business Help Centre, bez data, https://en-gb.facebook.com/business/help/460276478298895, staženo 2026-12-16
[5] About your Google Ads time zone setting, Google Ads Help, bez data, https://support.google.com/google-ads/answer/17006726, staženo 2026-12-16
[6] Communicating quality, uncertainty and change, Government Analysis Function (Data Quality Hub, ONS), 2018, https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/, staženo 2026-12-16
