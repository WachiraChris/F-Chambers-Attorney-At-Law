// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readdirSync, readFileSync } from 'node:fs';

// Blog posts flagged `noindex: true` (or drafts) are excluded from the XML sitemap.
const excluded = new Set(
  readdirSync('./src/content/blog')
    .filter((f) => /^(noindex|draft):\s*true/m.test(readFileSync(`./src/content/blog/${f}`, 'utf8')))
    .map((f) => `https://www.fchamberslaw.com/blog/${f.replace(/\.mdx?$/, '')}/`)
);

export default defineConfig({
  site: 'https://www.fchamberslaw.com',
  trailingSlash: 'always',
  build: { format: 'directory' },
  prefetch: true,
  integrations: [
    sitemap({
      filter: (page) => !excluded.has(page) && !page.includes('/404'),
    }),
  ],
});
