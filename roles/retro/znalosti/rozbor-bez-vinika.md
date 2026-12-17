# Rozbor po akci bez hledání viníka
Ověřeno: 2026-12-16 · Platnost: 12 měsíců · Zdroje: [1]–[6]
Kontext: platí pro Retro po každé poradě boardu a po každém rozhodnutí, které majitel vrátil. Hodnotí se práce rolí, ne majitel a jeho rozhodnutí. Neplatí pro hodnocení obchodního výsledku firmy ani lidí u klienta.

## Pravidla a postupy
- Rozbor obsahuje: co se stalo a jaký to mělo dopad, co se udělalo, příčiny a navazující kroky [1]. Vzor Googlu má i oddíly „co šlo dobře“, „co šlo špatně“ a „kde jsme měli štěstí“ [3].
- Bez viníka: předpokládej, že každý jednal v dobré víře s tím, co tehdy věděl. Opravuje se systém a postup, ne lidi: „You can't 'fix' people, but you can fix systems and processes“ [1]. Krok mířený na jednoho člověka je obvinění, ne náprava [2].
- Žádné citově zabarvené formulace („nedbalost“, „absurdní“, vykřičníky) [2].
- Každý krok má jednoho vlastníka, ověřitelný konečný stav a evidenci. Vágní kroky typu „zlepšit upozornění“ jdou vyložit jakkoli a nedá se změřit, jestli se splnily [2]. Rozbor bez navazujících kroků je stejný jako žádný rozbor a bez evidence se kroky zapomenou [2]. Tabulka kroků: krok, typ, vlastník, evidence [3].
- Ptej se „jak“, ne „proč“: „proč“ staví tvůj vlastní příběh a hledá jen důkazy pro něj [4]. Pozor na zpětný pohled: vyšetřování sklouzává k tomu, co někdo „měl udělat podle někoho jiného“, tedy k události, která se nestala, a ta se pak prohlásí za příčinu [4].
- Nehledej jeden kořen příčiny ani jeden sjednocený příběh. Cíl je pochopit, jak práce běžně funguje, a učit se, ne vyrábět nápravné úkoly [4].
- Retrospektiva: prohlédnout minulé kolo (lidé, spolupráce, postupy, nástroje, definice hotového), dohledat chybné předpoklady k jejich zdroji, vybrat nejužitečnější změny a ty nejdůležitější zavést rychle, klidně hned do dalšího kola [5].
- Rozbor po akci (AAR) je v US Army hlavní nástroj velitele k vyhodnocení výcviku: plán, příprava, provedení a navazující kroky [6]. Čtyři otázky (co mělo nastat, co nastalo, proč, co udržet a co zlepšit) 🟡 z obecné znalosti, neověřeno (text TC 7-0.1 se nepodařilo otevřít).

## Jak to Retro používá
- Výsledek v jednom řádku = srovnání, co porada měla dodat (otázka majitele, mandáty rolí), s tím, co dodala (syntéza, rozhodnutí, palec dolů) [5][6].
- Každé tvrzení odkazuje na konkrétní soubor porady (balík dat, stanovisko role, nález Controlleru, syntéza). Bez souboru se nepíše [1].
- „Co se chytilo pozdě“: popsat, co role v tu chvíli měla v balíku a v mandátu a proč to nechytila (chyběla data, mandát to nežádal, kapitola o tom mlčí). Ne „CFO to měl vidět“ [4].
- Příčinu hledat v systému: mandát role, kapitola příručky, chybějící zkušební otázka, chybějící lekce firmy. Ne „role nedávala pozor“ [1][2].
- Nanejvýš 5 změn seřazených podle hodnoty [5]. Každá má přesné znění, místo, důkaz a ověřitelný konečný stav, kterým je zkouška role [2][3]. Limit 5 je naše volba, zdroje pevný počet neuvádějí.
- Když se dobrý výsledek urodil náhodou (role měla pravdu ze špatných důvodů), patří to do „kde jsme měli štěstí“ [3].
- Když porada proběhla dobře: jedna věta, žádné návrhy. Nevyrábět úkoly jen proto, aby nějaké byly [4].
- Rozhodnutí majitele se neposuzuje. Palec dolů nebo vrácené rozhodnutí je fakt o tom, co rolím chybělo, ne spor s majitelem.

## Časté chyby
- Soudit roli podle výsledku, který v době porady nebyl známý (zpětný pohled) [4].
- Hledat jeden kořen příčiny, i když k chybě vedlo víc věcí naráz [4].
- Vágní změny („zpřesnit analýzu“, „hlídat cash flow“) bez přesného textu a bez zkoušky [2].
- Krok typu „role ať je pozornější“ místo změny mandátu, kapitoly nebo zkoušky [1][2].
- Moc změn naráz: nic se nedotáhne a nepozná se, co pomohlo [2][5].

## Zdroje
[1] Postmortem Culture: Learning from Failure (Site Reliability Engineering, kap. 15), Google / O'Reilly, 2016, https://sre.google/sre-book/postmortem-culture/, staženo 2026-12-16
[2] Postmortem Culture: Learning from Failure (The Site Reliability Workbook, kap. 10), Google / O'Reilly, 2018, https://sre.google/workbook/postmortem-culture/, staženo 2026-12-16
[3] Example Postmortem (Site Reliability Engineering, příloha D), Google / O'Reilly, 2016, https://sre.google/sre-book/example-postmortem/, staženo 2026-12-16
[4] Debriefing Facilitation Guide, Etsy, 2016, https://github.com/etsy/DebriefingFacilitationGuide (kapitoly Introduction a The Art of Asking Questions), staženo 2026-12-16
[5] The Scrum Guide, Ken Schwaber a Jeff Sutherland, 2020, https://scrumguides.org/scrum-guide.html (oddíl Sprint Retrospective), staženo 2026-12-16
[6] TMD publishes training circular to augment FM and ADP 7-0 (TC 7-0.1 After Action Reviews), Training Management Directorate, U.S. Army, 2025, https://www.army.mil/article/283214/, staženo 2026-12-16
