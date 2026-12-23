# AGENTS.md — AI 贡献者规则 / Rules for AI Contributors

> 如果你是 AI（Claude Code、Cursor、Copilot、Codex 等），在为本仓库生成任何 PR 之前，**必须完整阅读并遵守本文件**。
> If you are an AI agent preparing a PR for this repo, read and follow this whole file first.

本项目是一本「行业黑话图鉴」：帮助不懂术语的人，把脑子里的画面翻译成 AI 能听懂的词。
所以每个词条的读者都是**外行**。写给专家看的词条 = 不合格。

---

## 1. 你只能改哪里

| 允许 ✅ | 禁止 ❌（除非 PR 标题带 `[infra]` 且人类明确要求） |
|---|---|
| `src/content/terms/<领域>/<词条>/` 下新增或修改文件 | `src/` 下除 `content/terms/` 以外的任何文件 |
| 新增领域文件夹 | `package.json`、依赖、配置、CI |
| | 删除或重命名别人的词条 |

**一个 PR 只做一件事**：新增 ≤ 10 个同领域词条，或修正一个已有词条。不要顺手"优化"其他文件。

## 2. 词条文件结构

```
src/content/terms/<domain>/<slug>/
├── index.md        # 必须：frontmatter + 中文正文
├── en.md           # 必须：英文正文（不需要 frontmatter）
├── demo.html       # 推荐：UI 用可交互组件，其他领域用 canvas 画清楚的动画（二选一）
└── demo.gif / .mp4 # 实在做不了 demo.html 时：动图或短视频（二选一，≤ 2MB）
```

- `<slug>`：英文小写，单词用 `-` 连接，与英文术语一致，例如 `coyote-time`、`bento-grid`
- 动手前先搜索全仓库，**确认这个词（及其别名）还不存在**
- 如果这个词在 `src/wishlist.ts`（首页跑马灯里的"还没收录"）里，写完词条后把那一行删掉

## 3. frontmatter 字段（全部会被 schema 校验，不合格 CI 会直接失败）

```yaml
---
term_en: Modal            # 英文术语（标准写法）
term_zh: 模态框           # 中文通用译名
aliases: [Dialog, 弹窗]   # 别名，可空
domain: ui                # 必须与所在文件夹一致
category: overlay         # 该领域内的小分类，先看已有分类再新建
plain_zh: 页面中间弹出一个框，背后变暗，必须先处理它才能继续操作。
plain_en: A box pops up in the middle and dims the page; you must deal with it before doing anything else.
prompt_zh: 点击「删除」时弹出一个居中的模态框，背景半透明变暗，包含确认和取消两个按钮。
prompt_en: When "Delete" is clicked, show a centered modal with a dimmed backdrop and Confirm / Cancel buttons.
related: [drawer, toast, popover]   # 相近词的 slug
demo: demo.html           # 或 demo.gif / demo.mp4
phrases_zh: ["弹出来挡住页面的框", "背景变暗的弹窗"]   # 外行会怎么描述它，用于大白话搜索
phrases_en: ["popup that blocks the page", "dark overlay dialog"]
---
```

> ⚠️ 值里如果含有英文冒号 `: `（例如 `platformer: the player...`），整个值要用双引号包起来，否则 YAML 解析失败。

## 4. 内容规则（最重要）

1. **大白话测试**：`plain_zh` / `plain_en` 必须是**一句话**，不能出现其他未解释的术语。想象读者是你妈。
2. **prompt 必须能直接用**：复制粘贴给 AI 就能得到正确结果。要描述一个具体场景，不要写"使用 modal 组件"这种空话。
3. **中英文都要写**，而且英文要地道，不是中文的机翻。英文界面不显示任何中文：`aliases` 里的中文别名只在中文界面显示。
4. **phrases 写外行的话**：`phrases_zh` / `phrases_en` 各写 2～3 条"不知道这个词的人会怎么搜"，不要出现术语本身。
5. **相近词对比**：正文里必须有一个「和 X 有什么区别」小节，至少对比 `related` 里的一个词。
6. **原创，不许搬运**：可以参考任何网站来决定"收录哪些词"，但**解释、例子、prompt、图片必须自己写/自己做**。禁止复制其他术语网站、文档、博客的句子或截图。拿不准就重写。
7. **不确定就别编**：如果你不确定一个术语的准确含义或出处，在 PR 描述里写明，不要编造历史典故。

## 5. demo 规则

- 配色、字体、圆角照 [DESIGN.md](DESIGN.md) 来：强调色用 `--ac`（亮色 `#f5c400`，暗色 `#ffe14d`，黄底配黑字），按钮用胶囊形。

- `demo.html`：**单文件、零外部依赖**（不许引 CDN、字体、图片外链），不许 `fetch`、不许访问 `localStorage`，整体 < 30KB。它会被放进沙盒 iframe 展示。
- 支持亮色和暗色（用 `prefers-color-scheme`）。
- **demo 里的文字要分语言**：英文页面不能出现任何中文。页面会用 `demo.html?lang=en` 打开英文版。在 `<script>` 开头加上这一行：
  ```js
  const L=new URLSearchParams(location.search).get('lang')==='en',T=(z,e)=>L?e:z;document.documentElement.lang=L?'en':'zh';document.querySelectorAll('t').forEach(x=>x.textContent=T(x.getAttribute('z'),x.getAttribute('e')));
  ```
  HTML 里的文字写成 `<t z="删除" e="Delete"></t>`，脚本里的文字写成 `T('删除','Delete')`。不要写"删除 / Delete"这种中英混排。
- demo 只演示这一个概念，越简单越好，要让外行一眼看懂（画真正的图形，不要用字符画）。游戏 demo 的主角用字符画的吉祥物 Marky，见 DESIGN.md。
- 展示框高 340px，内容（包括点开后的弹层）要放得下，不能被裁掉。用 canvas 时，CSS 必须写 `width:100%;height:100%`，否则在高分屏（Retina）上会被放大一倍、只露出左上角。提交前用 2 倍屏幕密度看一眼。
- GIF / 视频：自己录制或自己生成，≤ 2MB，不含任何商业游戏截图或受版权保护的角色。

## 6. 正文模板

中文写在 `index.md`，英文写在 `en.md`，结构一致。英文要按英文读者的习惯重写，不要逐字翻译。

`index.md` 正文：
```markdown
## 它是什么
2～4 句话展开解释。

## 什么时候用
- 场景 1

## 和 Drawer 有什么区别
| | Modal | Drawer |
|---|---|---|
| 出现位置 | 屏幕中间 | 屏幕边缘滑出 |

## 常见误用（可选）
```

`en.md`：
```markdown
## What it is
## When to use
## Modal vs Drawer
## Common mistakes (optional)
```

## 7. 提交前自检

```bash
npm run check   # schema 校验 + 构建
```

通过后再提 PR，并在 PR 描述里勾选模板中的检查清单。
PR 描述中注明：`Generated with: <工具名>`。AI 生成的 PR 不丢人，隐瞒才丢人。
