---
term_en: "Segmented Control"
term_zh: "分段控制器"
aliases: ["Segmented Button", "Button Group", "分段选择器"]
domain: ui
category: input
plain_zh: "几个按钮连成一排，像一根被分成几节的胶囊，一次只能选中一节。"
plain_en: "A few buttons joined in one row, like a pill split into sections; only one section can be selected."
prompt_zh: "在图表上方加一个分段控制器，选项是「日」「周」「月」，选中的那一段有一个白色滑块平滑移动过去，切换后图表立刻按对应时间范围刷新。"
prompt_en: "Add a segmented control above the chart with Day, Week and Month. A white thumb slides smoothly to the selected segment, and the chart updates to that time range right away."
related: ["tabs", "toggle-switch"]
demo: demo.html
phrases_zh: ["连在一起的几个选项按钮", "日 周 月 切换"]
phrases_en: ["buttons joined together pick one", "day week month switch"]
---
## 它是什么
分段控制器把 2～5 个互斥的选项**拼成一个整体**，选中的那一段高亮。它切换的是"同一份内容的不同看法"，比如同一张图表按日、周、月显示。

## 什么时候用
- 切换视图：列表 / 网格
- 切换时间范围、单位
- 2～5 个短选项

## 和 Tabs 有什么区别
| | Segmented Control | Tabs |
|---|---|---|
| 切换的是 | 同一内容的显示方式 | 完全不同的几块内容 |
| 样子 | 一根分段的胶囊 | 一排标题加下划线 |

## 常见误用
- 选项超过 5 个或文字太长，挤在一根胶囊里看不清。
