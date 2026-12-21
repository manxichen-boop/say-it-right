---
term_en: "Negative Prompt"
term_zh: "负面提示词"
aliases: ["Negative Prompts", "反向提示词", "不要出现的内容"]
domain: ai-art
category: technique
plain_zh: "告诉 AI \"画面里不要出现什么\"的那一栏。"
plain_en: "The field where you tell the AI what should not appear in the image."
prompt_zh: "正向提示词：一位在咖啡馆看书的女孩，自然光，胶片质感。负面提示词：多余的手指，扭曲的手，文字，水印，模糊，低分辨率，过度饱和。"
prompt_en: "Prompt: a girl reading in a café, natural light, film look. Negative prompt: extra fingers, deformed hands, text, watermark, blurry, low resolution, oversaturated."
related: ["seed", "image-to-image"]
demo: demo.html
phrases_zh: ["不想让画面出现的东西", "排除不要的元素"]
phrases_en: ["things you do not want in the picture", "exclude unwanted stuff"]
---
## 它是什么
负面提示词是**单独的一栏**，写在里面的东西会被模型尽量避开。常用来去掉多余手指、文字、水印、模糊等常见问题。不是所有工具都有这一栏。

## 什么时候用
- 去掉反复出现的瑕疵
- 控制风格（比如不要卡通、不要 3D）

## 和 Seed 有什么区别
| | Negative Prompt | Seed |
|---|---|---|
| 控制的是 | 不要什么内容 | 随机起点，能复现同一张图 |
| 写法 | 一串词 | 一个数字 |

## 常见误用
- 在正向提示词里写"不要猫"，反而容易画出猫。要排除的东西应该放进负面提示词。
