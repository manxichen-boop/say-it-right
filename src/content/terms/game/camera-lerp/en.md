## What it is
Lerp is short for linear interpolation. Each frame the camera covers only a fraction of the remaining distance: fast when far, slow when close. It **feels like a camera operator following the action**, not a camera welded to the player.

## When to use
- Almost any 2D or 3D game with a following camera
- Characters whose speed changes a lot

## Camera Lerp vs Camera Dead Zone
| | Camera Lerp | Camera Dead Zone |
|---|---|---|
| Fixes | Stiff, robotic following | Camera jitter from tiny moves |
| How | Chases a beat behind | Ignores moves inside a box |

## Common mistakes
- A factor so small the player runs off screen before the camera catches up.
