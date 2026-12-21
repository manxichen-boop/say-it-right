---
term_en: "Autocomplete"
term_zh: "自动补全"
aliases: ["Typeahead", "Combobox", "Search Suggestions", "联想输入"]
domain: ui
category: input
plain_zh: "一边打字，下面一边冒出猜你想输入的候选项，点一下就填好。"
plain_en: "As you type, suggestions appear below the field; tap one to fill it in."
prompt_zh: "给城市输入框加自动补全：输入 1 个字后在下方显示最多 5 个匹配城市，匹配的部分加粗，↑↓ 选择、回车确认；没有匹配时显示「没有找到」。"
prompt_en: "Add autocomplete to the city field: after one character, show up to 5 matching cities below, with the matched part in bold. ↑↓ to choose, Enter to confirm; show \"No matches\" when nothing fits."
related: ["command-palette", "dropdown-menu"]
demo: demo.html
phrases_zh: ["打字时下面出现提示", "输入联想"]
phrases_en: ["suggestions while typing", "search box guesses what you type"]
---
## 它是什么
自动补全帮用户少打字、也少打错：只要敲出开头，剩下的从候选里点。它还顺便告诉用户"能输入什么"，比如系统里有哪些城市。

## 什么时候用
- 搜索框、地址、城市、标签输入
- 选项很多（几十上百个）、下拉菜单放不下时

## 和 Dropdown Menu 有什么区别
| | Autocomplete | Dropdown Menu |
|---|---|---|
| 先做什么 | 先打字，再选 | 先点开，再选 |
| 适合 | 选项很多 | 选项不多 |

## 常见误用
- 候选项一闪一闪地跳，用户还没看清就换了。
