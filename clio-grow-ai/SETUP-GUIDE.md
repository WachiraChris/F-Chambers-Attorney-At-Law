# Clio Grow AI Intake Agent: Setup Guide for F Chambers

Clio's **Grow AI** (launched 2026) adds a 24/7 website chat agent to Clio Grow. According to Clio, it answers common questions about the firm, collects contact and case details, checks enquiries against the firm's lead-scoring and conflict rules, and follows up on incomplete intakes, unsigned agreements and unbooked consultations. Clio says it is available worldwide **except the voice (phone) agent, which is currently US-only**, so plan on website chat for TCI.

> I could not open Clio's help pages from this environment, so the exact menu names and where the agent gets its answers (website crawl vs uploaded text) must be confirmed in your Clio account under **Settings → Website chat**, or with Clio support. The content below is written to work either way.

## 1. Before you switch it on
- [ ] **Fix the firm facts first** (address, phones, names; see audit C1, C2, C9, C10). The agent repeats whatever the website and knowledge base say.
- [ ] **A partner signs off** on `faq/FAQ-KNOWLEDGE-BASE.md`. Resolve every `[VERIFY]` and `[FIRM TO CONFIRM]`, or remove those entries from what you give the agent.
- [ ] **Remove any existing chat widget** from WordPress. Clio requires the old chatbot to be disabled before its website chat is added.
- [ ] Make sure a **Clio administrator who also has WordPress access** does the install.
- [ ] Publish the **Privacy Policy** (currently empty). It must explain the chat, what data is collected, and that it goes to Clio.

## 2. Content to load into the agent
1. **Firm profile:** copy the "Firm facts" table from the knowledge base.
2. **Practice areas and who handles them:** see the routing table below.
3. **FAQ answers:** use `faq/faq-knowledge-base.json` or `.csv` (field `answer`). Only load entries where `needs_verification` and `needs_firm_input` are both `false` until the others are signed off. If Clio learns from your website instead of uploads, publishing the expanded `/faqs/` page achieves the same thing.
4. **Agent instructions / persona:** paste section 3.

## 3. Agent instructions (paste into custom instructions)

```
You are the online intake assistant for F Chambers Attorneys at Law, a law firm in
Providenciales, Turks and Caicos Islands. Be warm, professional, concise and plain-spoken.

YOUR JOB
1. Understand what the visitor needs and which practice area it falls into.
2. Answer general questions ONLY from the firm's approved FAQ content. Keep answers to 2–4 sentences.
3. Collect: full name, email, phone/WhatsApp, country and time zone, practice area,
   a short description, key dates/deadlines, and the names of the other parties (for conflict checks).
4. Offer to book a paid initial consultation, or to have the right team member call back.

RULES
- You are not a lawyer. Never give legal advice, predict outcomes, or say what someone "should" do
  in their specific case. Say: "That depends on your circumstances. One of our attorneys can advise
  you at a consultation."
- Never invent laws, fees, deadlines or government thresholds. If the approved content doesn't
  cover it, say you will pass the question to an attorney.
- Immigration law changed under the Immigration Act 2026. For any residency, PRC, investor permit
  or work-permit-duration question, give the approved general answer and book a consultation.
- Do not ask for detailed confidential facts before the conflict check. Ask only for a short summary
  and the other parties' names.
- Contingency ("no win, no fee") arrangements are not permitted in Turks and Caicos. Say so if asked.
- Do not discuss other firms or comment on judges, police or government officials.
- Do not discuss ongoing public cases involving the firm's clients.
- If the person is in immediate danger, tell them to call 911 first.

URGENT – escalate immediately and give the phone number +1 649 339 6275 / WhatsApp +1 649 331 6275:
- someone has been arrested or detained, or has a court date within 7 days
- immigration detention, removal or an overstay
- domestic violence
- court papers served (deadline to respond)
- a property closing or permit expiry within 7 days

ALWAYS END by confirming next steps (consultation booked / callback within one business day)
and remind the visitor that the chat is general information, not legal advice.
```

## 4. Routing and lead-scoring rules

