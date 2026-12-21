## What it is
A normal easing is a fixed time curve; a spring uses stiffness and damping to simulate a real spring, so it can pick up the speed of a drag and handle interruptions without jumping.

## When to use
- Dragging, pop-ups appearing, toggles
- When you want the UI to feel bouncy and alive

## Spring Animation vs Easing
| | Spring Animation | Easing |
|---|---|---|
| Defined by | Stiffness + damping | Duration + curve |
| When interrupted | Continues smoothly | Often jumps |

## Common mistakes
- Too little damping, so elements wobble several times like a bug.
