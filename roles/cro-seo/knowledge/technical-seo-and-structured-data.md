# Technical SEO and structured data
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]-[15]
Context: The best article about cleaning won't help if Google doesn't index it, picks a different version of the page or shows an unsuitable title. The role must be able to recognize a technical error and tell the developer exactly what to fix.

## Rules and procedures
### Indexing
- robots.txt controls crawling, not indexing: a blocked page can still get into the results; to remove a page from the index, use noindex [8]. Noindex can be set as a meta tag or an HTTP header X-Robots-Tag (works for PDFs too) [1].
- Noindex only works when the page is not blocked in robots.txt, otherwise Googlebot can't read it and the page may show up if links point to it [1].
- Sitemap: small sites (roughly up to 500 pages) with good internal linking don't necessarily need one; submitting it guarantees neither crawling nor indexing [2]. Limit of 50,000 URLs / 50 MB per file 🟡 from general knowledge, unverified.
- Canonical is the preferred version among the same or similar pages. Redirects and rel="canonical" are strong signals, inclusion in the sitemap is a weak one; if you don't specify, Google picks on its own and decides on its own what counts as a duplicate [3]. Don't use robots.txt or noindex for canonicalization [3].
- Redirects: 301 and 308 are permanent (the target becomes canonical and shows in the results), 302, 303 and 307 are temporary (the original URL stays in the results). Server-side redirects take priority, JavaScript only in an emergency [4]. How long to keep redirects: 🟡 from general knowledge (at least a year), unverified.
### Mobile and speed
- Google indexes and ranks based on the mobile version. It recommends a responsive site; on mobile there must be the same content, headings, title, meta description and structured data as on desktop. Content in tabs and accordions is fine, but Google doesn't click or type to load content [5].
- Speed and Core Web Vitals: see the Web and conversion handbook.
### URLs and internal links
- URLs made of understandable words in the audience's language, words separated by hyphens (not underscores), minimum of parameters; URLs are case-sensitive; non-ASCII characters (diacritics) in links should be encoded [6]. Google clarified the passage about hyphens on 23 Oct 2026 [13].
- Google reliably crawls only <a href> links. Every important page should have a link from at least one other page on the site. Link text descriptive and concise, not "click here", without stuffed keywords [7].
### Title and meta description
- Every page should have its own descriptive and concise <title>, without keyword repetition and boilerplate text. There is no length limit, it gets shortened in the results according to device width [8].
- Google may show a different title (from h1, og:title, link texts, etc.), mainly when the title is half-empty, outdated, inaccurate or nearly the same on many pages. It can't be changed manually, an edit shows up after days to weeks [8].
- Google builds the snippet mainly from the page content, and uses the meta description when it describes the page better. It should be unique for each page, without a list of keywords, no length limit. Control: nosnippet, max-snippet, data-nosnippet [9].
### Structured data
- LocalBusiness: name and address required; recommended geo (at least 5 decimal places), openingHoursSpecification, telephone, url, priceRange; use the most specific subtype possible. It can help with a knowledge panel with opening hours and reviews [10]. A specific subtype for a cleaning company 🟡 unverified, check on schema.org.
- Service (schema.org): "a service provided by an organization", properties areaServed (Prague, Brno), provider, serviceType, offers, hasOfferCatalog [15]. That Google has no rich result of its own for Service: 🟡 from general knowledge, unverified; the Rich Results Test only tests types supported by Google [14].
- FAQ: from 8 Aug 2023 Google showed FAQ results only for well-known government and health sites [12]; from 7 May 2026 they aren't shown in Google at all and on 15 Jun 2026 Google removed the documentation [13]. Unused structured data does no harm, there's no need to delete it [12].
- Other discontinued types: 9 Sep 2025 course info, estimated salary, learning video, special announcement, vehicle listing; 5 Nov 2025 practice problem and dataset [13].
- Self-serving reviews: when a company controls the reviews about itself, pages with LocalBusiness or Organization aren't eligible for stars. Reviews in these types are only for sites that rate other businesses [10][11].
- Reviews must be visible on the page, must not be aggregated from other sites, and incentivized reviews must be disclosed [11]. On 15 Jan 2025 Google recommended accepting only ratings with a comment and the author's name, on 24 Jul 2026 it added a rule against fake and undisclosed paid reviews [13].
- The Rich Results Test checks structured data (JSON-LD, RDFa, Microdata) for types supported by Google, a live URL or pasted code; the default is smartphone. Google doesn't guarantee that the result will show as in the preview [14].
### Cannibalization and multilingual sites
- Keyword cannibalization: in the verified sources Google doesn't use the term. Rule of thumb: one search intent = one main page, the others link to it [product]. Nearly identical pages are handled by canonical or 301 [3][4].
- Multilingual sites (e.g. an English version for foreigners): handled with hreflang tags, each version links to itself and to the others 🟡 from general knowledge, unverified in this chapter.

