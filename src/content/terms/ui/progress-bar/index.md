---
term_en: "Progress Bar"
term_zh: "进度条"
aliases: ["Progress Indicator", "Loading Bar", "进度指示器"]
domain: ui
category: feedback
plain_zh: "一根慢慢填满的横条，告诉你事情做了多少、还剩多少。"
plain_en: "A bar that fills up to show how much is done and how much is left."
prompt_zh: "上传文件时，在文件名下方显示一根 6px 高的进度条，黄色部分随上传进度从左往右填满，右侧显示百分比；完成后进度条变成绿色并显示「上传完成」。"
prompt_en: "While a file uploads, show a 6px progress bar under the file name. The yellow fill grows left to right with the upload, with the percentage on the right. When done, turn it green and show \"Upload complete\"."
related: ["spinner", "skeleton-screen"]
demo: demo.html
phrases_zh: ["慢慢变长的横条", "显示百分比的加载条"]
phrases_en: ["bar that fills up while loading", "upload percentage bar"]
---
## 它是什么
进度条比转圈多告诉用户一件事：**还要等多久**。知道进度的等待，感觉上会比干等短。

## 什么时候用
- 上传、下载、安装
- 分好几步的表单（第 2 步，共 4 步）
- 超过几秒的长任务

## 和 Spinner 有什么区别
| | Progress Bar | Spinner |
|---|---|---|
| 知道进度吗 | 知道，能看到百分比 | 不知道 |
| 适合 | 可以算出进度的长任务 | 短暂、不知道多久的等待 |

## 常见误用
- 进度条卡在 99% 不动很久，比没有进度条还让人焦虑。
