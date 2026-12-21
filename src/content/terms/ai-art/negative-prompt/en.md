## What it is
A negative prompt is **a separate field**: whatever you list there, the model tries to avoid. It is commonly used against extra fingers, text, watermarks and blur. Not every tool has one.

## When to use
- Removing recurring flaws
- Steering style (no cartoon, no 3D)

## Negative Prompt vs Seed
| | Negative Prompt | Seed |
|---|---|---|
| Controls | What to leave out | The random starting point, for reproducing an image |
| Format | A list of words | A number |

## Common mistakes
- Writing "no cat" in the main prompt, which often summons a cat. Put exclusions in the negative prompt.
