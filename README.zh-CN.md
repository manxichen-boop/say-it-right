<div align="center">

<img src="docs/readme/banner-zh.png" alt="Say It Right · 行业黑话图鉴" width="100%">

### 你不是不会做，只是不知道它叫什么。

[![English](https://img.shields.io/badge/English-README-555?style=for-the-badge)](README.md)
[![中文](https://img.shields.io/badge/中文-当前-ffd60a?style=for-the-badge&labelColor=111)](README.zh-CN.md)

[![词条](https://img.shields.io/badge/词条-194-ffd60a?style=flat-square&labelColor=111)](#-里面有什么)
[![欢迎 PR](https://img.shields.io/badge/PR-欢迎-brightgreen?style=flat-square)](#-一起来写)
[![代码 MIT](https://img.shields.io/badge/代码-MIT-blue?style=flat-square)](#-license)

**[🌐 打开字典](https://manxichen-boop.github.io/say-it-right/zh/)** · [这是什么](#-这是什么) · [里面有什么](#-里面有什么) · [一起来写](#-一起来写) · [用 AI 贡献](#-用-ai-贡献)

</div>

---

## 👋 这是什么

一本帮你找到"那个词"的字典。词说对了，AI 才知道你要什么。

| | |
|---|---|
| **你脑子里想的** | "中间弹出来一个框，后面的页面会变暗" |
| **它其实叫** | **模态框（Modal）** |
| **你可以这样告诉 AI** | "点击「删除」时弹出一个居中的模态框，背景变暗，有确认和取消两个按钮。" |

AI 时代，我们需要的不再是知识，而是术语。只要说得出想要什么，就能把它做出来。

<div align="center">
  <a href="https://manxichen-boop.github.io/say-it-right/zh/"><img src="docs/readme/home-zh.png" alt="首页" width="92%"></a>
</div>

## 📖 里面有什么

每个词都有这四样：

- 💬 **一句大白话**，告诉你它是什么
- 🎮 **一个演示**，能看，有的还能点
- 📋 **一句 prompt**，复制给 AI 就能用
- ⚖️ **一个对比**，讲清它和相近的词差在哪

不知道叫什么也能搜。输入"弹出来挡住页面的框"，就能找到模态框。

<details>
<summary><b>看几张截图</b></summary>
<br>
<img src="docs/readme/search-zh.png" alt="用描述来搜索" width="100%">
<br><br>
<img src="docs/readme/term-zh.png" alt="词条页" width="100%">
<br><br>
<img src="docs/readme/game-zh.png" alt="用像素小人演示的游戏词条" width="100%">
</details>

**已经写好：** 🖥️ 网页 / UI（51）· 🎮 游戏（57）· 🎨 AI 绘图 / 视频（45）· 📈 产品 / 商业（41）

**还空着：** 📷 摄影剪辑 · 🔤 平面设计 · 🎵 音乐 · 💻 编程 · 📣 营销 · 🧊 3D

## 🤝 一起来写

这是一个为爱发电的项目，欢迎任何形式的帮忙。你精通哪个领域，就一定知道这本字典还缺什么。不会写代码也没关系。

| 我想… | 怎么做 |
|---|---|
| ✏️ **改一句话** | 在 [`src/content/terms`](src/content/terms) 里打开那个词，点 GitHub 上的铅笔图标，改完提交 PR。 |
| ➕ **加一个词** | [让 AI 帮你写](#-用-ai-贡献)，或者[自己动手写](#-自己动手写)。 |
| 🌱 **开一个新领域** | [提一个 issue](https://github.com/manxichen-boop/say-it-right/issues/new?template=new-domain.yml)，写上领域名和你想收的 5～10 个词。 |
| 💡 **只是想推荐一个词** | [提一个 issue](https://github.com/manxichen-boop/say-it-right/issues/new/choose)，告诉我们是哪个词。 |

只有一条规矩：用自己的话写，不要照搬别的网站的文字和图片。

## 🤖 用 AI 贡献

> [!IMPORTANT]
> **先让你的 AI 读 [`AGENTS.md`](AGENTS.md)。** 这是专门写给 AI 看的说明：要建哪些文件、怎么写、提交前检查什么，里面都有。

1. Fork 这个仓库，用 Claude Code、Cursor、Codex 或其他 AI 编程工具打开。
2. 把下面这段发给它，第一行换成你想加的词：

```text
我想给这本字典加一个词：「子弹时间」（游戏领域）。
先完整阅读 AGENTS.md 并照着做，做演示之前再读 DESIGN.md。
先确认这个词还没有被收录，然后用你自己的话来写。
最后运行 npm run check，有报错就修好。
```

3. 自己读一遍：外行看得懂吗？那句 prompt 真的好用吗？
4. 提交 PR，顺便写一下你用的是哪个 AI。

## 📝 自己动手写

每个词就是一个文件夹。最简单的办法是复制一个现成的，再改内容：

```
src/content/terms/ui/modal/
├── index.md     ← 这个词、一句话解释、prompt 和中文正文
├── en.md        ← 英文正文
└── demo.html    ← 演示
```

想在自己电脑上看效果（需要先装 [Node.js](https://nodejs.org)）：

```bash
npm install
npm run dev     # 然后打开 http://localhost:4321/say-it-right/
npm run check   # 提交 PR 之前跑一遍
```

## 🌟 贡献者

<div align="center">

<a href="https://github.com/manxichen-boop/say-it-right/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=manxichen-boop/say-it-right" alt="贡献者">
</a>

<br><br>

<a href="https://star-history.com/#manxichen-boop/say-it-right&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=manxichen-boop/say-it-right&type=Date&theme=dark">
    <img alt="Star History" src="https://api.star-history.com/svg?repos=manxichen-boop/say-it-right&type=Date" width="600">
  </picture>
</a>

</div>

## 📄 License

代码采用 [MIT](LICENSE)，词条内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。

<div align="center">
<sub>看懂了就点个 ⭐，让下一个"不知道它叫什么"的人也能找到这里。</sub>
</div>
