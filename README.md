<div align="center">

<img src="docs/readme/banner-en.png" alt="Say It Right · Industry Jargon, Explained" width="100%">

### You can build it. You just don't know what it's called.

In the AI era, what you are missing is rarely knowledge. It is the right word. If you can describe what you want, you can make it.

Here is industry jargon in plain words, with a demo you can watch or poke, and a prompt you can hand straight to your AI.

[![English](https://img.shields.io/badge/English-current-ffd60a?style=for-the-badge&labelColor=111)](README.md)
[![中文](https://img.shields.io/badge/中文-README-555?style=for-the-badge)](README.zh-CN.md)

[![Live site](https://img.shields.io/badge/Live-manxichen--boop.github.io-111?style=flat-square&logo=githubpages&logoColor=white)](https://manxichen-boop.github.io/say-it-right/)
[![Terms](https://img.shields.io/badge/terms-194-ffd60a?style=flat-square&labelColor=111)](#️-domains)
[![Domains](https://img.shields.io/badge/domains-4%20live%20·%206%20to%20write-ffd60a?style=flat-square&labelColor=111)](#️-domains)
[![Astro](https://img.shields.io/badge/Astro-5-ff5d01?style=flat-square&logo=astro&logoColor=white)](https://astro.build)
[![Code MIT](https://img.shields.io/badge/code-MIT-blue?style=flat-square)](#-license)
[![Content CC BY-SA 4.0](https://img.shields.io/badge/content-CC%20BY--SA%204.0-lightgrey?style=flat-square)](#-license)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](#-write-with-us)

[News](#-news) · [Features](#-features) · [Tour](#-a-quick-tour) · [Domains](#️-domains) · [Start a domain](#-start-a-domain) · [Write with us](#-write-with-us) · [Run locally](#-run-locally) · [Roadmap](#️-roadmap)

</div>

---

> [!TIP]
> **💛 This is a passion project: open source, no company behind it, and nobody gets paid.** If you know a field well, pull requests are welcome. Polishing one sentence, fixing a mistake or adding a few terms all help. Photo & video editing, graphic design & type, music & audio, programming, marketing & advertising, and 3D modeling have no terms yet. [Want to start one? →](#-start-a-domain)

<div align="center">
  <a href="https://manxichen-boop.github.io/say-it-right/en/"><img src="docs/readme/home-en.png" alt="Home page" width="92%"></a>
</div>

## 📰 News

- **2026-12** 🚀 Launch: 4 domains, 194 terms, a demo for every single one.
- **2026-12** ☕ Meet Marky, a steaming teacup drawn in characters. It jumps, dashes and takes hits for you in the game demos.
- **2026-12** 🥊 Nine fighting-game words now star original pixel fighters: anticipation, follow-through, animation cancel, hitbox, hitstop, knockback, combo, i-frames and parry. Slow them down to see every phase.

## ✨ Features

| | |
|---|---|
| 🔎 **Fuzzy search** | Type "that box that pops up" and still land on Modal. Aliases work in both languages. |
| 💬 **One plain sentence** | Every term opens with what it is in everyday words, then when to use it. |
| 🎮 **A demo for every term** | UI terms are real, clickable components. Game, AI-art and product terms are clear animated diagrams. |
| 📋 **Copy-ready prompt** | A ready-made line you can paste into Cursor, Claude or Midjourney. |
| ⚖️ **Compared with look-alikes** | Modal vs. Drawer, retention vs. engagement, side by side. |
| 🌗 **Bilingual, light & dark** | Every term in English and Chinese, following your system theme. |

## 📖 A quick tour

<details open>
<summary><b>🔎 Fuzzy search</b>: a rough idea is enough</summary>
<br>
<img src="docs/readme/search-en.png" alt="Fuzzy search" width="100%">
</details>

<details>
<summary><b>📄 Term page</b>: explanation, demo, prompt, comparisons</summary>
<br>
<img src="docs/readme/term-en.png" alt="Term page" width="100%">
</details>

<details>
<summary><b>🎮 Game demo</b>: pixel fighters show hitstop in slow motion</summary>
<br>
<img src="docs/readme/game-en.png" alt="Game demo" width="100%">
</details>

## 🗂️ Domains

| Domain | Terms | Status |
|---|:-:|---|
| 🖥️ Web & UI Design | 51 | ✅ Live · interactive demos |
| 🎮 Games | 57 | ✅ Live · animated demos |
| 🎨 AI Image & Video | 45 | ✅ Live · animated demos |
| 📈 Product & Business | 41 | ✅ Live · animated demos |
| 📷 Photo & Video Editing | – | 🌱 Not started, contributions welcome |
| 🔤 Graphic Design & Typography | – | 🌱 Not started, contributions welcome |
| 🎵 Music & Audio | – | 🌱 Not started, contributions welcome |
| 💻 Programming | – | 🌱 Not started, contributions welcome |
| 📣 Marketing & Advertising | – | 🌱 Not started, contributions welcome |
| 🧊 3D & Modeling | – | 🌱 Not started, contributions welcome |
| ➕ Your own field | – | [Start one](#-start-a-domain) |

## 🌱 Start a domain

Do it for fun, and write as much or as little as you like. No assignments, no deadlines.

1. **Open an issue to say hi**, using the "New domain" template. Name the domain and the first 5–10 terms you have in mind, so nobody writes the same thing twice.
2. **Register the domain**: add its key (e.g. `photo`) to the `domain` list in `src/content.config.ts`, then give it English and Chinese names and categories in `src/domains.ts`.
3. **Write the 5–10 most common terms first**, one folder per term (see below).
4. **Open a PR once `npm run check` passes.** After it merges, you show up in the contributors list below.

> [!NOTE]
> Write everything in your own words. Other glossaries are fine as a checklist of which terms to cover, but never copy their explanations, images or prompts.

## 🤝 Write with us

**The easiest way to help is polishing.** If an explanation is off, sounds stiff, or its prompt does not work well, edit that term and open a PR. No need to ask first.

To add a new term:

**Each term is one folder.** No front-end skills needed:

```
src/content/terms/ui/modal/
├── index.md     ← term, aliases, one-liner, prompt, Chinese body
├── en.md        ← English body
└── demo.html    ← single-file demo (interactive component or animated diagram)
```

1. Fork the repo and copy an existing term folder
2. `npm install && npm run check`
3. Open a PR

<details>
<summary><b>🤖 Using an AI to help? Paste this</b></summary>

```text
Read AGENTS.md and DESIGN.md in this repo, then add a new term under
src/content/terms/<domain>/<term-slug>/: index.md (Chinese), en.md (English)
and demo.html (single-file demo). Explain it in your own words: one plain
sentence first, then when to use it and which look-alike it gets confused with.
Finish by running npm run check and make sure it passes.
```

</details>

## 🚀 Run locally

```bash
git clone https://github.com/manxichen-boop/say-it-right.git
cd say-it-right
npm install
npm run dev     # http://localhost:4321/say-it-right/  (English at /en/, Chinese at /zh/)
npm run check   # validate every term and run a full build
```

## 🗺️ Roadmap

- [x] 4 launch domains, 194 terms, every one with a demo
- [x] Fuzzy search, first-visit tour, English and Chinese
- [x] Marky the mascot
- [x] Pixel fighting stage for the game domain
- [ ] A first batch of terms for each of the other 6 domains
- [ ] Long term: 10 domains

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
