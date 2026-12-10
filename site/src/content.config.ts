import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    draft: z.boolean().default(false),
  }),
});

// The short texts on the home page. Each file is one throughline, and the build fails if a field is missing.
const throughlines = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/copy/throughlines' }),
  schema: z.object({
    title: z.string(),
    tags: z.array(z.string()),
    href: z.url(),
    order: z.number(),
  }),
});

export const collections = { blog, throughlines };
