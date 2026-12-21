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
├── index.md        # 必须：frontmatter + 正文
├── demo.html       # UI 类：可交互 demo（二选一）
└── demo.gif / .mp4 # 游戏等难以交互的领域：动图或短视频（二选一，≤ 2MB）
```

- `<slug>`：英文小写，单词用 `-` 连接，与英文术语一致，例如 `coyote-time`、`bento-grid`
- 动手前先搜索全仓库，**确认这个词（及其别名）还不存在**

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
---
```

> ⚠️ 值里如果含有英文冒号 `: `（例如 `platformer: the player...`），整个值要用双引号包起来，否则 YAML 解析失败。

## 4. 内容规则（最重要）

1. **大白话测试**：`plain_zh` / `plain_en` 必须是**一句话**，不能出现其他未解释的术语。想象读者是你妈。
2. **prompt 必须能直接用**：复制粘贴给 AI 就能得到正确结果。要描述一个具体场景，不要写"使用 modal 组件"这种空话。
3. **中英文都要写**，而且英文要地道，不是中文的机翻。
4. **相近词对比**：正文里必须有一个「和 X 有什么区别」小节，至少对比 `related` 里的一个词。
5. **原创，不许搬运**：可以参考任何网站来决定"收录哪些词"，但**解释、例子、prompt、图片必须自己写/自己做**。禁止复制其他术语网站、文档、博客的句子或截图。拿不准就重写。
6. **不确定就别编**：如果你不确定一个术语的准确含义或出处，在 PR 描述里写明，不要编造历史典故。

## 5. demo 规则

- `demo.html`：**单文件、零外部依赖**（不许引 CDN、字体、图片外链），不许 `fetch`、不许访问 `localStorage`，整体 < 30KB。它会被放进沙盒 iframe 展示。
- 支持亮色和暗色（用 `prefers-color-scheme`）。
- demo 只演示这一个概念，越简单越好。
- GIF / 视频：自己录制或自己生成，≤ 2MB，不含任何商业游戏截图或受版权保护的角色。

## 6. 正文模板

```markdown
## 它是什么 / What it is
2～4 句话展开解释。

## 什么时候用 / When to use
- 场景 1
- 场景 2

## 和 Drawer 有什么区别 / Modal vs Drawer
| | Modal | Drawer |
|---|---|---|
| 出现位置 | 屏幕中间 | 屏幕边缘滑出 |

## 常见误用 / Common mistakes（可选）
```

## 7. 提交前自检

```bash
npm run check   # schema 校验 + 构建
```

通过后再提 PR，并在 PR 描述里勾选模板中的检查清单。
PR 描述中注明：`Generated with: <工具名>`。AI 生成的 PR 不丢人，隐瞒才丢人。
