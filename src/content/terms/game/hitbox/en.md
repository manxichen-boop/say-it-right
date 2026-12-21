## What it is
Games don't compare shapes pixel by pixel; they check simple boxes or circles. Strictly, the attacker's box is the hitbox and the box that gets hit is the hurtbox. Making boxes smaller than the sprite lets near misses feel fair.

## When to use
- Any game with attacks, collisions or pickups
- When players complain "that didn't even touch me", check the boxes first

## Hitbox vs I-frames
| | Hitbox | I-frames |
|---|---|---|
| What it is | An area | A stretch of time |
| Job | Decides whether a hit connected | Hits during it don't count |
