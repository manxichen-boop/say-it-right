---
term_en: "Perlin Noise"
term_zh: "柏林噪声"
aliases: ["Noise", "Procedural Noise", "噪声图"]
domain: game
category: tech
plain_zh: "一种\"有规律的随机\"：数值会起伏，但相邻的点变化平滑，像连绵的山。"
plain_en: "Smooth randomness: values rise and fall, but neighbouring points change gently, like rolling hills."
prompt_zh: "用柏林噪声生成地形：对每个格子取噪声值，低于 0.3 是水，0.3~0.5 沙滩，0.5~0.75 草地，高于 0.75 是山；叠加两层不同频率的噪声让海岸线更自然。"
prompt_en: "Generate terrain with Perlin noise: sample a noise value per cell; below 0.3 is water, 0.3–0.5 sand, 0.5–0.75 grass, above 0.75 mountain. Layer two noise frequencies so coastlines look natural."
related: ["procedural-generation", "tilemap"]
demo: demo.html
phrases_zh: ["自然起伏的随机地形", "随机但连续的数值"]
phrases_en: ["natural looking random terrain", "smooth random values"]
---
## 它是什么
普通随机数每个点都乱跳，像电视雪花。柏林噪声让相邻的点彼此接近，于是得到平滑起伏的"地形图"，常用来生成山、云、水波和纹理。

## 什么时候用
- 随机地图、地形高度
- 云、火焰、水面这类自然纹理

## 和 Random 有什么区别
| | Perlin Noise | Random |
|---|---|---|
| 相邻的点 | 变化平滑 | 毫无关系 |
| 看起来 | 像山脉、云 | 像电视雪花 |

## 常见误用
- 只用一层噪声，地形圆滚滚的，缺少细节。
