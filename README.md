<div align="center">

<img src="docs/readme/banner-en.png" alt="Say It Right · Industry Jargon, Explained" width="100%">

### You can build it. You just don't know what it's called.

[![English](https://img.shields.io/badge/English-current-ffd60a?style=for-the-badge&labelColor=111)](README.md)
[![中文](https://img.shields.io/badge/中文-README-555?style=for-the-badge)](README.zh-CN.md)

[![Terms](https://img.shields.io/badge/terms-194-ffd60a?style=flat-square&labelColor=111)](#-whats-inside)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](#-contribute)
[![Code MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](#-license)

**[🌐 Open the dictionary](https://manxichen-boop.github.io/say-it-right/en/)** · [What is this?](#-what-is-this) · [What's inside](#-whats-inside) · [Contribute](#-contribute) · [Contribute with AI](#-contribute-with-ai)

</div>

---

## 👋 What is this?

A dictionary that helps you find the right word, so your AI knows what you mean.

| | |
|---|---|
| **What's in your head** | "That box that pops up in the middle and makes the page go dark" |
| **What it's called** | **Modal** |
| **What you tell the AI** | "When Delete is clicked, show a centered modal with a dimmed backdrop and Confirm / Cancel buttons." |

In the AI era, you no longer need to know how everything is made. You need to be able to say what you want. Say it right, and you can make it.

<div align="center">
  <a href="https://manxichen-boop.github.io/say-it-right/en/"><img src="docs/readme/home-en.png" alt="Home page" width="92%"></a>
</div>

## 📖 What's inside

Every term gives you four things:

- 💬 **One plain sentence** that says what it is
- 🎮 **A demo** you can watch or click
- 📋 **A prompt** you can copy straight to your AI
- ⚖️ **A comparison** with the words people mix it up with

Don't know the word? Search for what it looks like. "Popup that blocks the page" finds Modal.

<details>
<summary><b>See some screenshots</b></summary>
<br>
<img src="docs/readme/search-en.png" alt="Search by description" width="100%">
<br><br>
<img src="docs/readme/term-en.png" alt="A term page" width="100%">
<br><br>
<img src="docs/readme/game-en.png" alt="A game term, shown with pixel fighters" width="100%">
</details>

**Ready to read:** 🖥️ Web & UI (51) · 🎮 Games (57) · 🎨 AI image & video (45) · 📈 Product & business (41)

**Still empty:** 📷 Photo & video editing · 🔤 Graphic design · 🎵 Music · 💻 Programming · 📣 Marketing · 🧊 3D

## 🤝 Contribute

This is a passion project, and all help is welcome. If you know a field well, you already know things this dictionary is missing. You don't need to be a programmer.

| I want to… | How |
|---|---|
| ✏️ **Fix a sentence** | Open the term in [`src/content/terms`](src/content/terms), click the pencil icon on GitHub, and send a pull request. |
| ➕ **Add a term** | [Let your AI do it](#-contribute-with-ai), or [write it by hand](#-contribute-by-hand). |
| 🌱 **Start a new field** | [Open an issue](https://github.com/manxichen-boop/say-it-right/issues/new?template=new-domain.yml) with the field and 5–10 terms you'd like to see. |
| 💡 **Just suggest a word** | [Open an issue](https://github.com/manxichen-boop/say-it-right/issues/new/choose) and tell us the word. |

One rule: use your own words. Please don't copy text or images from other sites.

## 🤖 Contribute with AI

> [!IMPORTANT]
> **Tell your AI to read [`AGENTS.md`](AGENTS.md) first.** It is the guide written for AI: which files to create, how to write them, and what to check before sending.

1. Fork this repo and open it in Claude Code, Cursor, Codex or any AI coding tool.
2. Paste this, and change the word in the first line:

```text
I want to add the term "Bullet time" (games) to this dictionary.
Read AGENTS.md first and follow it. Read DESIGN.md before making the demo.
Check that the term isn't already here, then write it in your own words.
Run npm run check at the end and fix anything that fails.
```

3. Read the result yourself. Would someone outside the field understand it? Does the prompt really work?
4. Send a pull request and mention which AI you used.

## 📝 Contribute by hand

Each term is one folder. The easiest way is to copy an existing one and change it:

```
src/content/terms/ui/modal/
├── index.md     ← the word, the one-sentence explanation, the prompt, and the Chinese text
├── en.md        ← the English text
└── demo.html    ← the demo
```

To see it on your computer (you need [Node.js](https://nodejs.org)):

```bash
npm install
npm run dev     # then open http://localhost:4321/say-it-right/
npm run check   # run this before sending your pull request
```

## 🌟 Contributors

<div align="center">

<a href="https://github.com/manxichen-boop/say-it-right/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=manxichen-boop/say-it-right" alt="Contributors">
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

Code under [MIT](LICENSE). Term content under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

<div align="center">
<sub>If it helped, leave a ⭐ so the next person who "can't name it" finds this too.</sub>
</div>
