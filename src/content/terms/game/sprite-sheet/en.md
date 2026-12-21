## What it is
Most 2D character animation is a flipbook. A sprite sheet puts every page on one image; the code only needs the cell size and which row holds which action to cut and play them.

## When to use
- Frame animation for 2D characters, enemies and effects
- Asking AI to write the loading and playback code

## Sprite Sheet vs Tilemap
| | Sprite Sheet | Tilemap |
|---|---|---|
| Contains | Frames of the same thing | Tiles like ground and walls |
| Used to | Animate | Build maps |

## Common mistakes
- Cells of different sizes, so the animation jitters.
