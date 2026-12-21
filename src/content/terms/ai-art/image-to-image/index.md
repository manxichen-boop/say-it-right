---
term_en: "Image-to-Image"
term_zh: "图生图"
aliases: ["img2img", "Reference Image", "参考图生成", "垫图"]
domain: ai-art
category: technique
plain_zh: "先给 AI 一张图当参考，再让它按提示词画出一张新图。"
plain_en: "Give the AI an image as a reference, then have it make a new image guided by your prompt."
prompt_zh: "用这张手绘草图做图生图：保持草图里的构图和人物姿势，生成一张完整上色的水彩插画，重绘强度设为 0.6。"
prompt_en: "Run image-to-image on this hand-drawn sketch: keep its composition and the character's pose, and produce a fully colored watercolor illustration with a denoising strength of 0.6."
related: ["inpainting", "seed", "negative-prompt"]
demo: demo.html
phrases_zh: ["用一张图做参考生成新图", "照着草图画"]
phrases_en: ["make a new picture from my picture", "use a sketch as a reference"]
---
## 它是什么
文生图只靠文字，图生图**多给了一张参考图**，AI 会保留它的构图、颜色或姿势。"重绘强度"决定改多少：低了几乎不变，高了只剩个大概。中文圈也叫"垫图"。

## 什么时候用
- 把草图变成完整作品
- 换风格：照片变插画

## 和 Inpainting 有什么区别
| | Image-to-Image | Inpainting |
|---|---|---|
| 改动范围 | 整张图 | 只改涂抹的一块 |
| 参考图的作用 | 提供构图和颜色 | 原图大部分保持不变 |
