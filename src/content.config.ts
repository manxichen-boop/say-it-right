// 词条 schema：所有 index.md 的 frontmatter 都会在构建时被校验，不合格直接报错
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const oneSentence = z.string().min(4).max(120);

const terms = defineCollection({
  loader: glob({ pattern: '**/index.md', base: './src/content/terms' }),
  schema: z.object({
    term_en: z.string(),
    term_zh: z.string(),
    aliases: z.array(z.string()).default([]),
    domain: z.enum(['ui', 'game']), // 新增领域时在这里加
    category: z.string(),
    plain_zh: oneSentence,
    plain_en: z.string().min(4).max(200),
    prompt_zh: z.string().min(10),
    prompt_en: z.string().min(10),
    related: z.array(z.string()).default([]),
    demo: z.string().regex(/^demo\.(html|gif|mp4|webm)$/).optional(),
  }),
});

export const collections = { terms };
