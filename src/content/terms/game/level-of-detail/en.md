## What it is
Distant objects cover only a few pixels, so extra detail is wasted. LOD prepares several versions of the same object at different detail levels and swaps them by distance, which keeps big scenes running.

## When to use
- Open worlds, forests, cities: scenes with lots of stuff
- Phones and other limited hardware

## LOD vs Fog
| | LOD | Fog |
|---|---|---|
| Approach | Swap to simpler models far away | Hide distance in fog |
| Looks like | Barely noticeable | Hazy atmosphere |

## Common mistakes
- Switching too close, so players see models visibly pop.
