# F Chambers Attorneys at Law: Website, SEO/AEO and AI Intake

Working repository for improving https://www.fchamberslaw.com/ (F Chambers Attorneys at Law, Providenciales, Turks and Caicos Islands). It covers search rankings (SEO), visibility in AI answers (AEO), lead generation, and setup of the Clio Grow AI intake agent.

## Contents
| Path | What it is |
|---|---|
| [`audit/SEO-AEO-AUDIT.md`](audit/SEO-AEO-AUDIT.md) | Full audit: critical fixes, technical SEO, local SEO, department-by-department content review, lead-gen gaps, AEO playbook, 30/60/90-day roadmap |
| [`faq/FAQ-KNOWLEDGE-BASE.md`](faq/FAQ-KNOWLEDGE-BASE.md) | **Master FAQ** (127 Q&As across 13 practice areas). The single source for the website and the Clio AI agent |
| [`faq/FAQ-GAP-ANALYSIS.md`](faq/FAQ-GAP-ANALYSIS.md) | Current site FAQs vs recommended; the top 25 most-asked TCI legal questions |
| `faq/faq-knowledge-base.json` / `.csv` | Generated machine-readable versions (for Clio upload / CMS import) |
| `schema/faqpage.jsonld` | Generated `FAQPage` schema (only partner-confirmed entries) |
| [`schema/legalservice.jsonld`](schema/legalservice.jsonld) | Corrected firm schema (replace the current one sitewide) |
| `schema/attorney-person.example.jsonld` | Attorney profile schema template |
| `schema/llms.txt` | File to publish at `https://www.fchamberslaw.com/llms.txt` |
| [`clio-grow-ai/SETUP-GUIDE.md`](clio-grow-ai/SETUP-GUIDE.md) | Clio Grow AI agent instructions, guardrails, routing, install steps and test script |
| `data/crawl-summary.csv` | Per-URL crawl data for all 225 sitemap URLs (26 Nov 2026) |
| `tools/build_faq.py` | Regenerates the JSON, CSV and schema from the Markdown knowledge base |

## Workflow
1. Edit `faq/FAQ-KNOWLEDGE-BASE.md`. Resolve `[VERIFY]` and `[FIRM TO CONFIRM]` tags with a partner.
2. Run `python3 tools/build_faq.py`.
3. Publish the `/faqs/` page, the schema and Clio together so they never disagree.

> All legal content here is draft general information. A qualified F Chambers attorney must review it before publication.
