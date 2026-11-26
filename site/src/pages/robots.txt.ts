import type { APIRoute } from 'astro';
import { REVIEW_MODE } from '../config/site';

// Review builds block all crawlers; the public build allows everything (including AI answer engines).
export const GET: APIRoute = ({ site }) =>
  new Response(
    REVIEW_MODE
      ? 'User-agent: *\nDisallow: /\n'
      : `User-agent: *\nAllow: /\n\nSitemap: ${new URL('sitemap-index.xml', site).href}\n`,
    { headers: { 'Content-Type': 'text/plain; charset=utf-8' } }
  );
