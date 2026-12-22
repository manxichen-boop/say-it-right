<div align="center">

<img src="docs/readme/banner-zh.png" alt="Say It Right · 行业黑话图鉴" width="100%">

### 你不是不会做，只是不知道它叫什么。

把行业黑话翻成大白话，配一个能看能玩的 demo，再给一句能直接丢给 AI 的 prompt。

[![English](https://img.shields.io/badge/English-README-555?style=for-the-badge)](README.en.md)
[![中文](https://img.shields.io/badge/中文-当前-ffd60a?style=for-the-badge&labelColor=111)](README.md)

[![在线访问](https://img.shields.io/badge/在线访问-manxichen--boop.github.io-111?style=flat-square&logo=githubpages&logoColor=white)](https://manxichen-boop.github.io/say-it-right/)
[![词条](https://img.shields.io/badge/词条-194-ffd60a?style=flat-square&labelColor=111)](#️-领域)
[![领域](https://img.shields.io/badge/领域-4%20上线%20·%206%20招募中-ffd60a?style=flat-square&labelColor=111)](#️-领域)
[![Astro](https://img.shields.io/badge/Astro-5-ff5d01?style=flat-square&logo=astro&logoColor=white)](https://astro.build)
[![代码 MIT](https://img.shields.io/badge/代码-MIT-blue?style=flat-square)](#-license)
[![内容 CC BY-SA 4.0](https://img.shields.io/badge/内容-CC%20BY--SA%204.0-lightgrey?style=flat-square)](#-license)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](#-一起来写)

[动态](#-动态) · [特点](#-特点) · [看看长什么样](#-看看长什么样) · [领域](#️-领域) · [认领领域](#-认领一个领域) · [一起来写](#-一起来写) · [本地运行](#-本地运行) · [路线图](#️-路线图)

</div>

---

> [!TIP]
> **🙋 6 个领域正在招人。** 摄影剪辑、平面排版、音乐音频、编程开发、市场营销、3D 建模都还空着。你懂哪一行，就来当那一行的第一位作者，[看怎么认领 →](#-认领一个领域)

<div align="center">
  <a href="https://manxichen-boop.github.io/say-it-right/zh/"><img src="docs/readme/home-zh.png" alt="首页" width="92%"></a>
</div>

## 📰 动态

- **2026-12** 🚀 首发上线：4 个领域、194 个词条，每个词条都有 demo。
- **2026-12** ✏️ 吉祥物 Marky 登场：一支盖着笔帽、用字符画出来的荧光笔，在游戏 demo 里替你跳、跑、挨打。
- **即将到来** 🥊 极简素体格斗场景（three.js），把"前摇""打击停顿""无敌帧"这类手感词放进同一个场景里演示。

## ✨ 特点

| | |
|---|---|
| 🔎 **说不准也能搜到** | 模糊搜索，打"弹出来那个框"也能找到 Modal；中英文、别名都认。 |
| 💬 **一句大白话** | 每个词先用一句话讲清楚它是什么，再讲什么时候用。 |
| 🎮 **每个词都有 demo** | UI 词是能点的真组件；游戏、AI 绘图、产品词是清楚的动画图解。 |
| 📋 **一键复制 prompt** | 附一句写好的提示词，复制给 Cursor、Claude、Midjourney 就能用。 |
| ⚖️ **和近义词比一比** | Modal 和 Drawer、留存和活跃，到底差在哪，放在一起说。 |
| 🌗 **中英双语 · 深浅色** | 每个词条都有中英两版，跟随系统深浅色。 |

## 📖 看看长什么样

<details open>
<summary><b>🔎 模糊搜索</b>：只记得个大概也行</summary>
<br>
<img src="docs/readme/search-zh.png" alt="模糊搜索" width="100%">
</details>

<details>
<summary><b>📄 词条页</b>：解释、demo、prompt、近义词对比</summary>
<br>
<img src="docs/readme/term-zh.png" alt="词条页" width="100%">
</details>

<details>
<summary><b>🎮 游戏 demo</b>：Marky 亲自上场</summary>
<br>
<img src="docs/readme/game-zh.png" alt="游戏 demo" width="100%">
</details>

## 🗂️ 领域

| 领域 | 词条 | 状态 |
|---|:-:|---|
| 🖥️ 网页 / UI 设计 | 51 | ✅ 已上线 · 可交互 demo |
| 🎮 游戏 | 57 | ✅ 已上线 · 动画 demo |
| 🎨 AI 绘图 / 视频 | 45 | ✅ 已上线 · 动画 demo |
| 📈 产品 / 商业 | 41 | ✅ 已上线 · 动画 demo |
| 📷 摄影与视频剪辑 | – | 🙋 招募中 |
| 🔤 平面设计与排版 | – | 🙋 招募中 |
| 🎵 音乐与音频 | – | 🙋 招募中 |
| 💻 编程开发 | – | 🙋 招募中 |
| 📣 市场营销与广告 | – | 🙋 招募中 |
| 🧊 3D 与建模 | – | 🙋 招募中 |
| ➕ 你熟悉的其他行业 | – | [来开一个](#-认领一个领域) |

## 🙋 认领一个领域

1. **开 issue 占个坑**：用「认领领域」模板，写上领域名和你打算先写的 5～10 个词，避免和别人撞车。
2. **注册领域**：在 `src/content.config.ts` 的 `domain` 列表里加上领域 key（比如 `photo`），再在 `src/domains.ts` 里补它的中英文名和分类。
3. **先写最常用的 5～10 个词**：每个词一个文件夹，格式见下面「一起来写」。
4. **`npm run check` 通过后提 PR**：合并后你就是这个领域的维护者，README 里会写上你的名字。

> [!NOTE]
> 内容必须是你自己的话。可以参考别的词典看看"该收哪些词"，但解释、图片、prompt 都不要照搬。

## 🤝 一起来写

**每个词条就是一个文件夹**，不需要懂前端：

```
src/content/terms/ui/modal/
├── index.md     ← 术语、别名、一句话解释、prompt、中文正文
├── en.md        ← 英文正文
└── demo.html    ← 单文件 demo（可交互组件或动画图解）
```

1. Fork 仓库，复制一个已有词条文件夹改一改
2. `npm install && npm run check`
3. 提 PR

<details>
<summary><b>🤖 让 AI 帮你写？复制这段给它</b></summary>

```text
请阅读这个仓库的 AGENTS.md 和 DESIGN.md，然后在 src/content/terms/<领域>/<词条英文 slug>/
下新建一个词条：index.md（中文）、en.md（英文）和 demo.html（单文件 demo）。
解释用你自己的话，先一句大白话，再讲什么时候用、和哪个近义词容易混。
写完运行 npm run check，确保通过。
```

</details>

## 🚀 本地运行

```bash
git clone https://github.com/manxichen-boop/say-it-right.git
cd say-it-right
npm install
npm run dev     # http://localhost:4321/say-it-right/  （默认英文 /en/，中文 /zh/）
npm run check   # 校验所有词条并完整构建一次
```

## 🗺️ 路线图

- [x] 4 个首发领域、194 个词条，全部配 demo
- [x] 模糊搜索、首访引导、中英双语
- [x] 吉祥物 Marky
- [ ] 游戏领域的 three.js 格斗场景
- [ ] 6 个招募中的领域各有第一批词条
- [ ] 长期目标：10 个领域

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
