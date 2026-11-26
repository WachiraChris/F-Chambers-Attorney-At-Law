import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    description: z.string().default(''),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    heroImage: z.string().optional(),
    author: z.string().optional(), // team slug
    noindex: z.boolean().default(false),
    draft: z.boolean().default(false), // draft posts only render in review mode
    guide: z.boolean().default(false), // evergreen legal guide (featured)
  }),
});

const team = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/team' }),
  schema: z.object({
    name: z.string(),
    role: z.string(),
    department: z.enum(['attorneys', 'corporate', 'immigration', 'administration']),
    order: z.number(),
    description: z.string().default(''),
    photo: z.string().optional(),
    email: z.string().optional(),
    practices: z.array(z.string()).default([]),
  }),
});

const practice = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/practice' }),
  schema: z.object({
    title: z.string(), // H1
    navTitle: z.string(),
    path: z.string(), // URL path without slashes, e.g. "business-law/debt-recovery"
    seoTitle: z.string(),
    description: z.string(),
    intro: z.string(), // answer-first summary shown under the H1
    group: z.enum(['real-estate', 'business', 'immigration', 'disputes', 'private-client']),
    parent: z.string().optional(),
    order: z.number().default(50),
    icon: z.string().default('scale'),
    highlights: z.array(z.string()).default([]),
    faqSections: z.array(z.string()).default([]),
    faqIds: z.array(z.string()).default([]),
    team: z.array(z.string()).default([]),
    related: z.array(z.string()).default([]),
    cta: z.object({ title: z.string(), text: z.string() }).optional(),
    urgent: z.boolean().default(false),
    draft: z.boolean().default(false),
  }),
});

const pages = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/pages' }),
  schema: z.object({
    title: z.string(),
    seoTitle: z.string().optional(),
    description: z.string(),
    path: z.string(),
    noindex: z.boolean().default(false),
    updated: z.coerce.date().optional(),
  }),
});

export const collections = { blog, team, practice, pages };
