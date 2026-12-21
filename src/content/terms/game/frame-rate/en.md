## What it is
A game is really a fast flipbook of images. 30 fps is playable, 60 is clearly smoother, and competitive games chase 120+. When frames drop, motion stutters and controls feel slower.

## When to use
- Judging whether a game runs smoothly
- Using delta time in movement code so speed doesn't depend on the machine

## Frame Rate vs Input Latency
| | Frame Rate | Input Latency |
|---|---|---|
| Measures | Smoothness | Responsiveness |
| Unit | Frames per second | Milliseconds |

## Common mistakes
- Hard-coding speed as pixels per frame, so characters zoom on fast computers.
