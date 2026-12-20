# Doručitelnost e-mailů
Ověřeno: 2026-12-17 · Platnost: 6 měsíců (do 2027-06-17) · Zdroje: [1]–[11]
Kontext: Newsletter a e-maily zákazníkům mají smysl, jen když dojdou do doručené pošty. Role hlídá technická pravidla velkých poskytovatelů a čistotu seznamu, protože špatná pověst domény shodí i běžné e-maily obchodníka.

## Pravidla a postupy
### Gmail (Google)
- Pro všechny odesílatele: SPF **nebo** DKIM, platný PTR (reverzní DNS), TLS, formát podle RFC 5322, míra spamu v Postmaster Tools pod **0,3 %** [1].
- Hromadný odesílatel = víc než **5 000** zpráv denně na Gmail; pak SPF **i** DKIM, DMARC (stačí p=none), zarovnání domény From se SPF nebo DKIM, odhlášení jedním klikem a viditelný odkaz na odhlášení v těle [1]. Platí od **1. 2. 2024** [1], [2].
- Kdo limit jednou překročí, je hromadným odesílatelem natrvalo [2].
- Míru spamu držet pod **0,1 %**, nikdy nedosáhnout 0,3 % [1], [2]. Od června 2024 nad 0,3 % Google nepomáhá s doručením; pomoc je znovu dostupná po **7 dnech** pod 0,3 % [2].
- Odhlášení vyřídit do **48 hodin** [2].
- Od **listopadu 2025** Google zpřísnil vymáhání: zprávy, které pravidla nesplní, čekají dočasné i trvalé odmítnutí [2].
### Yahoo
- Všichni: SPF nebo DKIM, spam pod **0,3 %**, platný reverzní DNS, RFC 5321 a 5322 [3].
- Hromadní: SPF i DKIM, DMARC alespoň p=none se zarovnáním, odhlášení jedním klikem (RFC 8058 „velmi doporučeno“, mailto přípustné), viditelný odkaz, odhlášení vyřídit do **2 dnů** [3]. Vymáhání od února 2024 [3].
### Outlook (Microsoft)
- Pro outlook.com, hotmail.com a live.com, odesílatelé nad **5 000** zpráv denně: SPF, DKIM a DMARC alespoň p=none se zarovnáním [4]. Vymáhání od **5. 5. 2025** [4].
- Microsoft text upravil koncem dubna 2025: oznamuje odmítání s kódem **550 5.7.515**, ale jinde v tomtéž článku píše o přesunu do Nevyžádané pošty a odmítání „později“; text si odporuje [4].
- Doporučuje funkční adresu From nebo Reply-To, snadné odhlášení a pravidelné čištění seznamu [4].
### Odhlášení jedním klikem (RFC 8058)
- Hlavička List-Unsubscribe s jednou HTTPS adresou a List-Unsubscribe-Post: List-Unsubscribe=One-Click; obě musí být pokryté platným DKIM podpisem [5].
- Zákon navíc vyžaduje v každém obchodním sdělení platnou adresu pro odhlášení (§ 7 odst. 4 zák. 480/2004) [11].
### Seznam.cz (Email.cz)
- Platné SPF a DKIM jsou nutné; bez nich zpráva může skončit ve Spamu nebo být zahozena. DMARC „důrazně doporučujeme“ [6].
- Posílat jen kontaktům s platným souhlasem, nové ověřit double opt-in, mazat neexistující a neaktivní adresy a ty, kdo označili zprávu za spam (zjistíš přes Seznam FBL, zdarma na fbl.seznam.cz) [7].
- „Nevyužívejte nakoupené databáze kontaktů.“ [7] Odhlášení jedním klikem Seznam doporučuje [7].
- Pověst určují signály uživatelů: čtení, mazání bez otevření, označení za spam [7], [9].
- Limity: max. 100 zpráv na jedno SMTP spojení (doporučení), 1 500 spojení a 100 000 zpráv z jedné IP za 5 minut, rozesílku rozložit do desítek minut až hodin [8].
### Nákup seznamů
- ÚOOÚ: koupená databáze souhlas nenahradí, souhlas nejde dát neurčitému okruhu odesílatelů [10]. Seznam je výslovně zakazuje [7].
- 🟡 Z obecné znalosti, neověřeno: koupené seznamy obsahují spamové pasti a mrtvé adresy, které rychle zhorší pověst domény i IP.
### Při zhoršené doručitelnosti
- Zkontrolovat SPF, DKIM, DMARC a zarovnání [1], [6]; míru spamu v Google Postmaster Tools [1]; stížnosti přes Seznam FBL [7].
- Zastavit posílání neaktivním a stěžujícím si kontaktům, vyřídit odhlášky do 48 hodin [2], [7].
- [produkt] Posílat menší dávky nejaktivnějším příjemcům a objem zvyšovat postupně, až se míra spamu drží pod 0,1 %.

