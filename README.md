# Say It Right · 行业黑话图鉴

> **你不是不会做，只是不知道它叫什么。**
> You can build it. You just don't know what it's called.

在 AI 时代，做东西的门槛变成了"能不能准确描述"。Say It Right 把行业术语翻译成大白话，配上可以动手玩的 demo，还有一句能直接复制给 AI 的 prompt。

🔗 **网站**：https://manxichen-boop.github.io/say-it-right/

## 每个词条都有

- 🏷️ 中英文术语名和别名
- 💬 一句话大白话解释
- 🎮 可交互 demo（UI）或动图（游戏）
- 📋 一键复制的 prompt
- ⚖️ 和相近词的区别（Modal 和 Drawer 到底差在哪？）

## 当前领域

| 领域 | 状态 |
|---|---|
| 网页 / UI 设计 | 🚧 建设中 |
| 游戏 | 🚧 建设中 |
| 你熟悉的领域？ | [来开一个](#贡献) |

## 贡献

**每个词条就是一个文件夹**，不需要懂前端：

```
src/content/terms/ui/modal/
├── index.md     ← 术语、解释、prompt、正文
└── demo.html    ← 可选：单文件交互 demo
```

1. Fork 仓库，复制一个已有词条文件夹改一改
2. `npm install && npm run check`
3. 提 PR

用 AI 写？没问题，让它先读 [AGENTS.md](AGENTS.md)。

## 本地运行

```bash
npm install
npm run dev     # http://localhost:4321/say-it-right/
```

## License

代码：MIT · 内容：CC BY-SA 4.0
