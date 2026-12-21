---
term_en: "Particle System"
term_zh: "粒子系统"
aliases: ["Particles", "VFX", "粒子特效"]
domain: game
category: visuals
plain_zh: "一下子喷出成百上千个小点，每个都有自己的速度、颜色和寿命，拼成火花、烟、爆炸。"
plain_en: "Spawning hundreds of tiny dots, each with its own speed, colour and lifetime, to make sparks, smoke or explosions."
prompt_zh: "用粒子系统做命中特效：命中点一次喷出 30 个黄色小方块，随机方向、速度 100~300 像素/秒，受重力下落，0.4 秒内缩小并淡出。"
prompt_en: "Make a hit effect with a particle system: burst 30 small yellow squares from the hit point in random directions at 100–300 px/s, falling with gravity and shrinking and fading out within 0.4 seconds."
related: ["game-juice", "screen-shake", "hit-flash"]
demo: demo.html
phrases_zh: ["爆炸火花那种很多小点", "烟雾和火花特效"]
phrases_en: ["sparks and smoke effect", "lots of little dots exploding"]
---
## 它是什么
粒子系统就是一台"小点发射器"：设定从哪喷、喷多少、往哪飞、活多久、怎么变色变小，剩下的交给随机数。火、烟、雨、魔法几乎都是它做的。

## 什么时候用
- 命中、爆炸、拾取道具的反馈
- 雨、雪、灰尘、火焰这类环境效果

## 和 Screen Shake 有什么区别
| | Particle System | Screen Shake |
|---|---|---|
| 动的是 | 画面里的很多小东西 | 整个镜头 |
| 适合 | 火花、烟、魔法 | 冲击、震动 |

## 常见误用
- 粒子太多太亮，挡住了角色和敌人。
