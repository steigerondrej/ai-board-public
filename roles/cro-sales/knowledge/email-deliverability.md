# Email deliverability
Verified: 2026-12-17 · Valid for: 6 months (until 2027-06-17) · Sources: [1]–[11]
Context: Newsletters and emails to customers only make sense if they reach the inbox. The role watches the technical rules of the big providers and the cleanliness of the list, because a bad domain reputation also sinks a merchant's ordinary emails.

## Rules and procedures
### Gmail (Google)
- For all senders: SPF **or** DKIM, valid PTR (reverse DNS), TLS, format per RFC 5322, spam rate in Postmaster Tools under **0.3%** [1].
- Bulk sender = more than **5,000** messages a day to Gmail; then SPF **and** DKIM, DMARC (p=none is enough), alignment of the From domain with SPF or DKIM, one-click unsubscribe and a visible unsubscribe link in the body [1]. Applies from **1 Feb 2024** [1], [2].
- Whoever exceeds the limit once is a bulk sender permanently [2].
- Keep the spam rate under **0.1%**, never reach 0.3% [1], [2]. Since June 2024, above 0.3% Google does not help with delivery; help is available again after **7 days** under 0.3% [2].
- Process unsubscribes within **48 hours** [2].
- From **November 2025** Google tightened enforcement: messages that do not meet the rules face temporary and permanent rejection [2].
### Yahoo
- Everyone: SPF or DKIM, spam under **0.3%**, valid reverse DNS, RFC 5321 and 5322 [3].
- Bulk senders: SPF and DKIM, DMARC at least p=none with alignment, one-click unsubscribe (RFC 8058 "highly recommended", mailto acceptable), visible link, process unsubscribes within **2 days** [3]. Enforcement from February 2024 [3].
### Outlook (Microsoft)
- For outlook.com, hotmail.com and live.com, senders over **5,000** messages a day: SPF, DKIM and DMARC at least p=none with alignment [4]. Enforcement from **5 May 2025** [4].
- Microsoft edited the text in late April 2025: it announces rejection with code **550 5.7.515**, but elsewhere in the same article it writes about moving to Junk and rejecting "later"; the text contradicts itself [4].
- It recommends a working From or Reply-To address, easy unsubscribe and regular list cleaning [4].
### One-click unsubscribe (RFC 8058)
- A List-Unsubscribe header with one HTTPS address and List-Unsubscribe-Post: List-Unsubscribe=One-Click; both must be covered by a valid DKIM signature [5].
- The law also requires a valid unsubscribe address in every commercial communication (§ 7 para. 4 of Act 480/2004) [11].
### Seznam.cz (Email.cz)
- Valid SPF and DKIM are required; without them a message may end up in Spam or be discarded. DMARC "strongly recommended" [6].
- Send only to contacts with valid consent, verify new ones by double opt-in, delete nonexistent and inactive addresses and those who marked a message as spam (you find out via Seznam FBL, free at fbl.seznam.cz) [7].
- "Do not use purchased contact databases." [7] Seznam recommends one-click unsubscribe [7].
- Reputation is determined by user signals: reading, deleting without opening, marking as spam [7], [9].
- Limits: max. 100 messages per SMTP connection (recommendation), 1,500 connections and 100,000 messages from one IP per 5 minutes, spread the mailing over tens of minutes to hours [8].
### Buying lists
- ÚOOÚ (data protection authority): a purchased database does not replace consent, consent cannot be given to an unspecified group of senders [10]. Seznam explicitly forbids them [7].
- 🟡 From general knowledge, unverified: purchased lists contain spam traps and dead addresses that quickly worsen the reputation of the domain and the IP.
### When deliverability worsens
- Check SPF, DKIM, DMARC and alignment [1], [6]; the spam rate in Google Postmaster Tools [1]; complaints via Seznam FBL [7].
- Stop sending to inactive and complaining contacts, process unsubscribes within 48 hours [2], [7].
- [product] Send smaller batches to the most active recipients and increase volume gradually, until the spam rate stays under 0.1%.

## How Sales and CRM uses this
- Before every mailing it checks in the CRM that all recipients have consent or customer status and nobody is on the "do not contact" list.
- Once a month it asks the domain administrator for the output of the SPF, DKIM, DMARC check; it does not change DNS itself.
- It checks that the newsletter has the headers for one-click unsubscribe as well as a link in the footer, and that unsubscribes are written into the CRM within 48 hours.
- After every mailing it records hard bounces and complaints, proposes removal, and contacts with no opens for 12 months [product].
- Even a small company (hundreds of addresses) watches the spam rate: the 0.3% limit applies to all senders on Gmail [1].

## Common mistakes
- "We send under 5,000 a day, so this doesn't apply to us." SPF or DKIM, PTR, TLS and 0.3% apply to everyone [1], [3].
- The newsletter tool sends on behalf of your domain, but signs DKIM with its own domain; without alignment DMARC fails [1], [4].
- The unsubscribe link leads to an account login; RFC 8058 requires a POST without logging in [5].
- Importing an old or purchased list and a one-off large mailing [7], [8], [10].
- Turning off DMARC when something doesn't work, instead of fixing the alignment.

## Sources
[1] Google, Email sender guidelines, n.d., https://support.google.com/a/answer/81126, accessed 2026-12-17
[2] Google, Email sender guidelines FAQ, n.d., https://support.google.com/a/answer/14229414, accessed 2026-12-17
[3] Yahoo, Sender Best Practices, n.d., https://senders.yahooinc.com/best-practices/, accessed 2026-12-17
[4] Microsoft, Strengthening Email Ecosystem: Outlook's New Requirements for High-Volume Senders, 2025, https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730, accessed 2026-12-17
[5] J. Levine, T. Herkula (IETF), RFC 8058: Signaling One-Click Functionality for List Email Headers, 2017, https://www.rfc-editor.org/rfc/rfc8058.html, accessed 2026-12-17
[6] Seznam.cz, Povinné technické náležitosti (pro odesílatele hromadných zpráv), n.d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/povinne-technicke-nalezitosti/, accessed 2026-12-17
[7] Seznam.cz, Zásady práce s databází kontaktů a vyhodnocení uživatelského signálu, n.d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/zasady-prace-s-databazi-kontaktu-a-vyhodnoceni-uzivatelskeho-signalu/, accessed 2026-12-17
[8] Seznam.cz, Limity pro velikost rozesílky, n.d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/limity-pro-velikost-rozesilky/, accessed 2026-12-17
[9] Seznam.cz, Zprávy doručované do složky Spam, n.d., https://o-seznam.cz/napoveda/email/pro-odesilatele-hromadnych-zprav/dalsi-tipy-a-doporuceni/klasifikace-zprav/zpravy-dorucovane-do-slozky-spam/, accessed 2026-12-17
[10] ÚOOÚ, Často kladené otázky k zákonu č. 480/2004 Sb., n.d., https://uoou.gov.cz/cinnost/obchodni-sdeleni/casto-kladene-otazky-k-zakonu-c-4802004-sb, accessed 2026-12-17
[11] Česká republika, Zákon č. 480/2004 Sb., o některých službách informační společnosti, § 7, https://www.zakonyprolidi.cz/cs/2004-480, accessed 2026-12-17
