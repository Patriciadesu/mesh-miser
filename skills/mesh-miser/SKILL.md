---
name: mesh-miser
description: Make a detailed 3D asset, vehicle, stylised character, room or outdoor scene as a GLB file, written as Blender Python (or Sculta) code, in very few AI turns, so that it uses far fewer tokens. Use when asked to build a prop, model, character, room or scenery by code, or to cut the token cost of AI 3D modelling.
example-prompt: Make a classic mint scooter with a tan seat and a small suitcase as a GLB for my game. Use as few tokens as you can.
---

# A detailed 3D model by code, in few turns

Every turn makes the AI read the whole conversation again, so the number of turns decides the token use, far more than the length of the code. Put the effort into one strong first version.

**These limits win over anything else in the request**, also where it says that you may test, look at pictures or read guides, and also where it asks for the most beautiful result: 4 turns, 3 builds (plus one repair, see below), no other files or guides read, no own preview or trial scripts, no pictures except `sheet.jpg`. This page is complete: do not open the files in `references/` (except for Sculta, see below) or `scripts/`. Only the user can lift a limit, by asking for more rounds.

- `TOOL` = `scripts/make_blender.py` in this skill's folder. `FOLDER` = the work folder. `BLENDER` = the Blender 5 program: the path in the request, else on PATH or in the usual install folder. Needs Python 3 with `numpy`; if `python` is missing or has no `numpy`, use the one inside Blender's folder (`5.x/python/bin/python`), it has both.
- Only when the user asks for **Sculta** instead of Blender: read [references/sculta.md](references/sculta.md) and [references/sculta-language.md](references/sculta-language.md) together in one message and follow them; the turns and limits below stay the same.

## The turns

**Turn 1, all calls together in one message:**
1. Write `FOLDER/spec.json`: one row per item with the asked outer size `[xmin,ymin,zmin,xmax,ymax,zmax]`, `null` where none was asked, `tolerance` in metres (a limit from the request, else about 0.02 for wheels and other hard parts, 0.05 rounded parts, 0.08 hair, cloth, plants), the triangle limit, and 6 views of the finished thing: two of the whole, then four close views of what people look at first (for a person: face from the front, face three-quarter, hair from behind, waist and skirt). Camera and target in metres, Z up, field of view in degrees. If the request gives no sizes, choose real ones yourself.
   `{"seat":{"box":[-0.6,-0.2,0.7,0,0.2,0.9],"tolerance":0.06},"cable":{"box":[null,null,null,null,null,null]},"_max_triangles":150000,"_views":[[[2,-2,1.4],[0,0,0.5],35], ...]}`
2. Write `FOLDER/parts/00_common.py` (materials, helpers) and 4 to 7 part files `10_...`, `20_...` that use only `00_common`. They are joined in name order and share one namespace. Every object name starts with its item name (`seat`, `seat_seam_2`); a piece that hangs over an item's edge belongs to that item.
3. Build: `python -I TOOL FOLDER --blender BLENDER`
4. Look at the picture `FOLDER/sheet.jpg` with your picture tool, as the last call of the same message.

For rigid assemblies, before detailing, check critical cross-sections against actual profiles. Derive supports from mating surfaces. Assert signed clearances (positive gap, zero contact, negative penetration) in part code, allowing intentional fits explicitly. For macro views model recessed slots with floors and walls and distinguish turned faces from polished edges by roughness. Recheck affected pairs after edits on exported geometry in the same build turn. Report the worst gap and untested pairs separately from the standard check.

**Turn 2, all calls together:** the build lists ALL faults at once with file and line. Fix every one, plus the 3 to 6 flaws that hurt the look most in the sheet: wrong outline, gaps, things that float or poke through, flat or empty areas, bad colours, and for a person the face first. Use side by side edits, not rewrites of whole files. Build and read the sheet again in the same message.

**Turn 3, the look round, always done:** compare each view of the sheet with the request and the list under Good looks. Improve the 4 to 6 weakest places strongly, also where nothing is broken: rebuild a weak part's function rather than nudging numbers. Leave alone what already looks good, above all shared shapes such as the ground and the mountains: a late change there can spoil every view. Build and read the sheet in the same message.

**Repair, only if turn 3 made something visibly worse:** one more build with `--max-builds 4` that puts right that one thing and nothing else.

**Last turn:** the final answer: where `final.glb`, `final.blend` and the parts are, `RESULT ALL PASS` or the fault that is left, and what you know is still weak. The check covers names, sizes and triangles, not looks.

## Blender notes
- The tool starts from an empty scene, then saves `final.blend`, exports `final.glb` and draws the sheet. The parts must not save, export, render, clear the scene, or add lights and cameras.
- Procedural materials do not survive in a GLB. Use Principled BSDF with plain values, or small images made in the script and packed.
- Build meshes with bmesh or `from_pydata`, smooth-shaded, with a bevel on hard edges. Join repeated things into one mesh. No `bpy.ops` loops over hundreds of objects. Fixed random seed.
- Count triangles before you choose the segments: subdivision level 1 makes 4 times as many, level 2 makes 16 times. If there are still too many, use fewer segments or hidden pieces; never put a Decimate modifier on wheels, lamps or body panels, it makes round edges wavy.
- Useful helpers: loft through cross-sections, tube along a curve with changing radius, surface of revolution, rounded box, tapered lock or leaf, mirror, stitch or screw row along a path, and one function that names, shades and links.

