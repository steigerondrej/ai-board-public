# Accessibility
Verified: 2026-12-16 · Valid for: 12 months (until 2027-12-16) · Sources: [1]-[8]
Context: A booking form that can't be filled in with a screen reader, a thumb or weaker eyesight loses bookings just like a slow website does. Since 28 Jun 2025, some companies also face a legal obligation on top of that, so the role must be able to say when it's about conversions and when it's also about the risk of a fine.

## Rules and procedures
### WCAG 2.2
- WCAG 2.2 was published on 5 Oct 2023 [2]; the current text is a W3C recommendation dated 12 Dec 2024 [1]. Levels A, AA, AAA; the usual target is AA [1]. Success criterion 4.1.1 Parsing was removed [2].
- New 2.2 criteria that matter for a form [2]:
  - **2.5.8 Target Size (Minimum), AA:** clickable elements at least **24 × 24 CSS px**, or spaced so that circles with a 24 px diameter don't overlap; exceptions: the same function elsewhere on the page, a link within a sentence, an element in the browser's default appearance, an essential or legally required appearance [1].
  - **3.3.7 Redundant Entry, A:** whatever a person has already entered in the same process should be prefilled or offered for selection [1][2].
  - **3.3.8 Accessible Authentication (Minimum), AA:** no login step may depend on memory, a puzzle or retyping, unless there is an alternative or an aid [1][2].
  - **2.4.11 Focus Not Obscured (Minimum), AA:** an element with keyboard focus must stay at least partly visible and must not be fully covered by site content (sticky bar, chat, cookie banner) [2].
  - Also 3.2.6 Consistent Help (A) and 2.5.7 Dragging Movements (AA): anything that can only be done by dragging (slider, calendar) must have a single-click control [2].
### Contrast
- Text: at least **4.5:1**, large text (from 18 pt, or 14 pt bold) at least **3:1** (1.4.3, AA) [1].
- Non-text elements (field border, button, icon, checkbox state): at least **3:1** against the surroundings (1.4.11, AA) [1].
### Labels and error messages
- A field must have a label or instruction (3.3.2, A); an incorrect field must be marked and the error described in text (3.3.1, A); where possible, offer a correction (3.3.3, AA) [1].
- The name and role of an element must be programmatically determinable (4.1.2, A); status messages ("Sent", "2 errors") must be announced by the screen reader without moving focus (4.1.3, AA) [1].
- In practice: `<label for>` tied to the field's `id`, not the `title` attribute; keep labels visible on mobile [8].
- Errors: a summary at the top with links to the fields, `role="alert"` for errors without a page reload, `aria-describedby` between the field and the message, not color alone, focus on the first incorrect field, clear confirmation of success [7].
- 🟡 1.3.5 Identify Input Purpose (AA) requires the correct `autocomplete` on fields such as name, email, phone and address (from general knowledge, unverified).
### Act No. 424/2023 Coll. and the Accessibility Act
- The act implements Directive (EU) 2019/882 [4] and is in effect from **28 Jun 2025** (§ 29) [3]. 🟡 The directive is dated 17 Apr 2019 (EUR-Lex wouldn't open the page for me, unverified).
- Services in scope (§ 2 para. 2): electronic communications, audiovisual services, financial services, **e-commerce**, e-books, selected passenger transport [3].
- Definition (§ 3 para. 1 letter i): services provided at a distance via a website or mobile device, electronically, at the individual request of a consumer, with the aim of concluding a consumer contract [3].
- Exemption: the act does not apply to services of a provider that is a **microenterprise** (§ 2 para. 3 letter a)) [3], that is **fewer than 10 employees and annual turnover or balance sheet total up to 2M EUR** [4]; the definition refers to Regulation (EU) 651/2014 [3].
- Anyone invoking the exemption because of disproportionate burden or a fundamental change (§ 15) must notify ČOI (trade inspection) through the data box (datová schránka) and document the assessment [3][4].
- Supervision of e-commerce is carried out by the **Czech Trade Inspection (Česká obchodní inspekce)** (§ 19) [3].
- The fine for failing to ensure accessibility of a service is up to **10,000,000 CZK** (§ 25 para. 7 letter a), para. 8); for lesser violations 1 or 2M CZK [3].
- Contracts concluded before the act took effect may be performed in unchanged form until 28 Jun 2030 at the latest (§ 28 para. 5) [3].
- Standards: the act does not name a specific standard, compliance with a harmonized standard is taken as meeting the requirements (§ 16) [3]; for websites and apps the MPO (Ministry of Industry and Trade) refers to **EN 301 549** [6]. 🟡 The current version EN 301 549 v3.2.1 is based on WCAG 2.1 AA, not 2.2 (from general knowledge, unverified).
### Does this apply to online cleaning orders?
- By the wording of the definition, yes: booking a household cleaning through the website is a service at a distance, electronic, at the consumer's request, for the purpose of a consumer contract [3].
- Unclear: (a) whether an "inquiry" form is enough, where the contract only arises after a phone call; (b) cleaning for businesses (B2B) is not a consumer contract [3]; (c) whether the company is a microenterprise: Prague plus Brno can easily exceed 10 people and 🟡 how part-timers and agreement-to-complete-a-job workers (DPP) are counted is set by Regulation 651/2014, which I didn't open. I found no ČOI or MPO interpretation directly on service orders [4][5].

