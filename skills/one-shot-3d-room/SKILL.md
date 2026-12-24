---
name: one-shot-3d-room
description: Make a detailed 3D room or scene as a GLB file from one brief, written as code in Sculta or Blender Python, with very few AI turns and tokens. Use when asked to build a furnished room, interior or small game scene by code, to cut the token cost of AI 3D modelling, or to choose between Sculta and Blender for it.
example-prompt: Build a cosy old country kitchen as a GLB for my web game. Use as few tokens as you can.
---

# One-shot 3D room

Goal: a detailed, checked `final.glb` in 2 or 3 AI turns. Every turn makes the AI read the whole conversation again, so the number of turns drives the token use. In our tests this method cut a Sculta room from 1.93 million tokens to 0.19 million, and a Blender room from 1.67 to 0.22 million. See [references/results.md](references/results.md) for the numbers and their limits.

## 1. Choose the tool

| Need | Choose |
|---|---|
| Best looks, wood grain, cloth and stone textures | Blender |
| Fewest tokens, small install, clean solid shapes | Sculta |
| Smallest GLB file | Blender (12.4 against 18.8 MB in the kitchen test) |

Follow the user's choice when they name a tool. Blender scored higher on looks in both optimised tests. The gap in tokens was small in one of them, so do not promise a big saving from the tool alone. The method saves far more than the tool does.

## 2. Set up

Requirements: Python 3 with `numpy`, plus one of these:
- **Sculta** (tested with 0.5.0, needs Node.js): `npm install sculta-3d@0.5.0 --ignore-scripts` in a tools folder. Pass that `node_modules/sculta-3d` folder as `--sculta`, or set `SCULTA_PACKAGE`.
- **Blender** (tested with 5.3.1): pass the program as `--blender`, or set `BLENDER`.

Check that the tool starts before the modelling begins. A setup fault found later costs extra turns.

## 3. Write the brief and the size file

1. Copy [references/brief-template.md](references/brief-template.md) and fill it in: style, one row per item with exact place and size, the parts, the paths and the build command. A finished example is [references/example-kitchen.md](references/example-kitchen.md).
2. For Sculta, paste all of [references/sculta-language.md](references/sculta-language.md) into the brief. For Blender, paste the Blender notes from the template.
3. Write the same sizes to `spec.json`, as in [references/example-kitchen.json](references/example-kitchen.json). Give items that are naturally uneven, such as plants and curtains, a larger `tolerance`.
4. Choose item names in which loose things do not get the name of what they stand on. A cloth hanging over the edge of the island belongs to `island`, not to `island_items`. This one slip cost a full extra turn in our test.

If you have helper agents, give the whole brief to one fresh helper in its first message. It then carries no old conversation. If not, follow the brief yourself. The maker must not have to open a guide, because each file read is another turn.

## 4. Make the room in one turn

In the first turn, all together:
1. Write `ROOM/parts/00_common.*` (materials and helpers) and about 7 part files (`10_shell`, `20_...`) that use only `00_common`.
2. As the last call of the same turn, build:

```
python -I scripts/build_sculta.py  ROOM spec.json --sculta  PATH/node_modules/sculta-3d
python -I scripts/build_blender.py ROOM spec.json --blender PATH/blender
```

The build lists **every** fault in one run, with file and line. Fix all of them with side by side edits and build again in the same turn. The script writes `final.glb` only when everything passes.

`RESULT ALL PASS` means finished. Do not add polishing rounds or pictures unless the user wants better looks more than low token use. The final message of the maker is one line.

## 5. Rules that prevent bad looks

- Let parts that meet overlap by about 5 mm. Continue walls and tiles behind furniture. Nothing floats.
- Keep glowing parts at strength 2 or less. Stronger ones burn out to white.
- Show wood, stone and cloth with several close tones and real shapes. Do not scatter single bricks or stones on a plain wall: they look stuck on.
- Give each picture, plate and book row its own motif.
- Think through the view from above and from eye level. End rails and trims at a corner or a post, not in the middle of a wall.
- Blender: procedural materials do not survive in a GLB. Use plain values or packed images, and a fixed random seed.

## 6. Check and hand over

1. Confirm `RESULT ALL PASS` and that `final.glb` is there. The check covers names, sizes and places. It does not judge looks.
2. Open the GLB once in a viewer, outside the maker's conversation. Look for burnt-out lights, gaps and floating things, and tell the user what you see.
3. For the web, add lights in the viewer. If the scene is slow, merge static opaque pieces that share a material: this cut draw calls from 1,079 to 269 in the kitchen test. Keep moving or clickable pieces separate.
4. If the user wants numbers, run `python -I scripts/count_tokens.py room=helper-log.jsonl` (Claude Code logs only). Report tokens apart from price, because cached tokens cost less.

Deliver `final.glb`, the source parts, the tool version, the number of builds and any visible faults.
