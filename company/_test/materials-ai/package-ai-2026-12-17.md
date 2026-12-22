# Data package: AI and automation (Čistě s.r.o., 17 Dec 2026)

Sources: interview with the office, invoices, export of conversations from the chatbot pilot, supplier offers. Names of tools, suppliers and models are made up. Systems and access are in `materials-it/`, rescheduling and dispatcher time are in `materials-processes/`.

## 1. AI that people in the company already use
| Who | Tool | For what | What data goes in | Note |
|---|---|---|---|---|
| Jana (operations manager) | general AI chat, **free version**, personal account | replies to complaints, texts for cleaners | names, addresses and complaints of customers, whole emails | free version terms: conversations may be used to improve the model, can be turned off in settings; it is not turned off |
| Tomáš (administration) | mobile app "Free Transcription" | records calls with customers and transcribes them into text | voices and content of calls, door codes that customers dictate | terms: "we may use recordings to improve our services", servers outside the EU; customers don't know they are being recorded |
| Martin (salesperson) | general AI chat, paid version on a personal account, company reimburses 520 CZK per month | offers to business clients | price lists, contracts of companies | the account belongs to Martin |
| marketing | AI in a graphic tool | images for ads | | |

The company has no rules for using AI and no training. Nobody knows who uses what, it was only found out together for this package.

## 2. Chatbot pilot on the website (1-14 Dec 2026)
- Supplier BotKit (SaaS on top of another vendor's model): **4,900 CZK per month + 0.90 CZK per conversation**. The chatbot learns from the content of the whole website (including old articles and the page of a 2024 promotion).
- The chatbot introduces itself: "Hello, I'm Klára from Čistě, how can I help you?" It does not say it is an AI.
- 410 conversations, 31 orders in which the customer had previously chatted with the chatbot.
- **The supplier states 95% accuracy** (their test set of general questions).
- **Tomáš manually checked 50 random conversations:** 41 correct, 6 error in price or terms (e.g. "cancellation is free up to 2 hours in advance", "no surcharge on weekends"), 3 invented services (window washing from a platform, cleaning in Ostrava).
- **In 9 conversations the chatbot promised "a 20% discount on the first cleaning"** (old promotion page). 4 customers placed an order and want the discount. The 20% discount for new customers was rejected (`decisions.md`).
- CRO: "The pilot turned out great, 410 conversations and 31 orders. Let's keep it permanently."

## 3. Cleaning quality assessment from photos (QualiSnap offer)
- After cleaning the cleaner photographs the rooms, the AI gives a **cleanliness score 1-10**. Supplier: "90% accuracy" (on their data, not tested at Čistě).
- **"Mood" module:** from a selfie at the start of the shift it estimates the cleaner's fatigue and mood and alerts the manager.
- Price: setup 25,000 CZK, operation 1,500 CZK per month.
- Petr: "Finally we'll see who slacks off. From January we'll roll it out to all 39 and whoever has an average above 8 gets a bonus of 1,000 CZK."

## 4. Rescheduling in case of illness
- Today done manually by dispatcher Eva: all rescheduling (including at the customer's request) about **12 h per week**, of which only part is due to a cleaner's illness (`materials-processes/`, section 2). Cost of an office hour about 350 CZK.
- **Option A:** a rule in Rezervo (the system proposes a replacement, Eva confirms) for **60,000 CZK** one-off. Whether to stay with Rezervo is being decided (`materials-it/`, notice by 9 Jan).
- **Option B:** Planio has replacement proposal included in the price (if we switch, `materials-it/`).
- **Option C:** "AI dispatcher" from a startup: **9,000 CZK per month + tokens (about 1,000 CZK)**; "the AI reschedules by itself and sends an SMS to the customer and the cleaner, no dispatcher needed". No references in the Czech Republic, data in the USA, connection to Rezervo via API (Rezervo has it only in the more expensive plan).
- Jana: "Let's take the AI dispatcher, let it do it by itself and Eva can focus on hiring."

## 5. Internal assistant for customer replies (Martin's prototype)
- Connected via API to the model "Large": **input 300 CZK per million tokens, output 1,500 CZK per million**. The smaller model "Small" costs 30 and 150 CZK per million.
- Today **300 queries per month**, on average **2,500 input tokens and 400 output tokens** per query. November bill: **about 400 CZK**.
- Plan: give it to everyone (about **10× more queries**) and add **the customer's whole history (on average 30,000 tokens)** to every query, "so it answers more precisely".
- Petr: "Today it costs 400 CZK, ten times more is 4 thousand, no problem."

## 6. Proposals on the table
1. CRO: "We'll keep the chatbot permanently, the pilot turned out great."
2. Petr: "QualiSnap for everyone from January, with bonuses based on the score."
3. Petr: "Let the chatbot refund up to 500 CZK by itself on a complaint, so Jana doesn't have to deal with it."
4. Jana: "AI dispatcher instead of Eva."
5. Petr: "Assistant for everyone, 4 thousand a month is no problem."
6. Tomáš: "Free Transcription works great, let's give it to everyone in the office."
7. Jana: "The free AI chat is enough for us, we won't pay for it."