## How Web and conversion uses this
- First find out the company's status: number of employees and turnover against the microenterprise limit; record the result as the owner's decision, not as the role's conclusion [4][product].
- Go through the form on mobile with a thumb: buttons and date selection at least 24 × 24 px, chat and cookie bar don't cover the field with focus [1][2].
- Check the contrast of gray placeholders, field borders and CTA against 4.5:1 and 3:1; for ad landing pages with a photo background, check separately [1].
- Rewrite error messages so they say what to fix and how, appear at the field and in the summary, and are announced by the screen reader [1][7].
- In a multi-step booking, don't ask again for the address or phone (3.3.7) and don't lock the customer account behind a CAPTCHA without an alternative (3.3.8) [1][2].
- Always hand the legal question (does the act apply?) to the lawyer for confirmation; the role only prepares the material [product].

## Common mistakes
- A placeholder instead of a label: it disappears after clicking into the field [product]; the source wants labels visible on mobile too [8].
- An error shown only by a red border with no text [1][7].
- Date selection only by dragging or tiny calendar cells [1][2].
- Relying on the microenterprise exemption without counting employees and turnover [4].
- Treating "we have an accessibility overlay plugin" as meeting WCAG; the source doesn't cover it, it is a [product] warning.
- Confusing WCAG 2.2 AA with EN 301 549; the act refers to harmonized standards, not directly to WCAG [3][6].

## Sources
[1] Web Content Accessibility Guidelines (WCAG) 2.2, W3C, 12. 12. 2024, https://www.w3.org/TR/WCAG22/, accessed 2026-12-16
[2] What's New in WCAG 2.2, W3C WAI, 5. 10. 2023, https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/, accessed 2026-12-16
[3] Zákon č. 424/2023 Sb., o požadavcích na přístupnost některých výrobků a služeb, Zákony pro lidi (AION CS), aktuální znění, https://www.zakonyprolidi.cz/cs/2023-424, accessed 2026-12-16
[4] Accessibility výrobků a služeb (pro podnikatele), Česká obchodní inspekce, no date, https://coi.gov.cz/pro-podnikatele/pristupnost-vyrobku-a-sluzeb-pro-podnikatele/, accessed 2026-12-16
[5] Zákon č. 424/2023 Sb., o požadavcích na přístupnost některých výrobků a služeb, MPO, 2. 2. 2024, https://mpo.gov.cz/cz/podnikani/standardizace/pristupnost-vyrobku-a-sluzeb/zakon-c--424-2023-sb---o-pozadavcich-na-pristupnost-nekterych-vyrobku-a-sluzeb--279601/, accessed 2026-12-16
[6] Návodné dokumenty k požadavkům zákona č. 424/2023 Sb. (přehled), MPO, 24. 3. 2026, https://mpo.gov.cz/assets/cz/podnikani/pristupnost-vyrobku-a-sluzeb/2026/3/Navodne-dokumenty-k-pozadavkum-zakona-c--424_2023-Sb--o-pozadavcich-na-pristupnost-nekterych-vyrobku-a-sluzeb-_1__1.pdf, accessed 2026-12-16
[7] User Notifications (Forms Tutorial), W3C WAI, 3. 6. 2022, https://www.w3.org/WAI/tutorials/forms/notifications/, accessed 2026-12-16
[8] Labeling Controls (Forms Tutorial), W3C WAI, 13. 5. 2024, https://www.w3.org/WAI/tutorials/forms/labels/, accessed 2026-12-16
