---
term_en: "Upscaling"
term_zh: "高清放大"
aliases: ["Upscale", "Super Resolution", "AI 放大", "超分辨率"]
domain: ai-art
category: technique
plain_zh: "把一张小图放大成大图，同时让 AI 补出清晰的细节。"
plain_en: "Enlarging a small image while the AI fills in crisp detail."
prompt_zh: "把这张 1024×1024 的插画用 AI 高清放大 4 倍到 4096×4096，用于打印 A3 海报，保留原有线条和颜色，补充清晰的纹理细节，不要改变人物长相。"
prompt_en: "Upscale this 1024×1024 illustration 4× to 4096×4096 for an A3 print, keeping the original lines and colors, adding crisp texture detail, without changing the character's face."
related: ["image-to-image", "inpainting"]
demo: demo.html
phrases_zh: ["把图片变高清", "放大不模糊"]
phrases_en: ["make picture higher resolution", "enlarge without blur"]
---
## 它是什么
普通放大只是把像素拉大，会糊。AI 放大会**根据内容猜出缺失的细节**，让大图依然清晰。但它是"猜"的，放大倍数太高可能会改掉原有细节。

## 什么时候用
- 打印海报、做壁纸
- AI 图分辨率不够时

## 和 Image-to-Image 有什么区别
| | Upscaling | Image-to-Image |
|---|---|---|
| 目标 | 变大、变清晰 | 变成一张新图 |
| 内容会变吗 | 基本不变 | 可能大变 |

## 常见误用
- 放大倍数太高，人脸被"脑补"成另一个人。
