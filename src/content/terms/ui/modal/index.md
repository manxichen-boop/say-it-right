---
term_en: Modal
term_zh: 模态框
aliases: [Dialog, Modal Dialog, 弹窗, 对话框]
domain: ui
category: overlay
plain_zh: 页面中间弹出一个框，背后变暗，必须先处理它才能继续操作。
plain_en: A box pops up in the middle and dims the page; you have to deal with it before doing anything else.
prompt_zh: 点击「删除」按钮时，弹出一个居中的模态框，背景半透明变暗，标题是「确定删除？」，包含红色「删除」和灰色「取消」两个按钮，点击背景或按 Esc 可以关闭。
prompt_en: When the "Delete" button is clicked, open a centered modal with a semi-transparent dark backdrop, the title "Delete this item?", a red "Delete" button and a grey "Cancel" button. Clicking the backdrop or pressing Esc closes it.
related: [drawer, toast, popover]
demo: demo.html
phrases_zh: ["弹出来挡住页面的框", "背景变暗的弹窗", "确认删除的对话框"]
phrases_en: ["popup that blocks the page", "dark overlay dialog", "are you sure box"]
---

## 它是什么
Modal 会"打断"用户：它盖在页面上面，并把后面的内容锁住，直到用户做出选择。"模态"的意思就是进入了一种特殊状态，此时只能和这个框交互。

## 什么时候用
- 需要用户确认的危险操作（删除、退出不保存）
- 必须填完才能继续的短表单（登录、改名）

## 和 Drawer 有什么区别
| | Modal | Drawer |
|---|---|---|
| 出现位置 | 屏幕中间 | 从屏幕边缘滑出 |
| 适合内容 | 简短的确认或表单 | 较长的内容，如筛选条件、购物车 |
| 打断感 | 强 | 较弱 |

## 常见误用
- 用 Modal 显示"保存成功"这类不需要用户操作的消息，这种情况应该用 Toast。
