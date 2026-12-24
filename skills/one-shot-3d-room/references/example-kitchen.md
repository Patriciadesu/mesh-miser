This is the room text of the kitchen test, word for word. The sizes for the checker are in `example-kitchen.json`.

# The room (same text for everyone)
Make a cosy old country kitchen in 3D: warm wood, cream and sage green cupboards, copper pans, a big old stove under a stone hood, an arched window over the sink, a lived-in feeling. Stylised and clean, like a good adventure game.
Metres, Z up, X right, Y into the room. The front (-Y) and right (+X) sides and the top are open, so we look in from the front right and above. It will also be seen from eye level inside the room, with close views of the sink counter under the window, the island, the stove with the pans, and the dresser.

Every object name must start with one of these item names (for example `stove`, `stove_door_1`). Sizes are the outer size of the whole item; positions are its centre on the floor plan.
| item | place and size |
|---|---|
| `floor` | x -3..3, y -2.5..2.5, z -0.2..0 |
| `wall_back` | x -3..3, y 2.5..2.7, z 0..3.2, with a real arched opening: centre x 0.6, 1.6 wide, from z 0.9 to 2.6, half-round top |
| `wall_left` | x -3.2..-3, y -2.5..2.7, z 0..3.2 |
| `window` | frame with bars that fills the arched opening |
| `beams` | 3 ceiling beams along Y at x -2, 0, 2; 0.2 wide, z 3.0..3.2, y -2.5..2.5 |
| `stove` | old cast-iron cooker against the left wall, x -3..-2.35, y -0.25..0.85, z 0..0.92; oven doors, rail, hot plates, a small glowing fire door |
| `hood` | stone and plaster hood above it, x -3..-2.4, y -0.35..0.95, z 1.7..3.2, with a wooden mantel shelf |
| `kettle` | kettle and a stew pot standing on the stove, from z 0.92 |
| `pots` | copper pans hanging from a rail on the left wall, y 1.1..2.0, z 1.3..2.0 |
| `fridge` | rounded retro fridge against the left wall, x -3..-2.3, y -1.85..-1.15, z 0..1.7 |
| `dresser` | tall kitchen dresser against the back wall, x -2.9..-1.3, 0.45 deep, 2.2 high: cupboards and drawers below, open shelves above |
| `shelves` | open wall shelves right of the window, x 1.75..2.95, 0.3 deep, z 1.45..2.35, 3 boards on brackets |
| `dishes` | plates, bowls, cups and jars standing on the dresser and on those shelves |
| `counter` | base cupboards along the back wall, x -1.1..3, y 1.9..2.5, 0.9 high with the worktop |
| `sink` | deep white farmhouse sink set into the counter, centre x 0.6, 0.8 wide, with a brass tap |
| `counter_items` | on the counter: bread bin, storage jars, herb pot, dish rack or similar |
| `island` | centre (0, -0.2), 1.6 x 0.8, 0.9 high, thick wooden top, drawers or open shelf below |
| `island_items` | on the island: bread on a board with a knife, bowl of fruit, rolling pin with dough |
| `stools` | two round stools, centres (-0.4, -0.95) and (0.4, -0.95), 0.38 across, 0.65 high |
| `rug` | in front of the sink, centre (0.6, 1.35), 1.6 x 0.7, 0.02 thick |
| `lamp` | hangs from the middle beam at (0, -0.2), 0.8 across, z 2.0..3.0 |
| `plant` | potted lemon tree, centre (2.5, 0.7), about 0.7 across, 1.4 high |

# Level: DETAILED
Finished look: believable construction, bevels and thickness, trims, mouldings, grooves, floor tiles or planks, stones, wall tiles behind the counter, folds, leaves, varied dishes, fitting colours and materials. Make it as beautiful as you can.
