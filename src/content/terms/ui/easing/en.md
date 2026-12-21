## What it is
Nothing in the real world starts or stops at a constant speed. An easing curve sets **how fast an animation moves at each moment**: ease-out starts fast and settles (great for things appearing), ease-in-out is slow at both ends (things moving on screen), linear is constant (only spinners and marquees).

## When to use
- Every UI animation needs one
- Ease-out for menus and dialogs appearing
- Linear for progress bars and marquees

## Easing vs Spring Animation
| | Easing | Spring Animation |
|---|---|---|
| Defined by | A fixed-duration curve | Physics: stiffness, damping |
| Interrupted mid-way | Can look abrupt | Continues naturally |

## Common mistakes
- Ease-in on things that appear. The first moment is slow, so the UI feels laggy after a click.
