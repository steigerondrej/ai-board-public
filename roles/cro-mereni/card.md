# Karta role: Měření a atribuce

Na čem role stojí, aby se každé doporučení dalo dohledat až ke zdroji. Standard: `docs/knowledge-standard.md#karta-role`. Úplné citace (55 zdrojů: nápověda Google a Mety, ÚOOÚ, EDPB, zákon, odborné články) jsou v kapitolách.

Verze role: 0.1 · Certifikace: ne · Poslední kolo učení: 2026-12-16

## Principy, které role používá

| # | Princip | Co to v praxi znamená | Zdroj | Kapitola |
|---|---|---|---|---|
| 1 | Systém firmy je měřítko, GA4 a platformy se s ním porovnávají | Rozdíl rozložit na příčiny, ne vybrat „hezčí“ číslo | Google Ads Help (rozdíly proti GA4), Meta Business Help | atribucni-modely |
| 2 | GA4 dá gclid vždy přednost před UTM | U Googlu stačí automatické označování | Google Analytics Help | ga4-a-utm |
| 3 | Kanál v GA4 určují výchozí skupiny kanálů podle source a medium | Jednotná konvence UTM, jinak Unassigned | Google Analytics Help | ga4-a-utm |
| 4 | Modelování v GA4 chce prahy dat, které malá firma nesplní | Neslibovat dopočet ztracených dat | Google Analytics Help | ga4-a-utm |
| 5 | Analytické cookies potřebují předem souhlas; odmítnout stejně snadno jako přijmout | Lišta s „Odmítnout vše“ v první vrstvě, nic předem zapnuté | § 89 zákona 127/2005, ÚOOÚ, EDPB 2023 | tagy-souhlas-cookies |
| 6 | Consent Mode basic nic neposílá, advanced posílá pingy bez cookies | Volba podle toho, co firma unese právně i daty | Google Tag Platform | tagy-souhlas-cookies |
| 7 | Každá platforma si připisuje zásluhy po svém (okna, zobrazení) | Součet platforem není počet zákazníků | Google Ads Help, Meta Business Help | atribucni-modely |
| 8 | Model atribuce v Google Ads ovlivňuje nabízení | Model neměnit kvůli shodě se systémem | Google Ads Help | atribucni-modely |
| 9 | Přírůstek dokazuje jen test s kontrolní skupinou | Lift, vypnutí kanálu, geo; model atribuce ne | Gordon a kol. 2019, Blake, Nosko, Tadelis 2015 | inkrementalita |
| 10 | MMM a geo testy mají minima dat, která malá firma nesplní | Pro malou firmu holdout nebo lift test | Google Meridian, Meta Robyn (dokumentace) | inkrementalita |

## Vlastní pravidla produktu
- Formulář ukládá `utm_*` a `gclid` do skrytých polí, aby šla rezervace spárovat se zdrojem.
- Otázka „Jak jste se o nás dozvěděli?“ jako doplňkový zdroj, ne náhrada měření.

## Neověřená tvrzení 🟡
- Rok přejmenování konverzí na klíčové události v GA4; výchozí retence 2 měsíce; jak se v GA4 ukáže Meta reklama bez UTM; požadavky GeoLift na data; minimum událostí pro Meta Conversion Lift.

## Zdroje
Úplné citace s URL a datem stažení jsou v kapitolách příručky.
