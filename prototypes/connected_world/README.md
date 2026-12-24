# Connected neighborhood reference prototype

This standalone Python/Tkinter reference implementation is separate from the existing root game.py; it does not replace the current playable game. It includes the seven original scenes, five character sprite sets and neutral portraits, proposed map collisions/portals and 36 starter question families across grades 3–8.

Run from this folder:
```sh
python game.py
python -m unittest -v
```

Move Malik with arrow keys or WASD; E enters/exits or approaches a station. Direct visit controls provide alternatives. The grade selector is independent of age. Explicit New problem generates fresh bounded parameters, while retries and hints preserve the active problem.

A standalone prototype is not a production integration. It has no persistent saves, full station-specific activities, live relationship story arcs or wired audio yet. Geometry and mathematical generation are tested; desktop GUI and listening need real playtesting. Use [the world design](../../docs/WORLD_AND_CURRICULUM.md) and [the implementation roadmap](../../docs/ROADMAP.md).
