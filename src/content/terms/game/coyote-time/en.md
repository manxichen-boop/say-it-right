## What it is
Players often swear they pressed jump, when in fact the character had already stepped a few pixels past the edge. Coyote time quietly allows a few frames of grace after leaving the ground so the jump still works. Players rarely notice it; the controls just feel responsive. The name comes from the cartoon coyote who runs off a cliff and hangs in the air until he looks down.

## When to use
- Almost every platformer
- Any action that should only work on the ground, like a dash or a roll

## Coyote Time vs Input Buffering
| | Coyote Time | Input Buffering |
|---|---|---|
| Forgives | Pressing too late | Pressing too early |
| Typical case | Jumping after walking off a ledge | Pressing jump just before landing |

## Common mistakes
- Making the window too long (over ~0.2s) so the character seems to run on air.
