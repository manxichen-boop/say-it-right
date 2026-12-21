---
term_en: "Date Picker"
term_zh: "日期选择器"
aliases: ["Calendar Picker", "日历控件"]
domain: ui
category: input
plain_zh: "点输入框弹出一个小日历，直接点日期，不用自己打字。"
plain_en: "Click a field and a small calendar pops up so you can tap a date instead of typing it."
prompt_zh: "把出发日期输入框做成日期选择器：点击后在下方弹出月历，今天加圈，过去的日期置灰不可选，可以左右切换月份，选中后日历收起并填入「2025-03-14 周五」格式。"
prompt_en: "Turn the departure field into a date picker: clicking opens a month calendar below it, today is circled, past dates are greyed out and disabled, arrows switch months, and choosing a date closes the calendar and fills in \"Fri, Mar 14 2025\"."
related: ["popover", "dropdown-menu"]
demo: demo.html
phrases_zh: ["点了弹出日历选日期", "选日子的小日历"]
phrases_en: ["calendar popup to pick date", "choose a day from calendar"]
---
## 它是什么
日期手打容易出错：格式不统一、选到不存在的日子。日期选择器用日历替代打字，还能顺手把不能选的日子禁掉。

## 什么时候用
- 订票、预约、筛选时间范围
- 生日这类很久以前的日期更适合直接输入或下拉年份

## 和 Text Field 有什么区别
| | Date Picker | Text Field |
|---|---|---|
| 怎么填 | 点日历 | 自己打字 |
| 出错 | 很难选错格式 | 格式五花八门 |

## 常见误用
- 选生日也要从今天一页页往回翻几十年。
