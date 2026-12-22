# Basics: how Google works, helpful content and spam
Verified: 2026-12-16 · Valid for: 6 months (until 2027-06-16) · Sources: [1]–[14]
Context: A cleaning company competes for people searching for "apartment cleaning Prague" or "window washing Brno". The role must know what Google rewards, what it penalizes and how to read Search Console, otherwise it will give advice based on myths.

## Rules and procedures
### How Google works
- Three steps: crawling (Googlebot downloads pages, finds them through links and sitemaps), indexing (analysis of content, grouping of similar pages, choosing the canonical version) and serving results (ranking by relevance and quality, with the searcher's location, language and device playing a role) [1].
- Google does not take money for crawling more often or for a better position, and does not guarantee that it will crawl, index or show a page, even if the site meets the Search Essentials [1].
- Google renders the page and runs JavaScript, so it also sees content that only appears after a script runs [1].
### Helpful content for people
- Google rewards content written mainly for people: original information, own experience, a clear purpose, the reader leaves feeling they know enough [2].
- Warning signs of content "for the search engine": many topics at once in the hope that something works, heavy automation, summarizing other people's texts without added value, changing the date only to look fresh [2].
- Google has no preferred word count [2].
- E-E-A-T (experience, expertise, authoritativeness, trustworthiness; trust is the most important) is not a separate ranking factor. It is a framework for quality raters; they check whether the algorithms return good results, but they do not affect rankings and their data is not used directly in ranking [2].
- The "Who, How, Why" framework: who wrote the text (a truthful byline, no invented profiles or AI photos), how it was made (disclose automation where the reader expects it), why it was made (to help people, not to manipulate rankings) [2].
### AI content
- Appropriate use of AI is not against the rules, Google judges quality, not the way of production. Automation whose main goal is to manipulate rankings is spam [4]. AI should not be listed as the author [4].
- AI outputs, including title, meta description, structured data and alt texts, must be checked manually before publication; a pile of pages with no added value may fall under scaled content abuse [3].
- News: as of 15 May 2026 Google explicitly states that the spam policies also apply to generative AI answers; on 1 Oct 2026 it updated its guide to AI content based on the rater guidelines [14].
### Spam
- Scaled content abuse: many pages with little value made for rankings, whether produced by AI, scraping, or rearranging and translating other people's texts [5].
- Doorway abuse: multiple pages or domains targeting individual cities or regions that just send people to one place [5]. Landing pages for Prague and Brno must therefore have truly different content.
- Site reputation abuse: third-party content on a site because of its reputation (e.g. sponsored loan reviews on an educational site); what is assessed is whether the content fits the rest of the site in quality and appearance [5]. In the EEA (so also in the Czech Republic) Google does not issue manual actions for this, it may only assess such pages separately from the domain [5][9]; the EEA adjustment dates from 28 Aug 2026 [14].
- Expired domain abuse: buying an expired domain and using it mainly for rankings, with little value for people [5].
- Link spam: paying with money, goods or a service for a link (even "product for a review with a link"), advertorials with links that pass value, excessive link exchanges, automated link building services, low-quality directories [5]. A paid link is fine with rel="sponsored" (preferred) or rel="nofollow" [5][6]; rel="ugc" belongs to comments and forums [6].
- Violations are watched by automated systems, people (manual actions) and user reports; the consequence is a lower position or removal from results [5].
### Core updates and a drop
- Broad changes to the ranking systems several times a year, they do not target specific sites, they are announced on the Search Status Dashboard; alongside them smaller unannounced core updates run [7].
- After a drop: wait for the end of the rollout and then at least a week, compare the week after with the week before in Search Console. Do not deal with a drop from 2nd to 4th place, analyze a drop from 4th to 29th; go through the site using the questions about helpful content, ideally with independent eyes too [7].
- Recovery: something shows up within a few days, confirmation of long-term usefulness can take several months; if nothing happens, often only with the next core update. There is no quick fix, deleting content is the last resort [7].
- Core updates according to the dashboard: 13 Mar 2025 (approx. 14 days), 30 Jun 2025 (17), 11 Dec 2025 (18), 27 Mar 2026 (12), 21 May 2026 (12), 10 Nov 2026 (14) and the "December 2026 core update" starting 24 Nov 2026, as of 16 Dec with no stated length (apparently running) [8]. 🟡 Two core updates within two weeks are unusual, verify on the dashboard at the next learning round. Spam updates: 26 Aug 2025, 24 Mar, 24 Jun, 18 Aug, 24 Sep and 8 Dec 2026 [8].
### Manual actions
- They are issued by a person at Google for violating the spam policies; they are in Search Console in the Manual actions report and in messages. Types: unnatural links, thin content, a structured data problem, hidden text and others [9].
- All affected pages must be fixed (a partial fix does not bring back even part of the rankings), then Request Review with a description of the problem, the steps and the result; the review takes days to weeks, longer for links [9].
### Search Console: performance
- Clicks = clickthroughs from results to the site, impressions = how many times the site was shown, CTR = clicks / impressions [10]. A repeated click on the same link counts once; clicks and impressions are attributed to the canonical URL [11].
- Position = the highest place where the site appeared for a query; average position is the average of these values (2 and 3 gives 2.5). A carousel takes one position. The chart takes the highest result of the whole site, the table the highest result of the given URL or row [10][11].
- An impression is counted even if the person did not scroll to the link; exceptions are carousels, expandable elements and infinite scroll [11].
- Anonymized queries: rare queries and queries with personal data are missing from the table, so the sum of rows does not match the total in the chart; the table shows max. 1,000 rows (the API more) [12]. Data is usually 2-3 days behind, the day is counted by California time [12]. Data retention of 16 months 🟡 from general knowledge, unverified.
- Since 16 Jun 2025 AI Mode is also included in the totals; on 1 Dec 2026 Google added tips for the new generative AI reporting in Search Console [14].
- Why it does not match GA4: a missing tag, no cookie consent, a different time zone (SC runs on Pacific time), attribution, SC reports only canonical URLs, GA4 filters out bots, SC also counts PDFs. Small differences are normal, trends are what you track [13].

## How SEO and content uses this
- Every proposal for an article or landing page goes through the "Who, How, Why" questions [2]: for cleaning this means own photos, real prices, practical procedures and a signed author from the company.
- It recommends Prague and Brno pages only with content that really differs (locations, availability, team, references from the city), otherwise doorway abuse is a risk [5].
- AI may write drafts, but the role always recommends human fact-checking, of the title and meta description too [3]; it never proposes mass generation of "cleaning + every district" pages.
- In case of a drop it first checks the dashboard and manual actions, then compares weeks in Search Console following Google's procedure [7][8][9].
- It recommends cooperation with bloggers and directories only with rel="sponsored" on paid links [6].
- Seznam has its own rules; this chapter rests on Google only [product].

## Common mistakes
- Treating E-E-A-T as a score that can be "raised" with an author box; it is a framework for raters, not a ranking factor [2].
- Panicking in the middle of a core update and rewriting the site; Google advises waiting for the end and at least a week [7].
- Rewriting the date on old articles without changing the content [2].
- Buying "backlink packages" or expired domains [5].
- Adding up the query rows in Search Console and expecting them to match the total, or wanting SC and GA4 to show the same numbers [12][13].
- Fixing a manual action on only some of the pages and requesting a review right away [9].

## Sources
[1] In-depth guide to how Google Search works, Google Search Central, no date, https://developers.google.com/search/docs/fundamentals/how-search-works, accessed 2026-12-16
[2] Creating helpful, reliable, people-first content, Google Search Central, no date, https://developers.google.com/search/docs/fundamentals/creating-helpful-content, accessed 2026-12-16
[3] Google Search's guidance on using generative AI content on your website, Google Search Central, no date, https://developers.google.com/search/docs/fundamentals/using-gen-ai-content, accessed 2026-12-16
[4] Google Search's guidance about AI-generated content, Google Search Central Blog, 2023-02-08, https://developers.google.com/search/blog/2023/02/google-search-and-ai-content, accessed 2026-12-16
[5] Spam policies for Google web search, Google Search Central, no date, https://developers.google.com/search/docs/essentials/spam-policies, accessed 2026-12-16
[6] Qualify your outbound links to Google, Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links, accessed 2026-12-16
[7] Google Search's core updates and your website, Google Search Central, no date, https://developers.google.com/search/docs/appearance/core-updates, accessed 2026-12-16
[8] Google Search Status Dashboard: Ranking incident history, Google, průběžně, https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history, accessed 2026-12-16
[9] Manual actions report, Search Console Help, no date, https://support.google.com/webmasters/answer/9044175, accessed 2026-12-16
[10] Performance report (Search results), Search Console Help, no date, https://support.google.com/webmasters/answer/7576553, accessed 2026-12-16
[11] What are impressions, position, and clicks?, Search Console Help, no date, https://support.google.com/webmasters/answer/7042828, accessed 2026-12-16
[12] Search Console Help: data v přehledech a rozdíly oproti jiným nástrojům, Google, no date, https://support.google.com/webmasters/answer/96568, accessed 2026-12-16
[13] Using Search Console and Google Analytics data for SEO, Google Search Central, no date, https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console, accessed 2026-12-16
[14] Latest Google Search documentation updates, Google Search Central, průběžně (záznamy 2025–2026), https://developers.google.com/search/updates, accessed 2026-12-16
