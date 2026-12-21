---
term_en: "Aspect Ratio"
term_zh: "画幅比例"
aliases: ["AR", "--ar", "宽高比", "画面比例"]
domain: ai-art
category: technique
plain_zh: "图片宽和高的比例，比如横屏 16:9、竖屏 9:16、方形 1:1。"
plain_en: "The ratio of an image's width to height, like 16:9 landscape, 9:16 portrait or 1:1 square."
prompt_zh: "生成一张 9:16 竖版手机壁纸：一只鲸鱼在星空中游动，主体放在画面中下部，上方留出空间放时间和日期。"
prompt_en: "Generate a 9:16 vertical phone wallpaper: a whale swimming through a starry sky, the subject in the lower middle, leaving room at the top for the clock and date."
related: ["rule-of-thirds", "outpainting"]
demo: demo.html
phrases_zh: ["图片是横的还是竖的", "16:9 还是 9:16"]
phrases_en: ["landscape or portrait size", "image width and height shape"]
---
## 它是什么
画幅比例决定**构图空间**：16:9 适合电影感、风景；9:16 适合手机竖屏和短视频；1:1 适合头像和社交平台；3:4、4:5 适合人像。在一些工具里用 --ar 16:9 这样的参数指定。

## 什么时候用
- 按发布平台选：短视频 9:16，横屏视频 16:9
- 横版风景、竖版人像

## 和 Outpainting 有什么区别
| | Aspect Ratio | Outpainting |
|---|---|---|
| 什么时候定 | 生成之前 | 图生成之后再往外扩 |
| 能改变已有图吗 | 不能 | 能，往四周补画 |

## 常见误用
- 用方图裁成竖图，主体被切掉一半。
