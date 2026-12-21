---
term_en: "Inpainting"
term_zh: "局部重绘"
aliases: ["Inpaint", "Generative Fill", "局部修改", "涂抹重绘"]
domain: ai-art
category: technique
plain_zh: "在图上涂出一块区域，只让 AI 重新画这一块，其他地方不动。"
plain_en: "Paint over one area of an image and have the AI redraw only that part, leaving the rest untouched."
prompt_zh: "用局部重绘修改这张照片：只涂抹人物手里的咖啡杯区域，提示词写「一本打开的书」，保持人物、光线和背景不变，新物体的光影要和原图一致。"
prompt_en: "Use inpainting on this photo: mask only the coffee cup in the person's hands, prompt \"an open book\", keep the person, lighting and background unchanged, and match the new object's light and shadow to the original."
related: ["outpainting", "image-to-image"]
demo: demo.html
phrases_zh: ["只改图上一小块", "把某个东西换掉"]
phrases_en: ["change just one part of a picture", "replace an object in the image"]
---
## 它是什么
局部重绘用"蒙版"圈出要改的区域，AI **只重画这一块**，并尽量和周围融合。修掉多余的东西、换衣服、修手指都靠它。

## 什么时候用
- 修瑕疵：多余手指、路人、杂物
- 换掉图里的某个物体或衣服

## 和 Outpainting 有什么区别
| | Inpainting | Outpainting |
|---|---|---|
| 画在哪里 | 图片内部的一块 | 图片边框以外 |
| 用途 | 修改、替换 | 扩大画面 |
