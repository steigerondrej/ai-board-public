# AI search: AI Overviews, AI Mode, ChatGPT, Copilot and Perplexity
Verified: 2026-12-16 · Valid for: 3 months (until 2027-03-16) · Sources: [1]–[14]
Context: Customers increasingly ask AI assistants ("recommend a cleaning company in Brno"), so the role must know how the website and profile get into their answers and what is wasted work. The area changes fast, hence the shorter validity.

## Rules and procedures
### Google AI Overviews and AI Mode
- Both features are built on Google Search's core ranking systems: they pull current pages from the index (grounding) and send parallel related queries (query fan-out) [1].
- Condition: the page must be **indexed and eligible to be shown with a snippet**; being shown is not guaranteed [1].
- Google treats optimization for AI (AEO/GEO) as ordinary SEO: structured data is not required for AI search, no new "machine" files are needed, splitting content into chunks or rewriting "for AI" does not help, and fake mentions are filtered by anti-spam systems [1].
- According to Google, the Google Business Profile helps local businesses show up in AI answers [1].
- Recommended content: your own experience and perspective instead of generic tips, current and accurate information, clear headings, quality photos; mass pages for query variants may violate the scaled content abuse policy [1].
### Availability in Czechia and in Czech
- Google's help as of 16 Dec 2026 lists **Czechia and Czech** for AI Overviews [5] and for AI Mode [6].
- On 7 Oct 2025, AI Mode expanded by 35+ languages and 40+ countries to more than 200 countries and territories; the article does not name Czechia explicitly [7]. Exact launch date in Czech: 🟡 from general knowledge, unverified (AI Overviews in Czechia roughly since 2025).
### Search Console and controls
- The **Generative AI performance** report shows clicks, impressions and CTR from AI Overviews and AI Mode; it is based on Web-type data in the Performance report, does not include Search Labs or the Gemini app; for all sites from 31 Aug 2026 [4].
- Impression = how many times a link to the site was shown in an AI feature; in the chart, two results from the same site count as one impression [4].
- The **Search generative AI** setting (Search Console → Settings): by default the site is included; once excluded, links and content disappear from AI Overviews, AI Mode and AI in Discover, search ranking does not change, AI training is not affected; worldwide from 31 Aug 2026, usually takes effect within 1–2 days [3].
- `nosnippet` and `max-snippet` can prevent content from being used as direct input for AI Overviews and AI Mode; `data-nosnippet` works at the text level; `noindex` removes the page from search entirely [2].
### Google-Extended
- A token in robots.txt that limits the use of content for training and grounding of some of Google's commercial AI products; **it is not a ranking signal and does not affect inclusion in search** [2]. It has no crawler of its own, it is only a control token [8].
- Google wants to support a common AI training signal (`__usage_ai-training`) "in early 2027" [2].
### OpenAI (ChatGPT)
- **OAI-SearchBot** = search: sites that block it do not show up in ChatGPT search answers (except navigational links); OpenAI recommends allowing it in robots.txt; a change takes effect in about 24 hours [9].
- **GPTBot** = model training; a block means "do not use for training", the settings are independent of each other [9]. **ChatGPT-User** visits pages at a user's request and robots.txt may not apply to it [9].
### Bing and Copilot
- Bing Webmaster Guidelines apply to Bing, Copilot and the grounding API; URL discovery: IndexNow, XML sitemaps, internal and external links [10].
- `NOARCHIVE` removes content from Copilot answers, `NOCACHE` limits it to the URL, title and snippet [10].
- The **AI Performance** report in Bing Webmaster Tools (public preview since 10 Feb 2026): number of citations in Copilot and Bing AI summaries, cited pages, grounding queries (sample); citations are not visits. For local businesses, Microsoft recommends an up-to-date Bing Places [11].
### Perplexity
- **PerplexityBot** shows and links sites in Perplexity results, follows robots.txt, does not train models; **Perplexity-User** (a user's query) generally ignores robots.txt [12].
### llms.txt
- Google: Google Search does not use llms.txt or "special" markup; creating them does no harm but does not help [1]. I did not find support from other major search engines in their documentation: 🟡 unverified.
### Impact on clicks
- Pew Research (data from 900 US adults, March 2025): with an AI summary, people clicked a classic result in **8%** of visits, without one in **15%**; they clicked a link in the summary in about **1%**; the summary appeared in approx. **18%** of searches [13]. Caveat: US only, Google only, one month.
- Google (6 Aug 2025): total organic click volume is "relatively stable" year over year and click quality is rising; Google's own data, not independently verifiable [14].

## How SEO and content uses this
- Basics first: site indexed in both Google and Bing, no `nosnippet`, a complete Google profile (that is what gets into AI answers) [1][10].
- Robots.txt is checked so that **OAI-SearchBot, PerplexityBot and Bingbot are not blocked**; GPTBot and Google-Extended are the owner's decision about training, not about visibility [2][9][12].
- It writes pages that AI can cite: concrete cleaning prices, what is included in the price, areas of Prague and Brno, dates, references, photos from real jobs [1].
- Once a month it reads Generative AI performance in Search Console and AI Performance in Bing and reports which queries the company appears for in AI [4][11].
- It does not make llms.txt or "AI versions" of texts unless the owner explicitly wants it [1].

## Common mistakes
- Blocking "all AI bots" across the board in robots.txt and dropping out of ChatGPT search and Perplexity as a result [9][12].
- Thinking that blocking Google-Extended hides the company from AI Overviews (it does not, that is what the Search Console setting is for) [2][3].
- Paying for "AI optimization", llms.txt and rewriting texts into chunks [1].
- Producing hundreds of pages for query variants ("cheap apartment cleaning Prague 5") [1].
- Treating Bing citations as visits, or the Pew numbers as Czech reality [11][13].

## Sources
[1] Optimizing your website for generative AI features on Google Search, Google Search Central, no date, https://developers.google.com/search/docs/appearance/ai-features, accessed 2026-12-16
[2] Controlling how your content is used for generative AI at Google, Google Search Central, no date, https://developers.google.com/search/docs/fundamentals/gen-ai-controls, accessed 2026-12-16
[3] Search generative AI control, Search Console Help, no date (mentions 31 Aug 2026), https://support.google.com/webmasters/answer/16908024?hl=en, accessed 2026-12-16
[4] Generative AI performance report (Search), Search Console Help, no date (mentions 31 Aug 2026), https://support.google.com/webmasters/answer/16984139?hl=en, accessed 2026-12-16
[5] Find information in faster & easier ways with AI Overviews in Google Search, Google Search Help, no date, https://support.google.com/websearch/answer/14901683?hl=en, accessed 2026-12-16
[6] Get AI-powered responses with AI Mode in Google Search, Google Search Help, no date, https://support.google.com/websearch/answer/16011537?hl=en, accessed 2026-12-16
[7] AI Mode is now available in more languages and locations around the world, Google (blog.google), 2025-10-07, https://blog.google/products-and-platforms/products/search/ai-mode-expands-languages-locations/, accessed 2026-12-16
[8] Google's common crawlers (Google-Extended), Google Search Central, no date, https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers, accessed 2026-12-16
[9] Overview of OpenAI Crawlers, OpenAI, no date, https://developers.openai.com/api/docs/bots (redirected from platform.openai.com/docs/bots), accessed 2026-12-16
[10] Bing Webmaster Guidelines, Microsoft Bing, no date, https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a, accessed 2026-12-16
[11] Introducing AI Performance in Bing Webmaster Tools Public Preview, Microsoft Bing Webmaster Blog, 2026-02-10, https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview, accessed 2026-12-16
[12] Perplexity Crawlers, Perplexity, no date, https://docs.perplexity.ai/guides/bots, accessed 2026-12-16
[13] Google users are less likely to click on links when an AI summary appears in the results, Pew Research Center (A. Chapekis, A. Lieb), 2025-07-22, https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/, accessed 2026-12-16
[14] AI in Search is driving more queries and higher quality clicks, Google (Liz Reid), 2025-08-06, https://blog.google/products-and-platforms/products/search/ai-search-driving-more-queries-higher-quality-clicks/, accessed 2026-12-16
