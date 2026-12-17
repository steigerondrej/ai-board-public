# Nastavení majitele

Co si každý majitel nastaví sám podle sebe. Teď v souboru `<firma>/nastaveni.md`, v appce jako obrazovka Nastavení. Výchozí hodnoty platí, dokud majitel nic nezmění. Role čtou nastavení při každém běhu.

## Chief of Staff

| Nastavení | Možnosti | Výchozí |
|---|---|---|
| Rozpory mezi rolemi na poradě | vždy majiteli s vyznačením, kdo má silnější data / malé rozpory řeší Chief of Staff sám | vždy majiteli, s vyznačením silnějších dat |
| Nerozhodnuté věci | počet připomínek, po kolika dnech navrhnout zavřít | 1 připomínka, pak v týdenním souhrnu; po 14 dnech návrh zavřít |
| Úkoly lidem v týmu | jen návrh do fronty / samostatně předat úkol, o kterém rozhodl člověk / nikdy | návrh do fronty; po kalibraci smí předat úkol, o kterém už rozhodl člověk (výběr lidí podle výkonu nikdy, AI Act) |
| Práh samostatnosti: levná a vratná rozhodnutí | shod v řadě | 10 |
| Práh samostatnosti: dražší vratná rozhodnutí | shod v řadě, dobrých výsledků | 20 shod a dobrý výsledek u posledních 5 |
| Kalibrace naslepo (verdikt Chief of Staff až po rozhodnutí majitele) | ano / ne | ano |
| Tón | stručný a přímý / podrobnější | stručný a přímý |
| Upozornit, když majitel rozhoduje bez dat nebo proti vlastnímu dřívějšímu rozhodnutí | ano / ne | ano, jednou větou |
| Napodobovat styl majitele | ano / ne | ano, struktura výstupů má přednost ([komunikace.md](komunikace.md#styl-majitele)) |
| Nikdy z ruky (nad obecný seznam) | seznam typů rozhodnutí | nic navíc |
| Limit peněz pro samostatná rozhodnutí | Kč | 0 Kč, dokud majitel nenastaví |
| Max. rozhodnutí k podpisu z porady | číslo | 3 |
| Velká strategická témata (cena, nový trh, klíčový nábor, směr) | týdně na poradě / měsíčně na samostatné strategické poradě; max. počet | týdně na poradě, nejvýš 2 |

## Rytmus a kanály

| Nastavení | Výchozí |
|---|---|
| Ranní káva (denní standup KPI) | pracovní dny 6:00 |
| Porada boardu a týdenní souhrn | úterý, souhrn v 6:00 (porada běží před tím) |
| Kanál | soubor ve složce firmy + notifikace; později Slack, e-mail nebo appka |
| Měsíční souhrn učení a skóre | první úterý v měsíci, součást týdenního souhrnu |

## Board a role

| Nastavení | Výchozí |
|---|---|
| Zapnuté moduly a specialisté | podle napojení ([onboarding.md](onboarding.md)) |
| Sledované metriky a pásma | podle napojení (`metriky.md`) |
| Katalog akcí a kdo o nich rozhoduje | podle napojení (`akce.md`) |