## Good looks
- The outline decides. Get big shapes right from the side, the front and above, from smooth lofts of 8 or more cross-sections, not from boxes. Then add middle shapes, then small details.
- Use scale-aware contacts and clearances. Nothing floats. Keep recesses open through the surrounding skin. Curve cables smoothly into anchors. Fit straps to the supporting surface around corners and into fasteners. Reserve overlap for designed joints or intentionally fused forms.
- Give each main material two or three close tones. Metals: metallic 1, roughness 0.15 to 0.35. Glow strength 2 or less.
- Small details in groups where the eye looks (seams, screws, stitches, rims), quiet areas between them. No equal copies side by side for natural things.
- Large plain areas look unfinished. Leather, wood, thatch, rock and grass get a small image texture made in the script (256 to 512 px, two or three close tones) or real relief. Keep it soft: a blotchy texture looks like dirt.
- **Object:** curved panels with visible thickness and rolled edges. Turning parts have their own item and a known centre. A tyre stays a true circle from the side: 96 or more segments, tread only as shallow grooves inside the running surface. A lamp has a rim, a bowl, an inner reflector in chrome (not body colour) and a lens. A dial has marks and a needle. Badges and plates are sunk into the panel, not laid on it; knobs sit on a small plate. Spend the detail on what people see first: a deep lamp, a badge, stitched seams, visible wheel links. Check every end in the sheet: columns, cables, stays and mirror stems reach the part that holds them, and no front cover is a flat wedge cut off square.
- **Room:** walls and tiles run on behind the furniture. Rails and trims end at a corner or a post. Each picture, plate and book row has its own motif. No single bricks scattered on a plain wall.
- **Organic growth:** From build one, vary profile, opening angle and edge curl by age. For branching relief use a continuous surface with staggered forks and rounded tips. Check one crest becomes two separated by a trough in successive sections. Keep one side of the ground contact visible through varied low and high cover. Treat occlusion as unknown. For requested multi-view verification, fix light direction and track the same surface points in nearby views.
- **Outdoor scene:** one ground height function `h(x,y)`; land, paths and every item use it at their own place, sunk a few centimetres, trunks deeper on a slope. Trees in three or more shapes, nothing on the path.
  - A cliff is one continuous surface: a dense grid pushed in and out by ledges, vertical cracks and noise, coloured by height and slope. Never a wall with separate boulders stuck on; loose rocks only at its foot. Moss and grass lie as a skin on the ledges.
  - Mountains: the shape stays simple, the detail is in the colour. Each peak is a broad, lopsided cone with nearly straight sides, a clear tip, one or two lower shoulders and 5 to 7 large planes that can be seen in the light, joined by taking the highest value; a perfectly round, smooth cone looks like a toy; small peaks stand in front of large ones. Noise on the shape stays under 4% of the peak's height: more noise, ledges or pushing along the normal looks like melted wax. Paint one large image (2048 px or more) over the range, mapped by x across and by **distance along the slope** upwards, never from above: rock in two or three tones, mottled in patches of many sizes (no long drawn crack lines), one joined snow cap over the top third to half with a crisp ragged lower edge and a few islands below it, a little grass at the foot.
  - Trees stand on flat or gentle ground only, none on a mountain face or cliff wall. Take the height from the surface that is really on top there. A pine is 7 to 10 wide drooping skirts of branches that overlap, so that no trunk or bare tip shows between or above them, in three greens from middle to dark.
  - No bare ground: thousands of joined grass blades in clumps, flower groups in drifts, bushes and stones, denser at paths, walls, water and the front of the picture. The blades have nearly the colour of the ground below them; dark blades on light ground look like dirt. Flowers in three or more clear colours, most of them near the building.
  - Water: colour from deep to shallow in soft steps, foam at the edges and where it falls. A waterfall is one curved sheet with strands of different length, without a kink or a hard colour step. Straw, leaves and tiles are overlapping real pieces of varied length.
  - Each building gets its own small story near the door: arched frame, climbing plant, lamp, flower box, barrel. The stone base stops at the door frame, so that the whole door shows down to its step.
- **Character:** the face decides, then the hair, then the cloth.
  - Head: one smooth surface of 24 or more rings; full round cheeks down to mouth height, then a short curve to a small rounded chin; seen from the front the jaw is a soft U, never a long V. Eyes set on the curved face, with lid line and highlights, brows visible.
  - Hair: 40 or more locks in three layers with smooth S-waves that swing in the same direction, the front and side locks too if the hair is wavy; tapered ends, 16 or more steps along each lock so that no blocks show. They start inside the crown and hide the skull.
  - Skirt and cape: 14 or more pleats all the way round, also in front, about 1.5 cm deep at the waist and 4 cm at the hem, with rounded ridges, slightly unequal.
  - Anime cloth has plain clean colours; show it with folds and seams, not with a texture.
  - A collar or cuff is one closed strip with thickness and an even edge; where two layers meet, the lower one is clearly inside. Nothing cuts through.
  - Things on a belt touch the cloth and hang on a short visible loop. Hands with separate fingers; body hidden well inside the clothes.
  - The result is a still model. Bones, moves and the anime outline are a later step.
