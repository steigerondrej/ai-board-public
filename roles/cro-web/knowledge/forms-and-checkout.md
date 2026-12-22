# Forms and ordering
Verified: 2026-12-16 · Valid for: 12 months (until 2027-12-16) · Sources: [1]–[14]
Context: Booking a cleaning is a multi-step form, and every field, step or unclear point in it costs bookings. The role needs to know what research says about forms and drop-offs, so it can find the place where people drop out and propose a fix backed by data.

## Rules and procedures
### Why people leave
- The average cart abandonment rate is **70.22%** (unweighted, 50 studies from 2006-2025) [1]. This is e-commerce, not services, but the mechanisms are the same.
- Reasons for leaving among people who were not just browsing: **40%** high extra costs (shipping, taxes, fees), **19%** distrust of the site with a card, **18%** forced account creation, **17%** long or complicated process, **17%** site errors and crashes, **12%** total price not visible upfront, **9%** too few payment methods [1].
- According to Baymard, better checkout design raises the conversion of large e-shops by **35.26%** [1].
### Fields and layout
- The average checkout in 2024 had **11.3 fields** (2019: 12.7), while most sites need only **8** [2]. The number of fields affects usability much more than the number of steps [2].
- One column. Multi-column forms lead to skipped and misunderstood fields, and **16%** of sites have them [3]. Exception: 2-3 fields per row when they form one unit (date, ZIP code and city) [3].
- Label above the field, not a placeholder: the text in the field disappears once typing starts, strains memory, makes it harder to check and fix errors, and has poor contrast [5].
- Required and optional fields: Baymard recommends marking both, because in forms with only the optional fields marked, **32%** of users ran into an error due to a skipped required field; only **14%** of sites mark both [4]. GOV.UK, on the other hand, writes "(optional)" next to optional fields and forbids asterisks [7]. What both agree on: always mark optional fields explicitly, ideally drop them altogether.
- Ask for each piece of information only once, never make people enter anything again [7]. Don't ask for email or phone twice [9].
### Validation and error messages
- Check the field right after the user leaves it, not while they are typing; put the message right at the field, in red with an icon, never only in a tooltip [6]. When people hit the same error 3 times or more, it is a design error [6].
- The message says what is wrong and how to fix it, specifically ("Enter your phone number"), not generally "This field is required" [8]. On error, don't delete the answers already filled in, and put an error summary at the top [8].
### Mobile
- The right `type` (email, tel) brings up the right keyboard and basic validation; `autocomplete` (email, tel) speeds up filling in [9].
- Touch targets at least **48 × 48 px** (about 9 mm, the size of a fingertip pad) and **8 px** apart [10].
### Multi-step form and date selection
- Show a list of steps with short names and the current step highlighted, add Back and Next buttons, and allow going back without losing data [11]. The button to move forward is "Continue", not "Next", and the Back link is at the top [7].
- A calendar suits dates close to today; gray out and disable unavailable days, remove illogical ones (the past), mark today as "today" [12]. When there are few free dates (up to 10), show them as a list instead of an empty calendar [12].
- Free times as large buttons with slots (not a dropdown), with a clear "from-to" on each [product].
### Landing page from a campaign
- The landing page must immediately show what the ad promised, otherwise trust drops [13]. Google rates "landing page experience" as one of 3 components of the quality score, by comparison with advertisers on the same search over the last 90 days [14].
- One main call to action above the fold, the headline repeats a word from the ad (city, type of cleaning, price) [product].
- Reviews and a guarantee (e.g. "we redo it for free") next to the price and at the last step 🟡 from general knowledge, unverified.

## How Web and conversion uses this
- Goes through the form step by step and counts the fields against the bar of 8 [2]; every field that can't be defended, it proposes to drop or move until after the booking.
- Checks that the total price (including surcharges for travel, weekend, supplies) is visible before the contact is entered, because hidden costs are reason no. 1 [1].
- Verifies that booking works without creating an account (18% of drop-offs [1]); it offers an account only after confirmation [product].
- For each campaign, compares the ad text with the landing page headline (city Prague/Brno, service, price) [13].
- In the GA4 funnel, finds the step with the biggest drop and on mobile checks the button sizes, keyboards and messages [6][9][10].

## Common mistakes
- Placeholder instead of a label ("Full name" inside the field) [5].
- Price only in the last step, or surcharges that appear only after the address is entered [1].
- A generic message "The form contains errors" at the top without marking the specific field [6][8].
- A two-column form on desktop that falls apart on mobile [3].
- A calendar where booked days are clickable and the error pops up only after selection [12].
- A landing page with several equal buttons (call, write, book, price list) [product].

## Sources
[1] Cart Abandonment Rate: 50 Statistics & Why People Abandon (2026), Baymard Institute, aktualizováno 2026-10-28, https://baymard.com/lists/cart-abandonment-rate, accessed 2026-12-16
[2] Checkout Optimization: Minimize Form Fields (E. Scott), Baymard Institute, 2024-06-26, https://baymard.com/blog/checkout-flow-average-form-fields, accessed 2026-12-16
[3] Avoid Extensive Multicolumn Layouts (E. Scott), Baymard Institute, 2023-10-31, https://baymard.com/blog/avoid-multi-column-forms, accessed 2026-12-16
[4] E-Commerce Checkouts Need to Mark Both Required Fields and Optional Fields Explicitly (Only 14% Do So) (E. Scott), Baymard Institute, 2018-10-02 (přepsáno, první verze 2014-12), https://baymard.com/blog/required-optional-form-fields, accessed 2026-12-16
[5] Placeholders in Form Fields Are Harmful (K. Sherwin), Nielsen Norman Group, 2014-05-11 (revize 2018-09-10), https://www.nngroup.com/articles/form-design-placeholders/, accessed 2026-12-16
[6] 10 Design Guidelines for Reporting Errors in Forms (R. Krause), Nielsen Norman Group, 2019-02-03 (revize 2024-12-12), https://www.nngroup.com/articles/errors-forms-design-guidelines/, accessed 2026-12-16
[7] Question pages, GOV.UK Design System, no date, https://design-system.service.gov.uk/patterns/question-pages/, accessed 2026-12-16
[8] Error message, GOV.UK Design System, no date, https://design-system.service.gov.uk/components/error-message/, accessed 2026-12-16
[9] Sign-up form best practices (S. Dutton), Google web.dev, no date, https://web.dev/articles/sign-up-form-best-practices, accessed 2026-12-16
[10] Accessible tap targets (název podle URL, autoři D. Gash, M. Kearney, P. H. Lauke, R. Andrew, R. Dodson), Google web.dev, no date, https://web.dev/articles/accessible-tap-targets, accessed 2026-12-16
[11] Wizards: Definition and Design Recommendations (R. Budiu), Nielsen Norman Group, 2017-06-25, https://www.nngroup.com/articles/wizards/, accessed 2026-12-16
[12] Date-Input Form Fields: UX Design Guidelines (A. Li), Nielsen Norman Group, 2017-01-22, https://www.nngroup.com/articles/date-input/, accessed 2026-12-16
[13] A Link is a Promise (K. Pernice), Nielsen Norman Group, 2014-12-14, https://www.nngroup.com/articles/link-promise/, accessed 2026-12-16
[14] About Quality Score for Search campaigns, Nápověda Google Ads, no date, https://support.google.com/google-ads/answer/2404197, accessed 2026-12-16
