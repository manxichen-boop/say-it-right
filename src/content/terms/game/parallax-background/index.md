---
term_en: "Parallax Background"
term_zh: "视差背景"
aliases: ["Parallax Layers", "多层卷轴", "视差滚动"]
domain: game
category: visuals
plain_zh: "背景分成好几层，近的移动快、远的移动慢，2D 画面一下就有了纵深。"
plain_en: "The background is split into layers: near ones move fast, far ones slow, giving a flat 2D scene depth."
prompt_zh: "给横版关卡加 4 层视差背景：天空不动，远山以镜头速度的 0.2 倍移动，树林 0.5 倍，前景草丛 1.3 倍并且半透明，所有层都能无缝循环。"
prompt_en: "Add a 4-layer parallax background to the side-scroller: sky fixed, far mountains at 0.2x camera speed, trees at 0.5x, foreground grass at 1.3x and semi-transparent. All layers loop seamlessly."
related: ["camera-lerp", "tilemap"]
demo: demo.html
phrases_zh: ["背景一层层移动速度不一样", "远山慢近处快"]
phrases_en: ["layers move at different speeds", "depth in 2d side scroller"]
---
## 它是什么
坐车看窗外时，近处的树飞快掠过，远山几乎不动。视差背景就是照这个现象，把背景分层，越远的层动得越慢。

## 什么时候用
- 横版过关、跑酷游戏
- 想让 2D 画面更有空间感

## 和 Parallax Scrolling 有什么区别
| | Parallax Background | Parallax Scrolling |
|---|---|---|
| 出现在 | 游戏关卡 | 网页 |
| 跟着什么动 | 镜头移动 | 页面滚动 |

## 常见误用
- 前景层太花太大，挡住了玩家要看的平台。
