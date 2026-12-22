# Editing: clarity, length and repetition
Verified: 2026-12-16 · Valid for: 12 months · Sources: [1]-[7]
Context: applies to texts for the company owner (recommendations, summaries, decision materials). The rules come from an ISO standard and from English and EU handbooks; the sentence-length numbers are guidelines, not law (the Commission itself writes "advice, not rules" [4]). Does not apply to contracts and legal texts, where precision takes priority over brevity.

## Rules and procedures
- Reader first. ISO 24495-1 has four principles: the reader gets what they need (relevant), finds it easily (findable), understands it (understandable) and can use it (usable) [1].
- Main message at the start. ISO: put the most important message where the reader can easily find it, usually at the start [1]. GOV.UK: inverted pyramid, the sooner you get to the point, the better the chance the reader sees it; people read only 20-28% of the text on a page [2]. Commission: put the summary at the start, it is the first and sometimes the only part people read [4].
- Say it once. Do not repeat the summary in the first paragraph [2]. Write a long name out in full only once [4]. Keep one word for one thing, switching synonyms "for style" confuses the reader [4].
- Cut what adds nothing. For every section and word ask whether it is necessary; throw out phrases like "as is generally known" or "in my personal opinion" [4]. Leave out content the reader does not need, but do not hide or omit what they must know [1].
- Short sentences and paragraphs. Commission: average 20 words per sentence, add a short one now and then [4]. GOV.UK: split sentences over 25 words, paragraphs at most 5 sentences [3]. 🟡 from general knowledge, unverified: Czech has no articles, so the same sentence has roughly a fifth fewer words in Czech; a reasonable target is around 15-20 words.
- Active voice and verbs: write who does what [3][4][5]. Use verbs instead of nouns ("carry out an analysis of data" → "analyze data") [4][5]. Plain words instead of long, formal ones [3].
- Clear and concise paragraphs are a separate recommendation in ISO [1]. 🟡 from general knowledge, unverified: I did not find the specific rule "one paragraph = one idea" word for word in the verified sources.
- Measure length by machine, but as a signal, not a target. ISO explicitly says that clarity is judged by whether the reader uses the text, not by mechanical measures such as readability formulas [1]. A machine can count: total words against the limit, average sentence length, sentences over 25 words, paragraphs over 5 sentences [3][4].
- Language models tend toward length. GPT-4 as a grader prefers longer answers more than humans do, even when they are equally good [6]. Grading models are biased by order, length and by whether they wrote the text themselves [7].

## How the Reviewer uses this
- Check 6, conclusion first: the first sentence of the output is the conclusion or recommendation. If the conclusion is at the bottom, it moves it to the top (that is form) [1][2][4].
- Length: a script counts the lines and sends the count along with the cap. Over the limit it cuts repetition and filler; if that is not enough, it returns the role, because further cutting already touches content [1][4].
- Repetition: it looks for sentences that say the same thing (a summary repeated in the body, a conclusion repeated at the end "just in case"). It keeps the first occurrence and cuts the others [2].
- Filler: it cuts phrases with no meaning and openers like "it is important to mention that"; it splits sentences over 25 words if that does not change the meaning [3][4].
- Boundary between form and content: shortening, merging duplicates, moving the conclusion to the top, splitting a sentence, unifying terms = form, it does it itself. Changing a recommendation, number, responsibility or deadline, or dropping a caveat or risk = content, it returns the role [1].
- It does not treat a longer output as more thorough. It judges by checklist, not by impression, because models (itself included) overrate length [6][7].
- It unifies terms: when a role alternates "churn", "attrition rate" and "loss" for the same thing, it keeps one word [4].

## Common mistakes
- Cutting so that a caveat, risk or condition the owner needs to know disappears [1].
- Chasing a readability score or treating 20 words as a hard limit [1][4].
- Repeating the conclusion at the end of the text "just in case" [2].
- Alternating synonyms for one thing for "nicer style" [4].
- Letting passive voice and nouns pass where "who does what" should stand [3][5].
- Letting a long output through because it "looks thorough" [6][7].

## Sources
[1] ISO 24495-1:2023 Plain language, Part 1: Governing principles and guidelines, ISO/TC 37, 2023, https://www.iso.org/standard/78907.html, accessed 2026-12-16 (the ISO page returns 403 to robots; I verified the abstract at https://committee.iso.org/standard/78907.html, the principles and introduction in the public preview of the FDIS draft at standards.iteh.ai; the full final text is paid)
[2] Writing guidelines: clear structure, GOV.UK (Government Digital Service), no date, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/, accessed 2026-12-16
[3] Writing guidelines: clear language, GOV.UK (Government Digital Service), no date, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/, accessed 2026-12-16
[4] How to write clearly, Evropská komise, Generální ředitelství pro překlady, Úřad pro publikace EU, 2011 (EN, ISBN 978-92-79-16957-1; Czech edition "Jak psát srozumitelně" 2023), https://op.europa.eu/en/publication-detail/-/publication/725b7eb0-d92e-11e5-8fea-01aa75ed71a1, Czech edition https://op.europa.eu/en/publication-detail/-/publication/ad1fa7d6-6f00-11ee-9220-01aa75ed71a1/language-cs, accessed 2026-12-16
[5] Plain language guide series: Writing for understanding, Digital.gov (U.S. General Services Administration; plainlanguage.gov redirects here), no date, https://digital.gov/guides/plain-language/writing, accessed 2026-12-16
[6] Verbosity Bias in Preference Labeling by Large Language Models, K. Saito, A. Wachi, K. Wataoka, Y. Akimoto, 2023 (arXiv), https://arxiv.org/abs/2310.10076, accessed 2026-12-16
[7] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, L. Zheng et al., 2023 (NeurIPS 2023 Datasets and Benchmarks), https://arxiv.org/abs/2306.05685, accessed 2026-12-16
