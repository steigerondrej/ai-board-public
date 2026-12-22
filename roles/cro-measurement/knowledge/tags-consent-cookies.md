# Tags, Consent and Cookies
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]–[13]
Context: When a tag fires wrongly or without consent, the whole measurement falls apart (and the company risks a fine from the ÚOOÚ (data protection authority)). That is why Measurement and attribution watches what fires on the website and when, and whether the cookie banner matches Czech law.

## Rules and procedures
### Google tag and Google Tag Manager
- Preview loads a draft container on the website as if it were published; Tag Assistant shows which tags fired and in what order. The debug panel is visible only in the browser where the preview was turned on and to people the preview is shared with, not to regular visitors [1].
- Preview can also be run for an older saved version (Versions > More Actions > Preview) and the preview URL can be sent to a colleague [1].
- From 17 Nov 2026 every Google tag becomes a Tag Manager container: even websites with only a Google tag get the GTM interface, debugging and versions. Behavior on the page does not change, new installation codes no longer contain the `gtag config` command, unsupported installations get an upgrade in Jan 2027 [2].
- From 8 Oct 2026 `gtag('config')` commands appear as `gtag.config` events and can fire triggers on "all custom events" [2].
- Containers with Google Ads and Floodlight tags have automatically loaded the Google tag since Apr 2025 [2].
- "First-party mode" was renamed on 8 May 2025 to **Google tag gateway for advertisers** and is available to everyone (connection via Cloudflare, Akamai, Fastly, Google Cloud, CloudFront) [2].
- Server-side tagging: the container does not run in the browser but on a server the company controls (typically its own project in Google Cloud); the data goes to you first and you decide where it goes next. Google strongly recommends a server on your own domain [3]. The company pays for running the server [3].

### Consent Mode v2
- Consent types: `ad_storage`, `analytics_storage`, `ad_user_data` (sending user data to Google for advertising), `ad_personalization` (personalized advertising), plus `functionality_storage`, `personalization_storage`, `security_storage` [4].
- Basic: tags do not load until the user decides on the banner; if the user declines, nothing is sent to Google, not even the consent state. Advanced: tags load right away with the default `denied` and, without consent, send cookieless measurement [4].
- Modeling: basic gives a general model, advanced a model for the specific advertiser; both require a minimum data volume [4]. For the specific GA4 thresholds see the chapter GA4 and UTM.
- The default state (`consent default`) must run before any command that sends data; for a slowly loading banner use `wait_for_update` in milliseconds; the default state can be set separately for regions; after a click on the banner a `consent update` must be sent and the choice must be saved for subsequent pages. In GTM, `setDefaultConsentState` and `updateConsentState` are used [5].
- For users in the EEA the advertiser must collect consent and send signals to Google, otherwise it cannot keep using measurement, personalization and remarketing; `ad_user_data` and `ad_personalization` were added [6]. When tags wait for a click on the banner, Google cannot verify the user's choice and data loss is a risk [6].
- A certified CMP integrated with IAB TCF is mandatory for **publishers** (AdSense, Ad Manager, AdMob) from 16 Jan 2024 in the EEA and UK and from 31 Jul 2024 in Switzerland [7]. The page does not prescribe it for advertisers, it points them to the CMP partner program [7]. Whoever has a certified CMP should have it updated to the latest version of Consent Mode [6].

### Czech law and the banner
- § 89 para. 3 of Act No. 127/2005 Coll.: anyone who stores data in a terminal device or accesses it must have "prior demonstrable consent"; the exception applies only to technical storage for transmitting a message or to what is necessary for a service the user explicitly requested [8].
- Opt-in has applied since **1 Jan 2022** (amendment to the Electronic Communications Act); consent cannot be obtained through browser settings or the sentence "by staying on the page you consent" [9].
- ÚOOÚ: analytics cookies are non-technical and need consent. The "I agree" and "I disagree" buttons should be on the same layer of the banner and consent should not be markedly larger or more colorful. Pre-ticked boxes and closing the banner are not consent. A cookie wall is not permitted. Withdrawal must be as easy as giving consent [10].
- ÚOOÚ: a reasonable validity of consent is **12 months**; after a refusal, do not ask again for at least **6 months** [10].
- EDPB taskforce (adopted 17 Jan 2023): the vast majority of authorities consider a banner that has "accept" but in no layer has "reject" to be a violation. Pre-filled boxes are not valid consent. Colors and contrast are assessed case by case. The controller must be able to demonstrate "necessary" cookies; cookies that remember the user's choice are necessary [11].

