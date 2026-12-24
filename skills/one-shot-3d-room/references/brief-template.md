# Brief template

Fill in every `<...>` and send the text below the line as ONE message. `<ext>` is `sculta` or `py`.

---

# The room (or scene, asset, character)
Make <style and mood in one or two sentences, with the main colours and materials>.
Metres, Z up, X right, Y into the room. <Which sides are open.> It will be seen from <views, for example above and eye level>, with close views of <the most important places>.

Every object name must start with one of these item names (for example `stove`, `stove_door_1`). An object belongs to the item with the longest matching name, so a piece that hangs over the edge of an item takes the name of that item. Sizes are the outer size of the whole item; positions are its centre on the floor plan.
| item | place and size |
|---|---|
| `floor` | x -3..3, y -2.5..2.5, z -0.2..0 |
| `<item>` | <place, size, the details that make it recognisable> |

# Level: DETAILED
Finished look: believable construction, bevels and thickness, trims, mouldings, grooves, folds, leaves, fitting colours and materials. Make it as beautiful as you can.

# Rules
Your folder is `<ROOM>`. Everything you need is in this message: read no other file or guide. No sub-agents, web, installs, pictures or trial scripts. Write only in your folder. Use only <Sculta 0.5.0 | Blender 5.3.1 Python>.
Every turn re-reads the whole conversation, so work in 3 turns, 5 at most:
1. FIRST turn, all together: write `<ROOM>/parts/00_common.<ext>` (materials, helpers) and these parts, which use only 00_common: `10_shell` (<items>), `20_<name>` (<items>), `30_<name>` (<items>). Then in the same turn, as the last call, build: `<full build command>`. Settle sizes and overlaps briefly, then write the code straight into the files; do not draft it beforehand.
2. Only if it lists faults: it shows ALL of them at once with file and line. Fix every one with side by side edits and build again in the same turn.
3. `RESULT ALL PASS` means finished: no polishing, no extra checks. Final answer: one line with the result and the number of builds.
You see no pictures, so think how each item looks from every view named above. Make the look rich through details, varied small lived-in things and several close tones of each material. Parts that meet must overlap by about 5 mm: no slits, walls and tiles run on behind the furniture, nothing floating. Rails and trims end at a corner or a post. Keep wood grain soft, and glowing parts gentle (strength 2 or less).
Lights and camera are added later; no sun, sky or ground.

<For Sculta: paste sculta-language.md here. For Blender: paste the notes below.>

# Blender notes
The tool joins the parts in name order into one `build.py` with one namespace. It starts from an empty scene, runs the parts, then saves `final.blend` and exports `final.glb` itself (Y up conversion, modifiers applied). Do not save, export or clear the scene in the parts.
Procedural node materials do not survive into GLB: use Principled BSDF with plain values, or images you make in the script and pack.
Build repeated things as joined meshes or linked copies; avoid slow bpy.ops loops over hundreds of objects. Use a fixed random seed, so a rebuild gives the same room.
