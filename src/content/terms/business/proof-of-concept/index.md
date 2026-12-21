---
term_en: "Proof of Concept (POC)"
term_zh: "概念验证"
aliases: ["POC", "可行性验证"]
domain: business
category: process
plain_zh: "做一个最小的东西，只证明\"这件事技术上做得到\"，不管好不好用。"
plain_en: "Building the smallest thing that proves an idea is technically possible, regardless of polish."
prompt_zh: "先做一个概念验证：只用一个页面，上传一张发票照片，调用识别接口，把金额、日期、商家三个字段打印出来；不做登录、样式和数据库，目标是确认识别准确率能不能超过 90%。"
prompt_en: "Build a proof of concept: one page that uploads a receipt photo, calls the recognition API and prints amount, date and merchant. No login, styling or database; the goal is to check whether accuracy can exceed 90%."
related: ["mvp", "vertical-slice"]
demo: demo.html
phrases_zh: ["先试试技术上能不能做", "验证想法可行"]
phrases_en: ["test if it is technically possible", "quick feasibility test"]
---
## 它是什么
POC 回答"能不能做"，MVP 回答"有没有人要"。POC 通常只给团队自己或客户的技术人员看，做完可能整个扔掉。

## 什么时候用
- 用新技术之前（比如 AI 识别、硬件对接）
- 大客户要先看到"真的能跑"再签单

## 和 MVP 有什么区别
| | POC | MVP |
|---|---|---|
| 回答 | 技术上做不做得到 | 用户要不要 |
| 给谁看 | 团队、技术评估者 | 真实用户 |

## 常见误用
- 把 POC 直接当产品上线，结果到处是临时代码。
