# 像素格斗素体 / Pixel fighter

原创素材，全部由 `fighter.py` 生成，没有使用任何第三方图片。
Original art, generated entirely by `fighter.py`. No third-party images.

| 文件 | 内容 |
| --- | --- |
| `fighter-yellow.png` / `fighter-purple.png` | 我方 / 对手的图集，格子排列完全一致 |
| `fighter.json` | 格子序号、每帧时长、命中帧 |
| `fighter.py` | 生成代码，需要 Python 3、numpy、Pillow |
| `build.py` | 把场景写进 9 个格斗词条的 `demo.html`，台词和时间表在这里改 |
| `runtime.html` | 场景的播放代码和样式 |

## 图集格式

- 每格 120×84 像素，每行 16 格，角色朝右。对手水平翻转即可。
- 身体中心在 x=60，地面在 y=83（最后一行像素是脚底轮廓）。
- 放大时用整数倍，并关掉平滑（`image-rendering: pixelated`，canvas 用 `imageSmoothingEnabled = false`）。
- `clips`：每组动作的格子序号。`ms`：每帧停留的毫秒数。`hit`：打中的是第几帧，**从 0 数**。

| 动作 | 帧数 | 命中帧（从 0 数） | 命中点：离身体中心 / 离地 |
| --- | --- | --- | --- |
| guard 站架（循环） | 6 | 无 | |
| jab 刺拳 | 7 | 3 | 41 / 53 |
| hook 勾拳 | 12 | 6 | 37 / 51 |
| straight 直拳 | 14 | 5 | 41 / 51 |
| back 反手拳、弹反 | 9 | 4 | 41 / 55 |
| kick 高踢 | 11 | 4 | 38 / 57 |
| roll 前滚翻 | 11 | 无，第 2 到 6 帧适合做无敌帧 | |
| hurt 受击踉跄 | 11 | 无，第 0 帧就是挨打的瞬间 | |

两人身体中心相距 48 像素时，拳脚刚好打到。前滚翻在格子里原地滚，位移由场景代码加。

## 加一个新动作

在 `fighter.py` 的 `MOVES` 里写几个关键姿势和每帧时长，然后运行：

    python3 fighter.py

中间的帧会自动补出来。改颜色只要改 `PALETTES`。

改完以后运行 `python3 build.py`，9 个 `demo.html` 会重新生成。**不要直接改这 9 个 `demo.html`**，下次生成会被覆盖。

素材授权跟词条内容一样：CC BY-SA 4.0。