### Meta pixel
- On every page call `fbq('consent', 'revoke')` before `fbq('init', …)`, and after consent `fbq('consent', 'grant')`; until then the pixel sends no data [12]. For Conversions API and deduplication see the Performance advertising handbook.

## How Measurement and attribution uses this
- Once a quarter it goes through the website in GTM preview and verifies in an incognito window: before a click on the banner no GA4, Ads or Meta tag with cookies fires; after "reject all" none either; after "accept" they do [1][5][12].
- For a small company it recommends **advanced** Consent Mode via a CMP from Google's offering, because basic sends nothing without consent [4][6]; at the same time it points out that at the volume of a cleaning company modeling in GA4 will most likely not kick in anyway (chapter GA4 and UTM).
- It checks the banner against ÚOOÚ and EDPB: "Reject all" on the first layer, the same size and prominence as "Accept all", no pre-filled boxes, a permanent link in the footer to change consent [10][11].
- It does not recommend server-side tagging or Google tag gateway as a first step: it means a paid server and maintenance, and it starts to make sense only with a larger budget [3][product].
- After every change to the website or the booking form it wants a conversion test via Troubleshoot in Ads (Tag Assistant) before the change is left running [13].

## Common mistakes
- A tag fires before the default consent state [5]; 🟡 typically the GTM code above the banner code or the banner tag on the "All Pages" trigger instead of "Consent Initialization" (general knowledge, unverified).
- Duplicate tags: GA4 hardcoded in the website template and also in GTM, or the Google tag additionally loaded automatically by a container with an Ads tag [2] 🟡 (duplication as the cause of double events is general knowledge, unverified).
- A banner with only "Accept" and "Settings", with rejection hidden in the second layer [10][11].
- GA4 analytics cookies labeled "necessary" so they run without consent [10][11].
- Conversions in the "Unverified" or "Tag inactive" state because nobody went through a test booking; after verification the action has the status "No recent conversions" and with the first conversion "Recording" [13].
- Meta pixel without `revoke` before `init`, so the pixel runs from the very first page load [12].

## Sources
[1] Preview and debug containers, Google Tag Manager Help, no date, https://support.google.com/tagmanager/answer/6107056, accessed 2026-12-16
[2] Release notes, Google Tag Manager Help, průběžně (záznamy 2025–17. 11. 2026), https://support.google.com/tagmanager/answer/4620708, accessed 2026-12-16
[3] An introduction to server-side tagging, Google for Developers (Tag Platform), no date, https://developers.google.com/tag-platform/tag-manager/server-side/intro, accessed 2026-12-16
[4] Consent mode overview, Google for Developers (Tag Platform), no date, https://developers.google.com/tag-platform/security/concepts/consent-mode, accessed 2026-12-16
[5] Set up consent mode on websites, Google for Developers (Tag Platform), no date, https://developers.google.com/tag-platform/security/guides/consent, accessed 2026-12-16
[6] Updates to consent mode for traffic in European Economic Area (EEA), Google Ads Help, no date, https://support.google.com/google-ads/answer/13695607, accessed 2026-12-16
[7] Google consent management requirements for serving ads in the EEA, the UK, and Switzerland (for publishers), Google Ad Manager Help, no date, https://support.google.com/admanager/answer/13554116, accessed 2026-12-16
[8] Zákon č. 127/2005 Sb., o elektronických komunikacích, § 89 odst. 3, Zákony pro lidi, aktuální znění 3. 12. 2026, https://www.zakonyprolidi.cz/cs/2005-127, accessed 2026-12-16
[9] Cookies od začátku roku 2022 pouze se souhlasem, ÚOOÚ, 25. 11. 2021, https://uoou.gov.cz/novinky/vse/cookies-od-zacatku-roku-2022-pouze-se-souhlasem, accessed 2026-12-16
[10] Cookies (otázky a odpovědi), ÚOOÚ, no date, https://uoou.gov.cz/verejnost/qa-otazky-a-odpovedi/cookies, accessed 2026-12-16
[11] Report of the work undertaken by the Cookie Banner Taskforce, EDPB, přijato 17. 1. 2023 (zveřejněno 18. 1. 2023), https://www.edpb.europa.eu/system/files/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf, accessed 2026-12-16
[12] General Data Protection Regulation (Meta Pixel, Implementation), Meta for Developers, no date, https://developers.facebook.com/docs/meta-pixel/implementation/gdpr, accessed 2026-12-16
[13] Use Tag Assistant to troubleshoot your unverified or inactive conversion actions, Google Ads Help, no date, https://support.google.com/google-ads/answer/10989978, accessed 2026-12-16
