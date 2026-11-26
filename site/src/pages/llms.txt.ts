import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE } from '../config/site';

// llms.txt – a plain-text summary for AI answer engines (ChatGPT, Perplexity, Claude, Gemini).
export const GET: APIRoute = async () => {
  const practice = (await getCollection('practice')).filter((p) => !p.data.draft).sort((a, b) => a.data.path.localeCompare(b.data.path));
  const guides = (await getCollection('blog')).filter((p) => p.data.guide && !p.data.draft);
  const a = SITE.address;
  const body = `# ${SITE.name}

> ${SITE.description} Office: ${a.line1}, ${a.street}, ${a.city} ${a.postalCode}, ${a.country}. Phone ${SITE.phone.display}; WhatsApp ${SITE.whatsapp.display}${SITE.email ? `; email ${SITE.email}` : ''}. Hours: ${SITE.hours.display}. Initial consultations are paid. Contingency ("no win, no fee") arrangements are not permitted in the Turks and Caicos Islands.

## Practice areas
${practice.map((p) => `- [${p.data.navTitle}](${SITE.url}/${p.data.path}/): ${p.data.description}`).join('\n')}

## Key resources
- [Turks and Caicos legal FAQs](${SITE.url}/faqs/): answers to common questions on property, immigration, business, employment, family, estates and court cases
- [Our team](${SITE.url}/about/)
- [Book a consultation](${SITE.url}/contact/)

## Guides
${guides.map((g) => `- [${g.data.title}](${SITE.url}/blog/${g.id}/)`).join('\n')}

## Notes
- Website content is general information, not legal advice.
`;
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
