# The same method with Sculta

Use this page only when the user asks for Sculta. It is good for rooms and hard objects and needs only a small install. In our tests Blender scored higher on looks in every job, and Sculta used about twice as many tokens for land, plants and characters. Sculta 0.5.0 cannot export bones, and this path draws no picture sheet.

1. **Set up:** Node.js, Python 3 with `numpy`, and Sculta (0.5.1; the tests used 0.5.0): `npm install sculta-3d@0.5.1 --ignore-scripts` in a tools folder. Pass that `node_modules/sculta-3d` folder as `--sculta`. Check that it starts before the modelling begins.
2. **Read together, in one message:** [brief-template.md](brief-template.md) and [sculta-language.md](sculta-language.md). A finished example is [example-kitchen.md](example-kitchen.md) with its sizes in [example-kitchen.json](example-kitchen.json).
3. **Turn 1, all calls together:** write `spec.json` (item sizes, tolerances, `_max_triangles`), `ROOM/parts/00_common.sculta` and about 7 part files that use only `00_common`, then build as the last call: `python -I scripts/build_sculta.py ROOM spec.json --sculta PATH/node_modules/sculta-3d`
4. **Turn 2:** only if it lists faults. It shows all of them at once with file and line. Fix every one with side by side edits and build again in the same message.
5. `RESULT ALL PASS` means finished: no polishing rounds, no pictures.

The points under "Good looks" in SKILL.md also hold here.
