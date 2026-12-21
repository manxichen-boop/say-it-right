---
term_en: "Chip"
term_zh: "标签 / 筛选片"
aliases: ["Tag", "Pill", "Filter Chip", "胶囊标签"]
domain: ui
category: input
plain_zh: "一个个小胶囊形的标签，点一下选中或取消，常用来做筛选。"
plain_en: "Small pill-shaped labels you tap to select or deselect, often used as filters."
prompt_zh: "在商品列表上方放一排筛选 chip：「全部」「新品」「打折」「包邮」「好评」，可以多选，选中的变黄底黑字并在前面出现 ✓，右侧显示「清除」。"
prompt_en: "Above the product list, add a row of filter chips: All, New, On sale, Free shipping, Top rated. Multiple can be selected; selected ones turn yellow with black text and a ✓, and a Clear link appears at the end."
related: ["segmented-control", "badge", "checkbox"]
demo: demo.html
phrases_zh: ["小胶囊一样的筛选按钮", "可以点选的标签"]
phrases_en: ["pill shaped filter buttons", "selectable tags"]
---
## 它是什么
Chip 是比按钮更轻的小块，可以表示一个筛选条件、一个已选的选项，或者一个可删除的关键词。一排 chip 放在一起，用户扫一眼就能点。

## 什么时候用
- 列表上方的快速筛选
- 输入框里已经选好的多个人或标签

## 和 Badge 有什么区别
| | Chip | Badge |
|---|---|---|
| 能不能点 | 能，点了切换状态 | 通常不能，只显示信息 |
| 表示 | 一个可选的选项 | 一个数字或状态 |

## 常见误用
- chip 太多换好几行，变成一堵墙，反而不好选。
