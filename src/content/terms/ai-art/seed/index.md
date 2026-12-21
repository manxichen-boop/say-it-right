---
term_en: "Seed"
term_zh: "种子"
aliases: ["Seed Number", "随机种子", "Seed 值"]
domain: ai-art
category: technique
plain_zh: "一串数字，决定 AI 生图的随机起点；用同一个数字能生成几乎一样的图。"
plain_en: "A number that sets the random starting point of an image; reuse it to get nearly the same image again."
prompt_zh: "用 seed 1234 生成一张「雨夜街头的红伞少女」，满意后保持 seed 不变，只把提示词里的「红伞」改成「黄伞」，对比两张图的差别。"
prompt_en: "Generate \"a girl with a red umbrella on a rainy night street\" with seed 1234. Once happy, keep the seed and change only \"red umbrella\" to \"yellow umbrella\" to compare the two."
related: ["negative-prompt", "image-to-image"]
demo: demo.html
phrases_zh: ["生成同一张图的数字", "固定随机"]
phrases_en: ["number to get the same image again", "lock the randomness"]
---
## 它是什么
AI 生图从一片随机噪点开始，seed 就是这片噪点的"编号"。**同样的提示词 + 同样的 seed + 同样的设置 = 几乎一样的图**。固定 seed 再微调提示词，就能看清每个词改变了什么。

## 什么时候用
- 复现一张满意的图
- 只改一个细节做对比

## 和 Negative Prompt 有什么区别
| | Seed | Negative Prompt |
|---|---|---|
| 控制的是 | 随机起点 | 不要什么内容 |
| 写法 | 一个数字 | 一串词 |