## Jak to Obchod a CRM používá
- Před každou rozesílkou zkontroluje v CRM, že všichni příjemci mají souhlas nebo titul zákazníka a nikdo není na seznamu „neoslovovat“.
- Jednou měsíčně si vyžádá od správce domény výstup kontroly SPF, DKIM, DMARC; sama DNS nemění.
- Hlídá, že newsletter má hlavičky pro odhlášení jedním klikem i odkaz v patičce, a že se odhlášky propisují do CRM do 48 hodin.
- Po každé rozesílce zapíše tvrdé bouncy a stížnosti, navrhne vyřazení a kontakty bez otevření 12 měsíců [produkt].
- I malá firma (stovky adres) hlídá míru spamu: limit 0,3 % platí pro všechny odesílatele na Gmailu [1].

## Časté chyby
- „Posíláme pod 5 000 denně, takže se nás to netýká.“ SPF nebo DKIM, PTR, TLS a 0,3 % platí pro všechny [1], [3].
- Newsletter nástroj posílá za vaši doménu, ale DKIM podepisuje svou doménou; bez zarovnání neprojde DMARC [1], [4].
- Odkaz na odhlášení vede na přihlášení do účtu; RFC 8058 požaduje POST bez přihlašování [5].
- Import starého nebo koupeného seznamu a jednorázová velká rozesílka [7], [8], [10].
- Vypnout DMARC, když něco nejde, místo opravy zarovnání.

## Zdroje
[1] Google, Email sender guidelines, b. d., https://support.google.com/a/answer/81126, staženo 2026-12-17
[2] Google, Email sender guidelines FAQ, b. d., https://support.google.com/a/answer/14229414, staženo 2026-12-17
[3] Yahoo, Sender Best Practices, b. d., https://senders.yahooinc.com/best-practices/, staženo 2026-12-17
[4] Microsoft, Strengthening Email Ecosystem: Outlook's New Requirements for High-Volume Senders, 2025, https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730, staženo 2026-12-17
[5] J. Levine, T. Herkula (IETF), RFC 8058: Signaling One-Click Functionality for List Email Headers, 2017, https://www.rfc-editor.org/rfc/rfc8058.html, staženo 2026-12-17
[6] Seznam.cz, Povinné technické náležitosti (pro odesílatele hromadných zpráv), b. d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/povinne-technicke-nalezitosti/, staženo 2026-12-17
[7] Seznam.cz, Zásady práce s databází kontaktů a vyhodnocení uživatelského signálu, b. d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/zasady-prace-s-databazi-kontaktu-a-vyhodnoceni-uzivatelskeho-signalu/, staženo 2026-12-17
[8] Seznam.cz, Limity pro velikost rozesílky, b. d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/limity-pro-velikost-rozesilky/, staženo 2026-12-17
[9] Seznam.cz, Zprávy doručované do složky Spam, b. d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/dalsi-tipy-a-doporuceni/klasifikace-zprav/zpravy-dorucovane-do-slozky-spam/, staženo 2026-12-17
[10] ÚOOÚ, Často kladené otázky k zákonu č. 480/2004 Sb., b. d., https://uoou.gov.cz/cinnost/obchodni-sdeleni/casto-kladene-otazky-k-zakonu-c-4802004-sb, staženo 2026-12-17
[11] Česká republika, Zákon č. 480/2004 Sb., o některých službách informační společnosti, § 7, https://www.zakonyprolidi.cz/cs/2004-480, staženo 2026-12-17