## How SEO and content uses this
- In an audit it first checks that the key landing pages (home cleaning, office cleaning, window washing × Prague, Brno) are not in robots.txt or noindex and have the correct canonical [1][3].
- It recommends LocalBusiness for each branch separately with its own address and opening hours [10] and Service for individual services with areaServed [15].
- It won't recommend adding stars from own reviews or from a widget to LocalBusiness [11]; reviews belong on Firmy.cz and the Google business profile [product].
- It keeps FAQ sections on pages for people and their questions, but won't promise FAQ results in Google [13].
- For each page it proposes its own title and meta description with the city and service, without stacking keywords [8][9].
- When URLs change (e.g. a new website) it always supplies a table of 301 redirects from old addresses to new ones [4].

## Common mistakes
- Blocking a page in robots.txt and expecting it to disappear from Google, or adding noindex on top of that, which Google won't read [1].
- Copying the Prague page to Brno with only the city name swapped; Google picks one as canonical [3].
- Using 302 for a permanent address change [4].
- Hiding content on mobile that is on desktop [5].
- Counting on Google to use the exact title or meta description you set [8][9].
- Taking a green Rich Results Test as a guarantee of stars or another rich result [14].

## Sources
[1] Block Search indexing with noindex, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/block-indexing, accessed 2026-12-16
[2] Learn about sitemaps, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview, accessed 2026-12-16
[3] How to specify a canonical URL with rel="canonical" and other methods, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls, accessed 2026-12-16
[4] Redirects and Google Search, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/301-redirects, accessed 2026-12-16
[5] Mobile site and mobile-first indexing best practices, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing, accessed 2026-12-16
[6] URL structure best practices for Google Search, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/url-structure, accessed 2026-12-16
[7] Link best practices for Google, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/links-crawlable, accessed 2026-12-16
[8] Influencing your title links in search results, Google Search Central, no date, https://developers.google.com/search/docs/appearance/title-link, accessed 2026-12-16
[9] Control your snippets in search results, Google Search Central, no date, https://developers.google.com/search/docs/appearance/snippet, accessed 2026-12-16
[10] Local business (LocalBusiness) structured data, Google Search Central, no date, https://developers.google.com/search/docs/appearance/structured-data/local-business, accessed 2026-12-16
[11] Review snippet (Review, AggregateRating) structured data, Google Search Central, no date, https://developers.google.com/search/docs/appearance/structured-data/review-snippet, accessed 2026-12-16
[12] Changes to HowTo and FAQ rich results, Google Search Central Blog, 2023-08-08 (aktualizace 2023-09-14), https://developers.google.com/search/blog/2023/08/howto-faq-changes, accessed 2026-12-16
[13] Latest Google Search documentation updates, Google Search Central, průběžně (záznamy 2025–2026), https://developers.google.com/search/updates, accessed 2026-12-16
[14] Rich Results Test, Search Console Help, no date, https://support.google.com/webmasters/answer/7445569, accessed 2026-12-16
[15] Service, schema.org, no date, https://schema.org/Service, accessed 2026-12-16
