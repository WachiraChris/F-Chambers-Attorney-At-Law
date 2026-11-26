# fchamberslaw.com: new website

A fast, static rebuild of https://www.fchamberslaw.com built with [Astro](https://astro.build). It replaces the WordPress/Flywheel site and keeps **every existing URL** (all 225 sitemap URLs either exist or 301-redirect), so current Google rankings carry over.

## What's new compared with the old site
- **Speed:** static HTML with no WordPress and no page builder. Pages are around 50–110 KB of HTML (versus about 490 KB before), with no WordPress or database behind them, so there is no slow server response.
- **One set of firm facts** (`src/config/site.ts`) feeds the header, footer, schema, contact page and `llms.txt`, so the name, address and phone can never disagree again.
- **23 practice-area pages.** New pages: Criminal Defence, Personal Injury, Mediation & Arbitration, and Landlord & Tenant. Expanded pages: Family, Employment, Debt Recovery, Trademarks, Banking, Captive Insurance, Company Management, Tourism and Wills. Immigration is rewritten for the Immigration Act 2026.
- **FAQ system:** 127 Q&As from `../faq/FAQ-KNOWLEDGE-BASE.md` appear on `/faqs/`, on each practice page and on the homepage, with `FAQPage` schema. The same source feeds the Clio Grow AI agent.
- **Lead generation:** "Book a consultation" (Clio Grow intake) on every page, a floating WhatsApp button, click-to-call, visitor-type routing on the homepage ("I've been arrested", "I'm buying property"…), an urgent-matters path, and conversion events for phone, WhatsApp and booking clicks pushed to Google Tag Manager.
- **SEO and AEO:** LegalService, Service, Person, BlogPosting, BreadcrumbList and FAQPage structured data; an XML sitemap that excludes thin posts; `robots.txt`; `llms.txt` for AI engines; canonical URLs; Open Graph images.
- **Blog:** all 170 posts migrated. 38 thin or dated announcements are kept online but set to `noindex`, and 13 evergreen guides are featured. Three new guides (Immigration Act 2026, stamp duty, arrest and bail) are drafts awaiting partner review.
- **Fixed:** the empty Privacy Policy (now drafted), the empty Reviews page, the off-topic NYT feed (removed, now redirected), indexed login pages (redirected), the US toll-free number, staff name inconsistencies and two GTM containers (now one).

## Working on the site

```bash
cd site
npm install
npm run dev            # local preview at http://localhost:4321
npm run build          # public build -> dist/
npm run build:review   # review build -> shows drafts and unverified FAQ answers with badges
```

### Two builds: public and review
- **Public** (`npm run build`): hides draft pages and blog posts, and any FAQ answer still tagged `[VERIFY]` or `[FIRM TO CONFIRM]`.
- **Review** (`npm run build:review`): shows everything with yellow badges, adds a banner, and sets `noindex` everywhere. Deploy it to a password-protected preview URL so partners can approve content.

### Editing content
| To change… | Edit |
|---|---|
| Address, phones, email, hours, intake/payment links, GTM ID, Clio chat | `src/config/site.ts` |
| A practice-area page | `src/content/practice/*.md` |
| A team member | `src/content/team/*.md` (photos in `public/images/team/`) |
| Blog posts / guides | `src/content/blog/*.md` (`draft: true` hides; `guide: true` features; `noindex: true` de-indexes) |
| Privacy, terms, values, careers… | `src/content/pages/*.md` |
| FAQs | `../faq/FAQ-KNOWLEDGE-BASE.md`, then run `npm run faq` |
| Navigation | `src/data/nav.ts` |
| Homepage blocks and testimonials | `src/data/home.ts` |

Non-technical editors can do all of this in GitHub's web editor. Each commit triggers a redeploy. If you want a CMS-style editor later, Decap CMS or TinaCMS can be added on top of these Markdown files.

## Deploying (recommended: Cloudflare Pages or Netlify)
Both are free at this scale, read `public/_redirects` and `public/_headers`, and rebuild automatically on every push.

1. Connect the GitHub repo in Cloudflare Pages or Netlify.
2. Build settings: **root directory** `site`, **build command** `npm run build`, **output** `dist`, Node 20+.
3. Optional: add a second project (or a branch deploy) using `npm run build:review`, protected with a password or Cloudflare Access, for partner review.
4. Check the preview URL, then add the custom domain `www.fchamberslaw.com` and update DNS (CNAME `www`; redirect the apex to `www`).
5. After DNS switches: submit `https://www.fchamberslaw.com/sitemap-index.xml` in Google Search Console and Bing Webmaster Tools, then use URL Inspection on the homepage and key practice pages.

> The old WordPress site handled the client portal login. That is retired: `/portal/`, `/login/` and similar now redirect to `/client-resources/`. Set `links.clientPortal` in `src/config/site.ts` to your Clio for Clients (or other) portal.

Before going live, work through [`LAUNCH-CHECKLIST.md`](LAUNCH-CHECKLIST.md).
