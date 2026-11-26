# Pre-launch checklist

## Firm must confirm (search the code for `REVIEW`)
- [ ] **Office address**: the old site showed two addresses. The new site uses *2nd Floor, St. John's House, 1105 Leeward Highway*. Confirm in `src/config/site.ts` and update Google Business Profile to match.
- [ ] **General email**: `frontdesk@fchamberslaw.com` (decoded from the old site).
- [ ] **Consultation fee** wording: `consultation.feeNote` in `src/config/site.ts`.
- [ ] **Client portal URL**: `links.clientPortal` (the old WordPress portal is retired).
- [ ] **Award years and the awarding body** for "Boutique Advisory Firm of the Year": `awards` in `src/config/site.ts`.
- [ ] **Testimonials**: both name Sheena C. Mair, who has no profile page. Confirm she is still with the firm, or replace them (`src/data/home.ts`). Add 10–20 more reviews with permission.
- [ ] **Staff names and roles**: "Archibald **Lindsay**" (the URL keeps the old *lindsey* spelling); Servitre **Morley**, *Head of Immigration Division*; Naomi Forbes's role; Christopher Malcolm's affiliate title.
- [ ] **Languages spoken** by staff, so they can be added to the Contact page and schema.
- [ ] **After-hours and urgent contact** arrangements (the Contact page and the Criminal Defence page promise an urgent route).

## Legal content review (partner sign-off)
- [ ] Every FAQ tagged `[VERIFY]` or `[FIRM TO CONFIRM]` in `../faq/FAQ-KNOWLEDGE-BASE.md` (33 + 9). Remove the tag once confirmed, then run `npm run faq`.
- [ ] Immigration page: Immigration Act 2026 summary (commencement date, thresholds, work-permit limits, transitional rules).
- [ ] Draft guides (`draft: true`): Immigration Act 2026, stamp duty, arrest and bail.
- [ ] New practice pages: Criminal Defence, Personal Injury (claimant or defendant work?), Mediation & Arbitration, Landlord & Tenant, Captive Insurance.
- [ ] Privacy Policy (`src/content/pages/privacy-policy.md`). Then remove the "Draft" line.

## Technical
- [ ] Deploy the review build to a protected URL and walk through it on phone and desktop.
- [ ] Paste the Clio Grow **Website chat** script URL into `clioChatScriptSrc` once Grow AI is configured (see `../clio-grow-ai/SETUP-GUIDE.md`).
- [ ] Confirm GTM container `GTM-M9JV5TH7` is the one to keep; set up GA4 conversions for `book_consultation`, `phone_click`, `whatsapp_click` and `email_click`.
- [ ] Point DNS to the new host, then submit the sitemap in Google Search Console and Bing.
- [ ] After launch, monitor Search Console → Pages and Crawl stats for 404s for two weeks.
- [ ] Update Google Business Profile, Facebook, LinkedIn (there are two company pages), Legal500, Chambers and visittci.com so the name, address and phone match the site exactly.
