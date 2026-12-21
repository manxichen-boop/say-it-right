---
term_en: "Empty State"
term_zh: "空状态"
aliases: ["Zero State", "空页面", "缺省页"]
domain: ui
category: feedback
plain_zh: "列表里还什么都没有时显示的画面，告诉你为什么空、接下来做什么。"
plain_en: "What a screen shows when there is nothing in it yet: why it is empty and what to do next."
prompt_zh: "当购物车为空时，不要只显示空白：在中间放一个简单的线条插画，下面写「购物车还是空的」和一句「去看看今天的推荐吧」，再放一个「去逛逛」按钮。"
prompt_en: "When the cart is empty, do not just show a blank area: center a simple line illustration, then \"Your cart is empty\", a line like \"See what's new today\", and a \"Start shopping\" button."
related: ["onboarding", "skeleton-screen"]
demo: demo.html
phrases_zh: ["什么都没有时显示的页面", "空空的列表怎么办"]
phrases_en: ["what to show when there is no data", "blank page with nothing"]
---
## 它是什么
空状态是用户**第一次打开、或者把东西全删光**时看到的画面。好的空状态会说明这里以后会放什么，并给出一个按钮带用户去做第一步。

## 什么时候用
- 新用户的空列表：还没有项目、没有好友
- 搜索没有结果
- 购物车、收藏夹为空

## 和 Skeleton Screen 有什么区别
| | Empty State | Skeleton Screen |
|---|---|---|
| 什么时候出现 | 确定没有内容 | 内容正在加载 |
| 要做什么 | 引导用户行动 | 让用户等一下 |

## 常见误用
- 只写一句「暂无数据」，用户不知道接下来该干嘛。
