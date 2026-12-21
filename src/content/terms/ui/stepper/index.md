---
term_en: "Stepper"
term_zh: "步骤条"
aliases: ["Step Indicator", "Progress Steps", "Wizard", "步骤指示器"]
domain: ui
category: navigation
plain_zh: "把一个长流程拆成几步，顶部用 1、2、3 标出你在第几步、还剩几步。"
plain_en: "A long process split into numbered steps, with 1, 2, 3 at the top showing where you are and how many are left."
prompt_zh: "把结账做成 3 步的步骤条：①收货地址 ②付款方式 ③确认订单；当前步骤黄色高亮，完成的步骤显示 ✓ 并且可以点回去修改，底部有「上一步」「下一步」。"
prompt_en: "Make checkout a 3-step stepper: ① Address ② Payment ③ Review. Highlight the current step in yellow, show ✓ on completed steps and let people click back to edit them. Put Back and Next buttons at the bottom."
related: ["progress-bar", "breadcrumb", "onboarding"]
demo: demo.html
phrases_zh: ["第一步第二步那种进度", "分几步填完的表单"]
phrases_en: ["step 1 2 3 indicator", "multi step form progress"]
---
## 它是什么
长表单一次摆出来会吓跑人。步骤条把它拆成几页，并告诉用户"一共几步、现在第几步"，心里有数就愿意继续。

## 什么时候用
- 结账、注册、开户这类多步流程
- 新手引导、安装向导

## 和 Breadcrumb 有什么区别
| | Stepper | Breadcrumb |
|---|---|---|
| 表示 | 流程走到第几步 | 页面在网站的哪一层 |
| 顺序 | 有先后，一般按顺序走 | 层级关系，可以随便跳 |

## 常见误用
- 步骤太多（超过 5 步），看着就累。
