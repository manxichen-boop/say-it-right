---
term_en: "Onboarding"
term_zh: "新手引导"
aliases: ["User Onboarding", "Product Tour", "Coach Marks", "引导页"]
domain: ui
category: feedback
plain_zh: "第一次用一个产品时，一步步带你认识它、完成第一件事的流程。"
plain_en: "The step-by-step flow that shows first-time users around and helps them do their first real thing."
prompt_zh: "用户第一次进入应用时，做一个 3 步新手引导：每一步用聚光灯照亮一个按钮，旁边气泡里写一句说明和「第 1 步，共 3 步」，有「下一步」和「跳过」；完成后不再出现。"
prompt_en: "On first launch, run a 3-step onboarding tour: each step spotlights one button with a speech bubble beside it, showing one sentence, \"Step 1 of 3\", and Next / Skip buttons. Never show it again after it is finished."
related: ["empty-state", "tooltip", "carousel"]
demo: demo.html
phrases_zh: ["第一次打开时的教程", "一步步教你用的提示"]
phrases_en: ["first time tutorial", "tips that show you around the app"]
---
## 它是什么
新手引导的目标不是把功能讲完，而是**让新用户尽快做成第一件有用的事**。常见形式有：欢迎页、聚光灯加气泡的分步提示、带示例数据的空页面。

## 什么时候用
- 新产品、新功能上线
- 操作步骤比较多的工具

## 和 Tooltip 有什么区别
| | Onboarding | Tooltip |
|---|---|---|
| 出现时机 | 第一次使用时，按顺序出现 | 鼠标悬停时 |
| 一次讲几件事 | 一系列（通常 3～5 步） | 一件 |

## 常见误用
- 一上来就塞 10 页说明，而且不能跳过。
