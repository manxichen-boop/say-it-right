import { getCollection } from 'astro:content';
import type { Lang } from '../i18n';

export const slugOf = (id: string) => id.replace(/\/(index|en)$/, '').split('/').pop()!;

export async function allTerms() {
  const list = await getCollection('terms');
  return list.sort((a, b) => a.data.term_en.localeCompare(b.data.term_en));
}

export async function enBody(slug: string) {
  const en = await getCollection('termsEn');
  return en.find((e) => slugOf(e.id) === slug);
}

const CJK = /[\u3400-\u9fff]/;
// 当前语言的字段。英文界面不出现任何中文：other 为空，别名只保留不含中文的
export const pick = (d: any, lang: Lang) => ({
  name: lang === 'zh' ? d.term_zh : d.term_en,
  other: lang === 'zh' ? d.term_en : '',
  aliases: lang === 'zh' ? d.aliases : d.aliases.filter((a: string) => !CJK.test(a)),
  plain: lang === 'zh' ? d.plain_zh : d.plain_en,
  prompt: lang === 'zh' ? d.prompt_zh : d.prompt_en,
});
