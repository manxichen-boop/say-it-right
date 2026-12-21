---
term_en: "Level of Detail (LOD)"
term_zh: "细节层次"
aliases: ["LOD", "多细节层次", "远景简化"]
domain: game
category: tech
plain_zh: "离镜头近的东西用精细模型，远的换成简化版，省下性能又看不出来。"
plain_en: "Use detailed models up close and simpler versions far away, saving performance without anyone noticing."
prompt_zh: "给场景里的树加 3 级 LOD：20 米内用 5000 面的模型，20~60 米用 800 面，60 米外换成一张永远朝向镜头的图片；切换时 0.3 秒淡入淡出。"
prompt_en: "Give trees 3 LOD levels: the 5,000-triangle model within 20 m, an 800-triangle one from 20–60 m, and a camera-facing image beyond 60 m. Cross-fade over 0.3 s when switching."
related: ["frame-rate", "fog-of-war"]
demo: demo.html
phrases_zh: ["远处的东西画得简单点", "优化大场景"]
phrases_en: ["simplify far away objects", "open world optimization"]
---
## 它是什么
远处的东西在屏幕上只有几个像素，画得再细也看不出来。LOD 为同一个东西准备几套精细程度不同的版本，按距离自动换，大场景才能跑得动。

## 什么时候用
- 开放世界、森林、城市这类东西很多的场景
- 手机等性能有限的设备

## 和 Fog 有什么区别
| | LOD | Fog |
|---|---|---|
| 做法 | 远处换简化模型 | 远处干脆藏在雾里 |
| 看起来 | 几乎看不出 | 有一种朦胧感 |

## 常见误用
- 切换距离太近，玩家能看到模型"啪"地变形。
