// Navigation structure. Practice-area URLs match the old WordPress URLs to preserve rankings.
export type NavLink = { label: string; href: string; desc?: string; icon?: string };
export type NavGroup = { label: string; href: string; icon: string; items: NavLink[] };

export const PRACTICE_GROUPS: NavGroup[] = [
  {
    label: 'Real Estate',
    href: '/real-estate-law/',
    icon: 'home',
    items: [
      { label: 'Buying & Selling Property', href: '/real-estate-law/' },
      { label: 'Commercial Real Estate', href: '/real-estate-law/commercial-real-estate/' },
      { label: 'Real Estate Development', href: '/real-estate-law/real-estate-development/' },
      { label: 'Tourism & Hotel Projects', href: '/real-estate-law/tourism-hotel-project-development/' },
      { label: 'Landlord & Tenant', href: '/real-estate-law/landlord-and-tenant/' },
    ],
  },
  {
    label: 'Business & Corporate',
    href: '/business-law/',
    icon: 'briefcase',
    items: [
      { label: 'Business Formation', href: '/business-law/business-formation/' },
      { label: 'Company Incorporation & Management', href: '/business-law/company-incorporation-management/' },
      { label: 'Contract Law', href: '/business-law/contract-law/' },
      { label: 'Corporate Governance', href: '/business-law/corporate-governance/' },
      { label: 'Regulatory & Compliance', href: '/business-law/regulatory-compliance/' },
      { label: 'Banking & Finance', href: '/business-law/banking-and-finance/' },
      { label: 'Captive Insurance', href: '/business-law/captive-insurance/' },
      { label: 'Trademarks & Patents', href: '/business-law/trademarks-and-patents/' },
      { label: 'Debt Recovery', href: '/business-law/debt-recovery/' },
    ],
  },
  {
    label: 'Immigration & Employment',
    href: '/immigration-law/',
    icon: 'passport',
    items: [
      { label: 'Immigration & Work Permits', href: '/immigration-law/' },
      { label: 'Employment Law', href: '/employment-law/' },
    ],
  },
  {
    label: 'Disputes & Defence',
    href: '/litigation/',
    icon: 'gavel',
    items: [
      { label: 'Civil & Commercial Litigation', href: '/litigation/' },
      { label: 'Criminal Defence', href: '/criminal-defence/' },
      { label: 'Mediation & Arbitration', href: '/dispute-resolution/' },
      { label: 'Personal Injury', href: '/personal-injury/' },
    ],
  },
  {
    label: 'Family & Estates',
    href: '/family-law/',
    icon: 'users',
    items: [
      { label: 'Family Law & Divorce', href: '/family-law/' },
      { label: 'Wills & Probate', href: '/wills-and-probate/' },
    ],
  },
];

export const MAIN_NAV: NavLink[] = [
  { label: 'Practice Areas', href: '/practice-areas/' },
  { label: 'Our Team', href: '/about/' },
  { label: 'FAQs', href: '/faqs/' },
  { label: 'Insights', href: '/blog/' },
  { label: 'Contact', href: '/contact/' },
];

export const FOOTER_NAV: { title: string; links: NavLink[] }[] = [
  {
    title: 'Firm',
    links: [
      { label: 'About & Team', href: '/about/' },
      { label: 'Our Values', href: '/values/' },
      { label: 'Community Giving', href: '/community-giving/' },
      { label: 'Client Reviews', href: '/reviews/' },
      { label: 'Careers', href: '/who-we-need/' },
    ],
  },
  {
    title: 'Clients',
    links: [
      { label: 'Book a Consultation', href: '/contact/' },
      { label: 'Legal FAQs', href: '/faqs/' },
      { label: 'Insights & Guides', href: '/blog/' },
      { label: 'Client Resources & Payments', href: '/client-resources/' },
    ],
  },
  {
    title: 'Legal',
    links: [
      { label: 'Privacy Policy', href: '/privacy-policy/' },
      { label: 'Disclaimer', href: '/disclaimer/' },
      { label: 'Terms of Service', href: '/terms-of-service/' },
      { label: 'Site Map', href: '/sitemap/' },
    ],
  },
];
