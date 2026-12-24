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
- Two rooms only. Characters, animation and outdoor scenes were not tested.
