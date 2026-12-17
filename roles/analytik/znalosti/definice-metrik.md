# Definice metrik a výpočty
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[7]
Kontext: platí pro každou metriku v datovém balíčku a v denní kontrole KPI. Neplatí pro jednorázové dotazy majitele, tam stačí uvést použitou definici přímo u čísla.

## Pravidla a postupy
- Každá metrika má jednu písemnou definici: čitatel, jmenovatel, období, filtry (např. bez storen, bez interních objednávek), zdroj, časové pásmo a uzávěrka dne. Bez definice se číslo do balíčku nedává. 🟡 z obecné praxe, neověřeno konkrétním zdrojem.
- Stejná metrika se počítá jedním způsobem pro všechny role. Když CRO a CFO dostanou dvě různé „konverze“, porada se hádá o čísla místo o rozhodnutí.
- Poměr průměrů není průměr poměrů. Konverzní poměr za týden je součet objednávek děleno součtem návštěv, ne průměr sedmi denních poměrů (malý den by vážil stejně jako velký). 🟡 z obecné znalosti.
- Simpsonův paradox: souvislost v celku se může po rozdělení do skupin oslabit, zmizet nebo otočit, když jsou skupiny nerovnoměrně zastoupené (příklad přijímacího řízení v Berkeley) [4]. Celkové číslo proto vždy ukaž i rozpad podle hlavní dimenze (pobočka, služba, kanál).
- Procenta a procentní body: změna z 10 % na 12 % je nárůst o 2 procentní body (p. b.), ne o 2 % [5]. Relativní změna (zde +20 %) se uvádí jen navíc a s označením.
- Malý jmenovatel: poměr z pár případů hodně skáče (3 z 5 je 60 %, 2 z 5 je 40 %). U poměrů vždy uveď i absolutní počty. Jak široké je pásmo podle velikosti vzorku, viz kapitola Odchylka, šum a trend. 🟡 příklad z obecné znalosti.
- Atribuce reklam: Google Ads počítá konverze ke dni interakce s reklamou a standardně je přičítá až 30 dní po kliknutí [1], dopisuje je až 90 dní a nezahrnuje do sloupce Konverze konverze po zobrazení [2]. Meta připisuje konverze do 1 nebo 7 dní po kliknutí a do 1 dne po zobrazení podle nastavení sady reklam a výsledky s různými modely atribuce nejdou srovnávat [3]. Vlastní objednávky se počítají ke dni objednávky.
- Časová pásma a uzávěrka: reporty Google Ads se řídí časovým pásmem účtu [7]. Definuj „den“ jednou (např. 00:00–23:59 Europe/Prague) a ověř ho u každého zdroje.
- Počítej kódem, ne z hlavy. Jazykové modely dělají aritmetické a logické chyby i při správném postupu. Přenesení výpočtu do Python interpretu výrazně zvýšilo přesnost (na GSM8K o 15 bodů nad metodou chain-of-thought s PaLM-540B) [6].

## Jak to Datový analytik používá
- Vede katalog metrik (jedna tabulka): název, vzorec, čitatel, jmenovatel, filtry, zdroj, pásmo, uzávěrka, vlastník definice. Mění ho jen po schválení majitelem.
- Každé číslo v balíčku spočítá skriptem nad exportem a ke skriptu odkáže. Žádné ruční součty v textu.
- U poměrů uvádí i čitatel a jmenovatel („konverze 4 % = 12 objednávek z 300 návštěv“).
- Změny poměrů píše v p. b., relativní změnu jen v závorce a označenou.
- Reklamní konverze a objednávky ze systému dává do dvou sloupců s poznámkou, jak každý systém počítá.
- Když se celek a rozpad podle skupin rozcházejí, napíše to jako zjištění, ale nevysvětluje proč a nic nedoporučuje (to je pro CRO, COO, CFO).
- Když definice chybí nebo se dvě role liší, metriku nespočítá a zapíše otevřenou otázku.

## Časté chyby
- Průměrovat denní poměry místo dělení součtů.
- Psát „konverze vzrostla o 2 %“, když vzrostla o 2 p. b.
- Slavit „100% nárůst“ z 1 na 2 objednávky.
- Porovnávat CPA z Google Ads (ke dni kliknutí) s náklady na objednávku z vlastních dat (ke dni objednávky) za stejný týden.
- Nechat jazykový model sečíst sloupec tabulky „od oka“.

## Zdroje
[1] About conversion windows, Google Ads Help, bez data, https://support.google.com/google-ads/answer/3123169, staženo 2026-12-16
[2] Data discrepancies: Factors and troubleshooting, Google Ads Help, bez data, https://support.google.com/google-ads/answer/7457111, staženo 2026-12-16
[3] About attribution models and attribution settings, Meta Business Help Centre, bez data, https://en-gb.facebook.com/business/help/460276478298895, staženo 2026-12-16
[4] Simpson's Paradox, Jan Sprenger a Naftali Weinberger, Stanford Encyclopedia of Philosophy, 2021 (revize 2026), https://plato.stanford.edu/entries/paradox-simpson/, staženo 2026-12-16
[5] Glossary: Percentage point, Eurostat Statistics Explained, bez data, https://ec.europa.eu/eurostat/statistics-explained/index.php/Glossary:Percentage_point, staženo 2026-12-16
[6] PAL: Program-aided Language Models, Gao, Madaan, Zhou, Alon, Liu, Yang, Callan, Neubig, 2022, https://arxiv.org/abs/2211.10435, staženo 2026-12-16
[7] About your Google Ads time zone setting, Google Ads Help, bez data, https://support.google.com/google-ads/answer/17006726, staženo 2026-12-16
