# Test results

December 2026. Same room text and same size checks for both tools. Maker: Claude Opus 5.6. Sculta 0.5.0, Blender 5.3.1 unless stated.

## Kitchen, both tools with this method

| | Blender 5.3.1 | Sculta 0.5.0 |
|---|---:|---:|
| Looks, 0 to 10 | 8.0 | 7.3 |
| Detail, 0 to 10 | 8.0 | 7.6 |
| All tokens | 320,721 | 189,482 |
| of which read again from cache | 139,555 | 31,994 |
| of which other input | 102,156 | 91,521 |
| of which written | 79,010 | 65,967 |
| AI requests / builds | 3 / 2 | 2 / 1 |
| Making time | 10:19 | 8:43 |
| Rebuild time | 3.63 s | 3.48 s |
| Processor time | 4.30 s | 5.73 s |
| Peak memory | 360 MB | 263 MB |
| GLB size | 12.40 MB | 18.83 MB |
| Triangles | 279,842 | 307,927 |
| Web speed, original / merged | 206 / 366 fps | 242 / 438 fps |
| Draw calls, original / merged | 1,004 / 266 | 1,079 / 269 |

Sculta used 41% fewer tokens in total, but only 13% fewer without the cached re-reading. One naming slip on the Blender side caused its second build and most of the gap.

Visible faults, Blender: burnt-out stove glow, plain fridge, bare wall, scattered hood stones, oversized egg. Sculta: lamp bowl too bright, brick patches that look stuck on, a rail through the dresser back, flat chopping boards, a gap between the fridge doors, rails that stop abruptly.

## Study room, three ways of working

| | Tokens | Requests | Looks / detail |
|---|---:|---:|---:|
| Sculta, normal way | 1,928,366 | 20 | other judges |
| Sculta, short guide | 641,578 | 7 | 7.3 / 7.1 |
| Sculta, this method | 194,687 | 2 | 7.5 / 7.5 |
| Blender 5.2.2, normal way | 1,665,205 | 15 | other judges |
| Blender, short guide | 234,961 | 3 | 7.6 / 8.1 |
| Blender, this method | 223,859 | 2 | 8.5 / 8.7 |

In the normal way the maker could look at pictures and improve the room. Other judges scored that round (Blender 8.7 / 8.6, Sculta 6.9 / 6.8), so do not compare those scores with the table.

## Not a room: valley, scooter, character

One brief each, made once per tool with this method. The makers saw no pictures.

| | Valley, Blender | Valley, Sculta | Scooter, Blender | Scooter, Sculta | Character, Blender | Character, Sculta |
|---|---:|---:|---:|---:|---:|---:|
| Looks, 0 to 10 | 8 | 6 | 8 | 6 | 6 | 5 |
| Detail, 0 to 10 | 8 | 6 | 8 | 7 | 6 | 5 |
| All tokens | 219,254 | 517,652 | 303,201 | 232,851 | 266,068 | 486,027 |
| Builds | 1 | 3 | 2 | 2 | 2 | 4 |
| Making time | 11:26 | 14:14 | 10:22 | 6:55 | 8:40 | 9:51 |
| Rebuild time | 30.5 s | 1.1 s | 2.2 s | 0.9 s | 2.7 s | 0.9 s |
| Peak memory | 837 MB | 194 MB | 236 MB | 188 MB | 257 MB | 190 MB |
| GLB size | 27.3 MB | 6.3 MB | 3.3 MB | 5.3 MB | 3.5 MB | 2.0 MB |
| Triangles | 649,147 | 582,900 | 134,410 | 124,102 | 187,020 | 88,118 |

All three judges preferred the Blender version each time. They called the Blender valley and scooter usable as they are, and the other four usable with fixes. Blender's second builds, for the scooter and the character, only brought the triangles under the limit. Sculta's extra builds came from macros used after `|`, steep `sheet` surfaces and hair locks that meet at the crown; the language page now warns about them, but that has not been tested again.

The character is a still model. Its bones, moves and anime look were added later in the web viewer, the same way for both.

## What saved the tokens

1. Whole brief in the first message, with a correct one-page language guide.
2. All parts written, and the build started, in the same turn.
3. A checker that lists every fault at once.
4. No polishing rounds and no pictures in the maker's conversation.

## Limits

- One try per room and way of working, so small differences can be luck.
- The judges were three AI judges of the same model family. Tool names were hidden from them.
- The PC was running other work, so times are approximate.
- Token totals are not a price. Cached tokens cost less.
- Two rooms, one valley, one scooter and one character. Animation inside the tools was not tested.
- Judges gave whole numbers for the last three, so do not compare them closely with the rooms.
