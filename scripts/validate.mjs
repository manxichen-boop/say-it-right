// 额外校验：schema 管不到的规则（文件夹与 domain 一致、demo 文件存在且大小合规、related 指向存在的词条、demo.html 无外链）
import fs from 'node:fs';
import path from 'node:path';

const root = 'src/content/terms';
const errors = [];
const slugs = new Set();
const entries = [];

for (const domain of fs.readdirSync(root)) {
  const dDir = path.join(root, domain);
  if (!fs.statSync(dDir).isDirectory()) continue;
  for (const slug of fs.readdirSync(dDir)) {
    const tDir = path.join(dDir, slug);
    if (!fs.statSync(tDir).isDirectory()) continue;
    const where = `${domain}/${slug}`;
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) errors.push(`${where}: 文件夹名必须是小写英文加连字符`);
    if (slugs.has(slug)) errors.push(`${where}: slug 重复`);
    slugs.add(slug);
    const md = path.join(tDir, 'index.md');
    if (!fs.existsSync(md)) { errors.push(`${where}: 缺少 index.md`); continue; }
    if (!fs.existsSync(path.join(tDir, 'en.md'))) errors.push(`${where}: 缺少 en.md（英文正文）`);
    const fm = fs.readFileSync(md, 'utf8').split('---')[1] ?? '';
    const get = (k) => (fm.match(new RegExp(`^${k}:\\s*(.+)$`, 'm')) || [])[1]?.trim();
    if (get('domain') !== domain) errors.push(`${where}: domain 字段必须等于文件夹名 "${domain}"`);
    const demo = get('demo');
    if (demo) {
      const p = path.join(tDir, demo);
      if (!fs.existsSync(p)) errors.push(`${where}: 找不到 ${demo}`);
      else {
        const size = fs.statSync(p).size;
        if (demo.endsWith('.html')) {
          if (size > 30_000) errors.push(`${where}: demo.html 超过 30KB`);
          const html = fs.readFileSync(p, 'utf8');
          if (/(src|href)\s*=\s*["']?(https?:)?\/\//i.test(html) || /\bfetch\(|localStorage/.test(html))
            errors.push(`${where}: demo.html 不允许外链、fetch 或 localStorage`);
        } else if (size > 2_000_000) errors.push(`${where}: ${demo} 超过 2MB`);
      }
    }
    const related = (get('related') || '').replace(/[\[\]"']/g, '').split(',').map(s => s.trim()).filter(Boolean);
    entries.push({ where, related });
  }
}
// related 指向尚未收录的词只给警告，方便以后补
for (const { where, related } of entries)
  for (const r of related) if (!slugs.has(r)) console.warn(`⚠️  ${where}: related "${r}" 还没有词条（欢迎补上）`);

if (errors.length) { console.error('❌ 校验失败：\n' + errors.map(e => '  - ' + e).join('\n')); process.exit(1); }
console.log(`✅ ${slugs.size} 个词条通过校验`);
