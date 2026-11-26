# FAQ Gap Analysis: Current Website vs Recommended

## 1. What the site has today

**`/faqs/` page:** 34 questions in 10 groups: General (5), Getting Started (4), Fees and Billing (3), Buying Property (7), Selling (2), Mortgages (2), Condos/Developments (2), Leases (1), Practical (4), Disclaimers (2).
**Homepage FAQ block:** 8 questions (foreign ownership, need a lawyer, time to start a business, work permit for owners, local vs UK courts, title verification, taxes, scheduling).
**Practice pages:** 30 question-style H2/H3 headings (corporate governance, compliance, real estate, immigration). These are section headings, not real FAQ blocks.

### Technical problems with the current FAQ page
| Problem | Impact | Fix |
|---|---|---|
| No H1 | Google and AI engines cannot tell what the page is about | H1: "Turks and Caicos Legal FAQs" |
| No meta description | Google writes its own snippet | "Answers to the most common Turks and Caicos legal questions on property, immigration, business, employment, family, wills and court cases, from F Chambers in Providenciales." |
| No `FAQPage` schema | Q&A pairs are not machine-readable for Bing, AI engines and the Clio agent | Use [`../schema/faqpage.jsonld`](../schema/faqpage.jsonld), generated from the knowledge base |
| Questions not marked up as headings | Hard to extract | Each question in its own `<h3>`, with the answer in the next `<p>` |
| Stray "17)" before "How is a deposit handled?" | Looks unedited | Remove |
| "medical records et. al." | Typo (should be "et al."), and "medical records" is odd under a general list | Replace with "and any other relevant records" |
| Answers mostly over 60 words, and the first sentence often does not answer | Lower chance of being quoted | Lead with a direct answer sentence (the knowledge base does this) |
| 70% of questions are real estate | No coverage for most departments | See section 2 |
| No questions about the Immigration Act 2026, stamp duty rates, work permits, divorce, probate, arrest or bail, or dismissal | Missing the most-searched TCI legal questions | See section 2 |
| No jump-link table of contents | Long page with poor usability | Add anchor links per section |
| No "last reviewed by [attorney] on [date]" | Weak E-E-A-T | Add |

## 2. Coverage by practice area

| Practice area | Current Qs | Recommended Qs (knowledge base) | Gap | Priority |
|---|---|---|---|---|
| About the firm / getting started | 9 | 15 | +6 (urgent matters, conflict checks, languages, awards, networks, booking) | High |
| Fees and billing | 3 | 6 | +3 (contingency, payment methods, legal aid) | High |
| TCI legal system and tax | 2 (homepage) | 7 | +5 (courts, juries, property tax, currency) | Medium |
| Real estate | 14 (+2 homepage) | 22 | +8 (**stamp duty**, closing costs, commission, Crown land, residency via property, Airbnb, non-resident mortgages, boundary disputes) | **Very high** |
| **Immigration** | **0** (+1 homepage) | 17 | **+16** (**Immigration Act 2026**, work permits, cost, timing, dependants, change of employer, refusals, visitors, residence permit, PRC, 25-year permit, Islander status, BOTC, overstays, employer compliance) | **Critical** |
| Business / corporate / IP | 0 (+1 homepage) | 12 | +11 | High |
| **Employment** | **0** | 8 | **+8** (despite two employment-law awards) | High |
| **Family** | **0** | 8 | **+8** | High |
| **Wills and probate** | **0** | 7 | **+7** (overseas owners of TCI property are a large, high-value audience) | High |
| Litigation / ADR / debt | 0 (+1 homepage) | 9 | +8 | Medium |
| **Criminal defence** | **0** | 6 | **+6** (no practice page at all) | High |
| Personal injury | 0 | 3 | +3 (no page) | Medium |
| Client service / practical | 6 | 7 | +1–4 | Low |
| **Total** | **~42** | **127** | **~+90** | |

## 3. Most-asked TCI legal questions (search demand and AI prompts)

These are the questions people commonly type into Google, "People Also Ask" boxes, ChatGPT and Perplexity about law in the Turks and Caicos Islands. They are ranked by likely search volume and lead value. **Covered today?** shows whether the current site answers them.

| # | Question | Covered today? | Lead value |
|---|---|---|---|
| 1 | Can foreigners buy property in Turks and Caicos? | Yes (homepage) | High |
| 2 | How much is stamp duty in Turks and Caicos? | **No** | High |
| 3 | How do I get a work permit in Turks and Caicos? | **No** | High |
| 4 | How can I get permanent residency / residency in Turks and Caicos? | Partly (practice page, outdated) | High |
| 5 | What does the new Immigration Act 2026 change? | **No** | **Very high (time-sensitive)** |
| 6 | Does Turks and Caicos have income tax? | Yes (homepage) | Medium |
| 7 | Do I need a lawyer to buy property in TCI? | Yes | High |
| 8 | What are closing costs when buying in TCI? | Partly | High |
| 9 | How do I start a business / form a company in TCI? | Partly | High |
| 10 | Do I need a work permit to work in my own business? | Yes (homepage) | High |
| 11 | What is Crown land? | Yes (practice page, not in FAQ) | Medium |
| 12 | How do I get Belonger / Islander status? | **No** | Medium |
| 13 | How do I get divorced in Turks and Caicos? | **No** | High |
| 14 | What happens to TCI property when the owner dies abroad? | **No** | High |
| 15 | Do I need a TCI will? | **No** | High |
| 16 | Was I unfairly dismissed / am I owed severance? | **No** | Medium |
| 17 | What do I do if I'm arrested in TCI? | **No** | High (urgent) |
| 18 | How does bail work in TCI? | **No** | High (urgent) |
| 19 | Can I rent my villa on Airbnb, and what tax applies? | **No** | Medium |
| 20 | How long can I stay in TCI as a visitor? | **No** | Low (but drives traffic) |
| 21 | How do I register a trademark in TCI? | Blog only | Medium |
| 22 | How do I collect a debt in TCI? | **No** | Medium |
| 23 | Is there no-win-no-fee in TCI? | Yes (one line) | Medium (filters leads) |
| 24 | I was injured on vacation in TCI. Can I sue? | **No** | Medium |
| 25 | Can a foreign judgment be enforced in TCI? | **No** | Medium |

## 4. Website implementation plan
1. **`/faqs/` becomes a hub** organised in the same 13 sections as the knowledge base, with a jump-link menu, `FAQPage` schema and an attorney-review line.
2. **Each practice page gets its own FAQ block** with the 6–10 most relevant questions, plus its own `FAQPage` schema. This repeats the hub content, which is fine for users and AI engines. Keep wording identical so the facts stay consistent.
3. **The top 10 questions become standalone guides** (1,000–1,500 words each), linked from the short FAQ answer: stamp duty, work permits, the Immigration Act 2026, residency options, foreign buyers, company formation, divorce, probate for overseas owners, arrest and bail, unfair dismissal.
4. **The same knowledge base goes into Clio Grow AI**, so the website and the chat agent always say the same thing. Update both together when the law changes.
5. **Review cycle:** a partner reviews the immigration section monthly until the 2026 Act's regulations settle, and every other section quarterly.
