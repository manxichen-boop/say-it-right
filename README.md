# Say It Right · 行业黑话图鉴

> **你不是不会做，只是不知道它叫什么。**
> You can build it. You just don't know what it's called.

在 AI 时代，做东西的门槛变成了"能不能准确描述"。Say It Right 把行业术语翻译成大白话，配上可以动手玩的 demo，还有一句能直接复制给 AI 的 prompt。

🔗 **网站**：https://manxichen-boop.github.io/say-it-right/

## 每个词条都有

- 🏷️ 中英文术语名和别名
- 💬 一句话大白话解释
- 🎮 每个词条都有 demo：UI 是能点的真组件，游戏、AI 绘图、产品是清楚的动画图解；游戏里的主角是吉祥物 Marky（一支用字符画出来的荧光笔）
- 📋 一键复制的 prompt
- ⚖️ 和相近词的区别（Modal 和 Drawer 到底差在哪？）

## 当前领域

| 领域 | 词条数 | 状态 |
|---|---|---|
| 网页 / UI 设计 | 51 | ✅ 已上线（可交互 demo） |
| 游戏 | 57 | ✅ 已上线（动画 demo） |
| AI 绘图 / 视频 | 45 | ✅ 已上线（动画 demo） |
| 产品 / 商业 | 41 | ✅ 已上线（动画 demo） |
| 摄影与视频剪辑 | 0 | 🙋 招募中 |
| 平面设计与排版 | 0 | 🙋 招募中 |
| 音乐与音频 | 0 | 🙋 招募中 |
| 编程开发 | 0 | 🙋 招募中 |
| 市场营销与广告 | 0 | 🙋 招募中 |
| 3D 与建模 | 0 | 🙋 招募中 |
| 你熟悉的其他领域？ | | [来开一个](#贡献) |

**认领"招募中"的领域**：开一个 issue 说你要做哪个领域，然后按下面的方法提 PR。新领域需要在 `src/content.config.ts` 的 `domain` 列表和 `src/domains.ts` 里各加一行，第一个 PR 先写 5～10 个最常用的词就好。

## 贡献

**每个词条就是一个文件夹**，不需要懂前端：

```
src/content/terms/ui/modal/
├── index.md     ← 术语、解释、prompt、中文正文
├── en.md        ← 英文正文
└── demo.html    ← 可选：单文件交互 demo
```

1. Fork 仓库，复制一个已有词条文件夹改一改
2. `npm install && npm run check`
3. 提 PR

用 AI 写？没问题，让它先读 [AGENTS.md](AGENTS.md)。

## 本地运行

```bash
npm install
npm run dev     # http://localhost:4321/say-it-right/  （默认英文 /en/，中文 /zh/）
```

## License

代码：MIT · 内容：CC BY-SA 4.0
