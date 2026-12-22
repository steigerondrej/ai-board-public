# Knowledge standard

What every role's handbook must look like so it can be relied on, and how it is kept up to date.

## Source hierarchy

| Level | What | Example | May stand alone? |
|---|---|---|---|
| **1. Primary** | Official platform documentation, law, decree, regulator, standard | Google Ads Help, Meta Business Help, the VAT Act (zakonyprolidi.cz), ČNB, ČSÚ | Yes |
| **2. Professional practice** | Recognized practitioners and professional books with a named author, studies with a methodology | A book or article by a specific author, a benchmark with a stated sample | Yes, with author and year |
| **2. Academic research** | University research with a methodology: mainly **MIT** (Sloan School of Management and MIT Sloan Management Review, Initiative on the Digital Economy, Center for Information Systems Research, CSAIL), also Stanford, Harvard Business School | Studies on the impact of AI on work, on pricing, on managing teams | Yes, with sample and context; one study is not a rule |
| **2. Open libraries** | Public collections of skills and playbooks for AI agents (MIT and similar licenses) | Collections of marketing, product and finance skills | Yes, with the context they were written for; verify any claim that changes a decision against level 1 |
| **3. General model knowledge** | What the model knows on its own | | Only marked "🟡 from general knowledge, unverified" |
| **Forbidden** | Wikipedia, anonymous blogs with no author, vendors' marketing texts passed off as facts | | No |

## Handbook chapter

Every chapter in `roles/<role>/knowledge/` has a header:

```
# <Topic>
Verified: YYYY-MM-DD · Valid for: 3 / 6 / 12 months · Sources: [1], [2]
Context: who it applies to (B2C, B2B, hiring people, small company…) and when it does not apply
```

- **Validity** depends on how fast the field moves: ad platforms 3 months, marketing practices 6 months, taxes and law 12 months or until the next amendment.
- **Context** is mandatory. Advice for B2B SaaS and advice for hiring part-timers can directly exclude each other.
- Every claim that could change a decision carries its source number.
- At the end of the chapter, **"Common mistakes"** ("Časté chyby"): what people (and models) get wrong in the field. Exam questions are written from them.

## How a role improves its knowledge

The rhythm, the Researcher and the whole learning round: [learning.md](learning.md). In short:

Every role has `roles/<role>/sources.md`: where news appears in its field (a platform changelog, an official blog, the statute book, a professional source). The role:

1. **While working:** when it runs into a chapter past its validity, or a question the handbook does not cover, it checks `sources.md` on the web and states in its output that this was a check outside the handbook.
2. **Proposes a change:** to `roles/<role>/proposals/YYYY-MM-DD_tema.md` (what to change, source, why). It does not rewrite the handbook itself.
3. **The Librarian** goes through the proposals and chapters past validity once a week, prepares the handbook change and runs the role's exam. If it passes, the change goes live and is recorded in `changelog.md`. If it fails, the old version stays.

## Role card

Every role (board member, specialist, independent roles and services) has `roles/<role>/card.md`: an overview of the principles it uses, each with its source and chapter, separately the product's own rules (which are not sources but our decisions) and a list of unverified claims. The card is readable by a person with no knowledge of AI. A role does not go to the exam without a card. The Librarian updates it with every handbook change.

In operation it works in two ways:
- **In the output:** every recommendation cites the principle and source ("according to RAPID every decision has one decider [Bain 2023]").
- **On the card:** the owner can look up at any time where the role draws from and what is only our assumption.

## Company lessons live elsewhere

What a specific company has learned (its audit, its mistakes, its rejected decisions) does not belong in the role's handbook but in `<company>/lessons/` (one file per lesson, a "Applies to roles" line; index in `lessons/README.md`). The handbook is the same for all companies. When the same lesson repeats across several companies, the Librarian proposes moving it into the handbook as a general rule.
