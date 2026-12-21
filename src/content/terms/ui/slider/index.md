---
term_en: "Slider"
term_zh: "滑块"
aliases: ["Range Slider", "Range Input", "拖动条"]
domain: ui
category: input
plain_zh: "一条横线上有个可以拖的圆点，拖动来选一个数值或范围。"
plain_en: "A track with a handle you drag to pick a value or a range."
prompt_zh: "在筛选面板里加一个价格滑块：范围 0~2000 元，两个手柄选最低价和最高价，拖动时手柄上方实时显示数值，下方列表跟着刷新。"
prompt_en: "Add a price slider to the filter panel: range 0–2000, with two handles for min and max. Show the value above each handle while dragging and refresh the list below as it changes."
related: ["progress-bar", "segmented-control"]
demo: demo.html
phrases_zh: ["拖动选数值的条", "音量那种拖动条"]
phrases_en: ["drag to choose value", "volume bar you can drag"]
---
## 它是什么
滑块适合"大概多少"的选择：音量、亮度、价格区间。拖起来很快，但很难精确到某个数，所以需要精确值时最好旁边配一个输入框。

## 什么时候用
- 音量、亮度、透明度
- 价格、距离这类范围筛选

## 和 Progress Bar 有什么区别
| | Slider | Progress Bar |
|---|---|---|
| 谁来动 | 用户拖动 | 程序自己往前走 |
| 作用 | 输入一个值 | 显示进度 |

## 常见误用
- 用滑块让人输入精确的数字，比如出生年份。
