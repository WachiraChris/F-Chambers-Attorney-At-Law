/**
 * Single source of truth for firm facts.
 * Everything on the site (header, footer, schema, contact page, llms.txt) reads from here,
 * so name/address/phone stay identical everywhere (critical for local SEO and AI answers).
 *
 * Items marked REVIEW must be confirmed by the firm before launch.
 */
export const SITE = {
  name: 'F Chambers Attorneys at Law',
  shortName: 'F Chambers',
  tagline: 'Business, Real Estate & Immigration Lawyers in Turks and Caicos',
  url: 'https://www.fchamberslaw.com',
  description:
    'F Chambers is a Providenciales law firm advising local and international clients on Turks and Caicos real estate, business, immigration, litigation, criminal defence, employment, family and estate matters.',

  // REVIEW: the old site showed two addresses (St. John's House in the footer, Emily House in schema).
  // The visible Contact-page address is used here. Confirm and change in ONE place.
  address: {
    line1: "2nd Floor, St. John's House",
    street: '1105 Leeward Highway',
    city: 'Providenciales',
    postalCode: 'TKCA 1ZZ',
    country: 'Turks & Caicos Islands',
    countryCode: 'TC',
  },
  geo: { lat: 21.7786, lng: -72.2346 },
  mapEmbed:
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d6231.113575329548!2d-72.23973433670773!3d21.778623871338024!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x894b4ed51dd1f131%3A0x37a1f672c536189c!2sF%20Chambers%20Law!5e0!3m2!1sen!2s!4v1746185644711!5m2!1sen!2s',
  mapLink: 'https://www.google.com/maps/search/?api=1&query=F+Chambers+Law+Providenciales',

  phone: { display: '+1 (649) 339-6275', tel: '+16493396275' },
  whatsapp: { display: '+1 (649) 331-6275', link: 'https://wa.me/16493316275' },
  // REVIEW: confirm frontdesk@ is the right general enquiries address (decoded from the old site).
  email: 'frontdesk@fchamberslaw.com',
  hours: { display: 'Monday – Friday, 8:30 am – 5:00 pm (EST)', days: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], opens: '08:30', closes: '17:00' },

  links: {
    // Clio Grow intake form – every "Book a consultation" button points here.
    intake: 'https://fchambersattorneysatlaw.cliogrow.com/intake/26905b5bef8b9220d0cd9132fcfbff4c',
    payment: 'https://www.fygaro.com/en/pb/5e6d26cb-e1a4-4921-8aad-7da3c8662fef/',
    // REVIEW: the old WordPress portal (/portal/) is retired. Point this at Clio for Clients or your chosen portal.
    clientPortal: 'https://account.clio.com/',
    googleReviews: 'https://www.google.com/maps/search/?api=1&query=F+Chambers+Law+Providenciales',
  },
  social: {
    facebook: 'https://www.facebook.com/Fchamberslawoffice',
    instagram: 'https://www.instagram.com/fchambersattorneys/',
    linkedin: 'https://tc.linkedin.com/company/fchambers',
  },

  // Single Google Tag Manager container (the old site loaded two). Leave empty to disable.
  gtmId: 'GTM-M9JV5TH7',
  // Paste the Clio Grow "Website chat" embed <script> src here once Grow AI is configured.
  clioChatScriptSrc: '',

  consultation: {
    // REVIEW: state the fee (or range) – transparency improves lead quality.
    feeNote: 'A consultation fee applies. We confirm the fee when you book.',
  },

  awards: [
    { title: 'Employment Disputes Law Firm of the Year', by: 'Finance Monthly' },
    { title: 'Employment Law Firm of the Year', by: 'Corporate INTL' },
    { title: 'Immigration Law Firm of the Year', by: 'Global Law Experts' },
    { title: 'Boutique Advisory Firm of the Year', by: 'Turks & Caicos' },
  ],
  memberships: ['Nextlaw Global Referral Network (Dentons)', 'Turks and Caicos Islands Bar Association'],
} as const;

/** Review mode shows draft content and items needing legal verification, with visible badges. */
export const REVIEW_MODE = import.meta.env.PUBLIC_REVIEW_MODE === 'true';
