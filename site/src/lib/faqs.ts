import raw from '../data/faqs.json';
import { REVIEW_MODE, SITE } from '../config/site';

export type Faq = {
  id: string;
  section: string;
  question: string;
  on_current_site: boolean;
  answer: string;
  long_answer: string;
  agent_action: string;
  needs_verification: boolean;
  needs_firm_input: boolean;
  urgent: boolean;
};

export const ALL_FAQS = raw as Faq[];

export const isPublishable = (f: Faq) => !f.needs_verification && !f.needs_firm_input;

/** Entries visible in this build. */
export function visibleFaqs(opts: { sections?: string[]; ids?: string[] } = {}): Faq[] {
  const { sections = [], ids = [] } = opts;
  let list = ALL_FAQS.filter((f) => REVIEW_MODE || isPublishable(f));
  if (ids.length) {
    const order = new Map(ids.map((id, i) => [id, i]));
    list = list.filter((f) => order.has(f.id)).sort((a, b) => order.get(a.id)! - order.get(b.id)!);
  } else if (sections.length) {
    list = list.filter((f) => sections.includes(f.section));
  }
  return list;
}

export const FAQ_SECTIONS = [...new Set(ALL_FAQS.map((f) => f.section))];

/** Plain text for schema; removes review tags. */
export function plain(s: string) {
  return s.replace(/\[(VERIFY|FIRM TO CONFIRM)[^\]]*\]/g, '').replace(/\s+/g, ' ').trim();
}

/** HTML for display: escapes, links phone numbers, highlights review tags in review mode. */
export function renderAnswer(s: string) {
  let h = s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  h = h.replace(/\+1 649 339 6275/g, `<a href="tel:${SITE.phone.tel}">+1 649 339 6275</a>`);
  h = h.replace(/\+1 649 331 6275/g, `<a href="${SITE.whatsapp.link}" rel="noopener" target="_blank">+1 649 331 6275</a>`);
  h = h.replace(/\[(VERIFY|FIRM TO CONFIRM)([^\]]*)\]/g, (_m, a, b) =>
    REVIEW_MODE ? `<mark class="review-flag">${a}${b}</mark>` : ''
  );
  return h;
}

export function faqSchema(list: Faq[]) {
  const pub = list.filter(isPublishable);
  if (!pub.length) return null;
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: pub.map((f) => ({
      '@type': 'Question',
      name: f.question,
      acceptedAnswer: { '@type': 'Answer', text: plain([f.answer, f.long_answer].filter(Boolean).join(' ')) },
    })),
  };
}

export const slugify = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