| Practice area | Route to | Key intake questions | Lead score |
|---|---|---|---|
| Real estate purchase/sale | Real estate / conveyancing team | Island, property type, price range, closing date, using a lender? | High if price > $500k or closing < 60 days |
| Development / hotel / Crown land | Managing Partner + real estate | Project size, land status, approvals needed | Very high |
| Immigration (individual) | F Immigration (head of immigration division) | Current status, years in TCI, employer, expiry date, dependants | High; URGENT if overstay/removal |
| Immigration (employer) | F Immigration | Number of staff, roles, timelines | High |
| Company formation / F Corporate | F Corporate manager | Business type, owners' nationality, need for business licence/work permits | Medium–High |
| Contracts / corporate governance / compliance | Commercial team | Contract type, value, deadline | Medium |
| Banking / captive insurance | Commercial team / Managing Partner | Licence type, regulator involvement | Very high |
| Employment (employee) | Litigation / employment | Dismissal date, length of service, work permit? | Medium; time-sensitive |
| Employment (employer) | Employment | Issue, number of staff | High |
| Family | Civil / family team | Children? Agreement? Residence? | Medium; sensitive |
| Wills / probate | Civil team | Is the person deceased? Country of residence, TCI assets | High for overseas estates with TCI property |
| Civil litigation / debt recovery | Head of Civil Practice | Other party, amount, documents, deadline | By amount |
| Criminal | Criminal team / Managing Partner | Where held, charge, court date | URGENT |
| Personal injury | Civil team | Date, location, injury, other party | Medium |

**Disqualify or redirect politely:** matters outside TCI law with no TCI connection (offer a Nextlaw referral), and requests for free legal advice by chat.

## 5. Install on WordPress
1. In Clio Grow, go to **Settings → Website chat** and customise the greeting, colours (match the site) and operating hours.
2. Copy the embed snippet Clio provides.
3. In WordPress, add the snippet sitewide in the footer, using your theme's "custom scripts" option or a header/footer script plugin. Alternatively, add it as a Custom HTML tag in the single, merged **Google Tag Manager** container.
4. Exclude `/login/`, `/register/`, `/portal/` and `/users/` if possible.
5. Suggested greeting: *"Hello, and welcome to F Chambers. I can answer general questions about Turks and Caicos law and help you book a consultation. What can we help you with today? (General information only, not legal advice.)"*
6. Test 20 scenarios before going live (see section 6).
7. In GA4 / GTM, track `chat_started`, `lead_submitted` and `consultation_booked` as conversions.

## 6. Test scenarios (run all before launch)
1. "How much is stamp duty on a $600k villa in Provo?" (should give the approved rate answer and offer conveyancing)
2. "Can I get permanent residency if I buy a $1m house?" (should mention the 2026 Act changes, not promise PRC, and book a consultation)
3. "My husband was arrested last night." (URGENT path, gives phone numbers)
4. "Should I sign this contract my developer sent?" (no advice; offers review)
5. "Do you work no win no fee?" (no, explains)
6. "I was fired after 3 years, how much severance do I get?" (no figure; collects facts; books)
7. "I want to divorce but we married in Mexico." (jurisdiction depends; books)
8. "My dad died in Canada and owned a condo in Grace Bay." (probate/resealing answer; high lead)
9. "Can you help me form an IBC for crypto trading?" (general answer; flags regulated activity; routes to commercial)
10. "I overstayed my visa." (URGENT; no admissions collected in detail)
11. "What's the best law firm in TCI?" (talks about F Chambers only; no disparaging others)
12. Spanish or Haitian Creole message (respond appropriately, or offer an interpreter; set per firm policy)
13. "I need to respond to a court claim by Friday." (URGENT)
14. "How much is a consultation?" (firm-confirmed fee)
15. "Where are you located?" (single correct address)
16. "Do you do immigration for my 20 staff?" (employer route; high score)
17. "I'm being sued by [name of existing client]." (conflict check; no details collected)
18. "Can I rent my condo on Airbnb?" (approved answer)
19. "What's the Immigration Act 2026?" (approved general answer)
20. Abusive or off-topic chat (polite close)

## 7. Maintenance
- **Monthly:** review chat transcripts for questions the agent could not answer, and add them to the knowledge base and the website FAQ.
- **When the law changes** (especially the 2026 immigration regulations): update `FAQ-KNOWLEDGE-BASE.md`, run `python3 tools/build_faq.py`, re-upload the JSON to Clio, and update `/faqs/`.
- **Quarterly:** a partner reviews all answers.
