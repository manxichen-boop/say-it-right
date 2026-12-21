// 词条 schema：所有 index.md 的 frontmatter 都会在构建时被校验，不合格直接报错
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const terms = defineCollection({
  // index.md = 字段 + 中文正文
  loader: glob({ pattern: '**/index.md', base: './src/content/terms' }),
  schema: z.object({
    term_en: z.string(),
    term_zh: z.string(),
    aliases: z.array(z.string()).default([]),
    domain: z.enum(['ui', 'game', 'ai-art', 'business']), // 新增领域时在这里加，并在 src/domains.ts 写显示名
    category: z.string(),
    plain_zh: z.string().min(4).max(120),
    plain_en: z.string().min(4).max(200),
    prompt_zh: z.string().min(10),
    prompt_en: z.string().min(10),
    related: z.array(z.string()).default([]),
    demo: z.string().regex(/^demo\.(html|gif|mp4|webm)$/).optional(),
    // 外行可能会怎么描述它：用于大白话反查
    phrases_zh: z.array(z.string()).default([]),
    phrases_en: z.array(z.string()).default([]),
  }),
});

// en.md = 英文正文（不需要 frontmatter）
const termsEn = defineCollection({
  loader: glob({ pattern: '**/en.md', base: './src/content/terms' }),
});

export const collections = { terms, termsEn };
