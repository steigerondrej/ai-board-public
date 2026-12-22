# Speed and Core Web Vitals
Verified: 2026-12-16 · Valid for: 12 months (until 2027-12-16) · Sources: [1]–[12]
Context: Most visits come from mobile ads, so a slow landing page burns paid clicks before the form. The role must be able to tell whether booking is really slow (for people) or only in the test.

## Rules and procedures
### Three metrics and their thresholds
- Core Web Vitals are now three: LCP (loading), INP (response to interaction), CLS (visual stability) [1]. INP replaced FID on 12 Mar 2024 [4].

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP | up to 2.5 s | 2.5-4 s | over 4 s [2] |
| INP | up to 200 ms | 200-500 ms | over 500 ms [3] |
| CLS | up to 0.1 | 0.1-0.25 | over 0.25 [2] |

- The **75th percentile** of visits is assessed, separately for mobile and desktop. A page passes only if it meets all three metrics [1]. The 75th percentile means that roughly 3 out of 4 visits meet the target, and a few extremes don't throw it off [2].

### Field data vs. lab data
- Field data (real people): Chrome UX Report (CrUX), which provides the numbers for PageSpeed Insights and for the Core Web Vitals report in Search Console; your own measurement goes through the web-vitals library [1].
- Lab data: Lighthouse measures LCP and CLS, but it cannot measure INP, showing Total Blocking Time (TBT) instead [1].
- Why they differ: a test runs on one device and network without cache, while people have different phones, networks and often a cache; the lab lacks real clicks (INP) and CLS after scrolling; the field value is the 75th percentile over **28 days**, a test is a single point. Field data takes priority, the lab is for finding causes [5].

### What this means for search
- Google writes that its ranking systems use Core Web Vitals, but there is no "single signal" for page experience and it does not state a weight [6].
- Relevance comes first: Google shows the most relevant content even with worse page experience; good numbers do not guarantee top positions, and it does not recommend chasing a perfect score for SEO [6].

### Most common causes of slow LCP and jumping (CLS)
- LCP consists of 4 parts: TTFB, resource load delay, download time, render delay. For a good page roughly 40% / under 10% / 40% / under 10% [7].
- Slow server (TTFB): redirects, distant visitors, URLs with ad parameters that bypass the CDN cache [7].
- Main image discovered late (inserted by JavaScript, lazy-load, CSS background): put it directly in the HTML, add `fetchpriority="high"` and **never lazy-load it** [7].
- Defer (defer/async) blocking CSS and synchronous scripts in `<head>`; shrink a large image, AVIF/WebP, CDN, but shrinking alone often isn't enough [7].
- CLS: images and iframes without dimensions (`width`/`height` or `aspect-ratio`), content inserted afterwards (banners, bars), web fonts and animations via `top`/`left` [8].

### Third-party scripts (chat, tags, maps)
- They burden the network and the main thread, and can block rendering; the recommendation is `async`/`defer` for everything not needed for rendering, `preconnect`, lazy loading of embedded elements, and limiting the number of tags in the tag manager and the people who add them [9].
- A facade (static preview, the real widget only after a click) is recommended for chats like Intercom or Drift and for YouTube: a preview of about 3 KB instead of about 540 KB for the player [10]. The source does not explicitly mention Google Maps, the principle is the same [product].

### Documented impact on conversions
- Vodafone (web.dev, 17 Mar 2021): 50/50 A/B test on paid traffic, LCP better by 31% → **+8% sales**, +15% lead/visit, +11% cart/visit [11].
- redBus (web.dev, no date): INP better by 72% after changing the form fields → **+7% sales** [12].

## How Web and conversion uses this
- First Search Console and PageSpeed Insights (field data, **mobile**) for landing pages from campaigns; Lighthouse only for finding causes [1][5].
- For a landing page from an ad, check whether URLs with parameters (gclid, utm) bypass the cache, and whether the hero photo of the cleaning is lazy-loaded or a CSS background [7].
- Watch the booking form through INP and CLS: a button or field that jumps because of a bar, chat or a late-loaded map is a direct lost booking [8][9].
- Design every new script (chat, Hotjar, pixel, map of branches in Prague and Brno) with a facade or deferred loading and with a clear owner of who may add it [9][10].
- Talk to owners about money: Vodafone and redBus are the only documented cases; transferring the percentages to a small company is an estimate, not a promise [product].
- Verify recommendations with an A/B test on the same paid traffic as Vodafone, not by comparing month against month [11][product].

## Common mistakes
- Going by the Lighthouse score from a computer instead of field data from mobile [5].
- Expecting the result right away: field data is a rolling 28 days [5].
- Promising a jump in Google thanks to speed; Google does not state a weight and relevance comes first [6].
- Lazy-load on the main image or `fetchpriority="high"` on more than 1-2 images [7].
- A cookie bar, chat or promo banner inserted without reserved space (page jumping) [8].
- Looking for INP in Lighthouse; it isn't there, only TBT is [1].

## Sources
[1] Web Vitals, web.dev (Google), aktualizováno 31. 10. 2024, https://web.dev/articles/vitals, accessed 2026-12-16
[2] Defining the Core Web Vitals metrics thresholds, web.dev (Google), aktualizováno 7. 5. 2025, https://web.dev/articles/defining-core-web-vitals-thresholds, accessed 2026-12-16
[3] Interaction to Next Paint (INP), web.dev (Google), aktualizováno 2. 9. 2025, https://web.dev/articles/inp, accessed 2026-12-16
[4] Interaction to Next Paint becomes a Core Web Vital on March 12, web.dev (Google), bez data (2024), https://web.dev/blog/inp-cwv-march-12, accessed 2026-12-16
[5] Why lab and field data can be different, web.dev (Google), no date, https://web.dev/articles/lab-and-field-data-differences, accessed 2026-12-16
[6] Understanding page experience in Google Search results, Google Search Central, no date, https://developers.google.com/search/docs/appearance/page-experience, accessed 2026-12-16
[7] Optimize Largest Contentful Paint, web.dev (Google), aktualizováno 31. 3. 2025, https://web.dev/articles/optimize-lcp, accessed 2026-12-16
[8] Optimize Cumulative Layout Shift, web.dev (Google), aktualizováno 7. 2. 2025, https://web.dev/articles/optimize-cls, accessed 2026-12-16
[9] Loading Third-Party JavaScript, web.dev (Google), no date, https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript, accessed 2026-12-16
[10] Lazy load third-party resources with facades, Chrome for Developers (Google), no date, https://developer.chrome.com/docs/lighthouse/performance/third-party-facades, accessed 2026-12-16
[11] Případová studie Vodafone (LCP a prodeje), web.dev (Google), 17. 3. 2021, https://web.dev/case-studies/vodafone, accessed 2026-12-16
[12] Případová studie redBus (INP a prodeje), web.dev (Google), no date, https://web.dev/case-studies/redbus-inp, accessed 2026-12-16
