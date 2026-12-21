## What it is
Unlike a crash, a soft lock keeps the game running: you can still walk around, but **the key item is gone or the door will never open**, and your save cannot fix it. It is a design bug you have to hunt for in testing.

## When to use
- Testing puzzle, open-world, and limited-resource games
- Designing irreversible actions (using items, closing doors)

## Soft Lock vs Checkpoint
| | Soft Lock | Checkpoint |
|---|---|---|
| What it is | A bug to avoid | A design tool |
| Relationship | Checkpoints before irreversible actions limit the damage | Same |
