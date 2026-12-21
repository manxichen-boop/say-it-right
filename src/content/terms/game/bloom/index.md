---
term_en: "Bloom"
term_zh: "泛光"
aliases: ["Glow", "辉光", "光晕"]
domain: game
category: visuals
plain_zh: "亮的地方向外溢出一圈柔光，让灯、火、霓虹看起来真的在发光。"
plain_en: "Bright areas bleed a soft glow outward, so lights, fire and neon look like they really shine."
prompt_zh: "开启泛光后处理：只让亮度超过 0.8 的像素发光（霓虹招牌、子弹、火焰），光晕半径 12 像素、强度 0.6，普通墙面和角色不发光。"
prompt_en: "Turn on bloom post-processing: only pixels brighter than 0.8 glow (neon signs, bullets, flames), with a 12 px glow radius and 0.6 intensity. Walls and characters should not glow."
related: ["particle-system", "game-juice"]
demo: demo.html
phrases_zh: ["发光的东西有光晕", "霓虹灯那种发光感"]
phrases_en: ["glowing lights", "neon glow effect"]
---
## 它是什么
相机拍强光时，光会在镜头里散开。泛光模仿这个现象：先挑出画面里最亮的部分，把它模糊后叠回去，亮的东西就"发光"了。

## 什么时候用
- 霓虹、魔法、子弹、火焰这些本来就该发光的东西
- 赛博朋克、梦幻风格的画面

## 和 Lens Flare 有什么区别
| | Bloom | Lens Flare |
|---|---|---|
| 样子 | 亮处周围一圈柔光 | 镜头里一串光斑和光条 |
| 来源 | 任何很亮的东西 | 直视太阳或强光 |

## 常见误用
- 整个画面都在发光，糊成一片，看不清细节。
