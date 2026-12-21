---
term_en: "Outpainting"
term_zh: "扩图"
aliases: ["Canvas Extension", "Generative Expand", "画面扩展", "向外扩展"]
domain: ai-art
category: technique
plain_zh: "让 AI 在原图的边框外面继续往外画，把画面变大。"
plain_en: "Have the AI keep painting beyond the original edges to make the picture bigger."
prompt_zh: "把这张 1:1 的人像扩图成 16:9 横版：左右两侧补画出咖啡馆的室内环境，保持原有人物和光线不变，新画出的部分与原图无缝衔接。"
prompt_en: "Outpaint this 1:1 portrait into a 16:9 landscape: extend the café interior on the left and right, keep the original person and lighting unchanged, and make the new areas blend seamlessly."
related: ["inpainting", "aspect-ratio"]
demo: demo.html
phrases_zh: ["把图片往外扩", "补全画面外面的内容"]
phrases_en: ["make the picture wider", "extend image beyond the edges"]
---
## 它是什么
扩图让 AI **想象画框外面是什么**，并补画出来。常用来把竖图改成横图、给主体留出更多空间，或者把一张图变成更大的场景。

## 什么时候用
- 改变画幅比例
- 给海报、封面留出写字的位置

## 和 Inpainting 有什么区别
| | Outpainting | Inpainting |
|---|---|---|
| 画在哪里 | 原图边框以外 | 图片内部的一块 |
| 用途 | 扩大画面 | 修改、替换 |
