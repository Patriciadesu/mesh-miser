# Test results

## Mesh-miser 1.2.0 (v10)

**All 12 models passed the final technical checks with the skill, as did all 12 without it.** Across the three briefs with complete records, the skill used 5,261,247 fewer tokens (44.90%). The largest saving came on the river village, where both visual scores fell.

[Compare all 24 final models](../../../benchmarks/1.2.0/) · [Run data](../../../benchmarks/1.2.0/runs.csv) · [Round data and differences](../../../benchmarks/1.2.0/rounds.csv)

### Creator tokens

Each row sums three runs per method, including fixes and unsuccessful builds. Cached input is a subset of input. Total tokens equal input plus output. Billing depends on the provider's rates.

| Brief | No skill | Of which cached | 1.2.0 | Of which cached | Reduction |
|---|---:|---:|---:|---:|---:|
| Character | 3,525,017 | 3,418,526 | 2,012,935 | 1,913,803 | 42.90% |
| Windmill valley | 3,243,986 | 3,129,599 | 2,102,001 | 1,981,497 | 35.20% |
| River village | 4,948,085 | 4,783,120 | 2,340,905 | 2,237,573 | 52.69% |
| **Three complete briefs** | **11,717,088** | **11,331,245** | **6,455,841** | **6,132,873** | **44.90%** |
| Scooter | 4,044,025 | 3,926,638 | ≥1,663,014 | ≥1,521,663 | Unranked |

**Scooter caveat.** The first skill run (ST1) produced both model files and a final preview. Its log ends after round 3 without the closing response. Recorded usage is a lower bound. Both scooter groups are excluded from the aggregate, including the two complete skill runs.

The reduction is calculated from the sums of the nine runs on each side. Model requests fell from 193 to 105 even as build attempts rose from 31 to 35. Cached reads account for 5,198,372 of the 5,261,247 tokens saved. Output changed little, from 112,105 to 111,435 tokens.

### Blind review

Median scores out of 10 over three final models per cell. Realism is judged within the requested style. Brief fit includes the reference image for the village. The two scores are independent of the technical checks.

| Brief | Realism, no skill | Realism, 1.2.0 | Brief fit, no skill | Brief fit, 1.2.0 |
|---|---:|---:|---:|---:|
| Scooter | 8.4 | 8.1 | 9.2 | 9.1 |
| Character | 7.6 | 8.1 | 9.2 | 9.3 |
| Windmill valley | 7.6 | 7.8 | 9.3 | 8.9 |
| River village | 7.5 | 7.2 | 7.3 | 7.1 |

### How the results were collected

- December 2026. GPT-6.3 Astra at high effort, Blender 5.3.1. The [tested skill](https://github.com/Patriciadesu/mesh-miser/blob/d358be0fc40d4abf62967a117d09e66c6f7667bd/skills/mesh-miser/SKILL.md) was identical across all 12 skill runs. The baseline used the same build and inspection scripts without the skill instructions.
- Within each brief, both methods had the same brief, specifications, tools and six camera views. Only the village used a reference image. Each run began separately. The scooter baseline came from an earlier matching batch. Initial context sizes varied.
- Final checks covered the GLB and Blender files, required groups and bounds, plus task-specific checks. The scooter had a 150,000-triangle limit, a 3 mm wheel-center tolerance and intersection tests outside a 100 mm hub radius. The character had a 200,000-triangle limit. The village checks included water and boat bounds. A pass applies to the measured requirements only.
- Three separate AI review roles checked technical compliance, realism and brief fit. The visual reviewers saw anonymous six-view sheets. Each criterion had one reviewer at a time. Small score gaps and three repeats give limited evidence about future runs. No visual cutoff was used.
- The review covered 48 models across four methods. The 24 results above use that common scoring round. Visual review resumed after an interruption. Both recorded portions are included below. Review usage covers the full 48-model batch and cannot be assigned precisely to these 24 models.

| Evaluation only | Total tokens | Of which cached |
|---|---:|---:|
| Realism | 5,411,365 | 5,252,642 |
| Brief fit | 4,925,354 | 4,817,270 |
| Technical checks | 743,441 | 711,888 |
| **Total, excluded from creator tokens** | **11,080,160** | **10,781,800** |

### Reading the CSV files

Run IDs start with S (scooter), C (character), V (windmill valley) or J (river village). B means baseline and T means 1.2.0. The number is a trial index. Trials with the same index did not share a random seed.

In `rounds.csv`, R1 through R5 cover work up to a build and its associated preview request where available. A round can include several model requests. `close` covers remaining work, and `TOTAL` repeats the full run sum. Exclude those summary rows when adding phases. Deltas are skill minus baseline. A blank means a missing phase or a withheld comparison, including all ST1 differences.

---

## Earlier benchmarks

The remaining sections describe older releases. The first comparison used GPT-6.3 Astra and Claude Opus 5.6. Other tests used Claude Opus 5.6, Sculta 0.5.0 and Blender 5.3.1 unless stated.

## ChatGPT, with and without this skill

Maker: GPT-6.3 Astra, effort high, in the Codex command line 0.180.0-alpha.5.1 on Windows. Blender 5.3.1, the same three requests as in the rounds below, one try each. The skill was version 1.0.1. Other skills, plugins, memories and connected tools were switched off. Three new blind AI judges, middle score. The older Claude models were scored again in the same round.

| | ChatGPT, no skill | ChatGPT, this skill | Claude, no skill | Claude, this skill |
|---|---:|---:|---:|---:|
| Scooter: looks / detail | **8.5 / 8.5** | 7 / 8 | 7.5 / 7.5 | 8 / 8 |
| Scooter: all tokens, turns | 2,856,153, 68 | **308,680**, 9 | 931,100, 9 | 451,638, 6 |
| Character: looks / detail | 6 / 7.5 | **8 / 8.5** | 7 / 7 | 7.5 / 7 |
| Character: all tokens, turns | 3,129,092, 67 | **230,338**, 7 | 1,106,584, 11 | 464,217, 6 |
| Valley: looks / detail | **8.5 / 8.5** | 7 / 7 | 8 / 8.5 | 7.5 / 8.5 |
| Valley: all tokens, turns | 3,812,753, 73 | **389,948**, 11 | 2,262,773, 22 | 621,478, 6 |
| All three, tokens | 9,797,998 | **928,966** (-91%) | 4,300,457 | 1,537,333 (-64%) |

| ChatGPT, all three jobs | No skill | This skill | Change |
|---|---:|---:|---:|
| Tokens read again from cache | 9,520,908 | 760,726 | -92% |
| Other input tokens | 195,623 | 105,448 | -46% |
| Tokens written | 81,467 | 62,792 | -23% |
| Making time | 42:59 | 27:10 | -37% |
| Pictures looked at | 68 | 11 | -84% |

- **All three judges agreed inside each ChatGPT pair:** no skill was better for the scooter and the valley, this skill for the character.
- **How much of that is luck is not known.** Each model was made once. The judges vary too: over all our rounds, the same no-skill files from Claude scored 6.5 to 7.5 (scooter), 7 to 8 (character) and 6.5 to 8 (valley) for looks. The half-point gaps between the two Claude columns are inside that range.
- Faults with the skill. Scooter: lumpy body under the seat, ragged edge on the horn cover, cables and rack tubes that end in the air, hardly any front tyre tread. Character: cape edge at the shoulder, stiff sleeves. Valley: blocky cliff, square ivy, a waterfall that starts below a rock lip, balloon trees.
- Faults without it. Scooter: faceted seat column, no fork seen from the right. Character: no visible neck, hair like a helmet, broken strap and collar. Valley: a waterfall like a thick slab, coarse tree crowns.
- Names and sizes, checked separately with the limits of the test: no skill passed all three. With the skill the valley passed, the scooter's rear wheel was 25 mm out (limit 20) and the dress 85 mm out (limit 80). The skill's own check had passed both, because the limits that it recommended were looser.
- Each run with the skill used 4 builds, so also the repair.
- **Changed after this test, in 1.1.0:** tighter recommended size limits, files that stay readable for the user under ChatGPT's Windows sandbox, a hint to use Blender's own Python, and a token counter that reads ChatGPT logs. The build tool was run again inside that sandbox. The AI runs were not repeated.
- Six jobs ran side by side, so times are approximate. ChatGPT and Claude totals come from different logs: compare inside one AI first.

## Both skills together (Blender 5.3.1)

"Both skills" means that the maker really called this skill (the present looks rules) and also read the matching pages of blender-skills v1.3.0. This skill decided the way of working, and won where the two disagreed. "This skill" was made earlier: scooter and valley with the rules before the present ones, the character with the rules before that. "Skill's page + blender-skills" is the older try, where an older version of this page was pasted into the request. Five entries, three new blind judges, all scored again. Compare scores only inside one round.

| | No skill | This skill | Both skills | Skill's page + blender-skills | blender-skills |
|---|---:|---:|---:|---:|---:|
| Scooter: looks / detail | 7 / 7.5 | 7.5 / 8 | 7.5 / 8 | **8.5 / 8.5** | 7.5 / 8 |
| Scooter: all tokens, turns | 931,100, 9 | **451,638**, 6 | 729,660, 7 | 599,836, 6 | 1,610,555, 16 |
| Character: looks / detail | 7.5 / 7.5 | **8 / 8** | 6.5 / 7 | 7 / 7 | 7.5 / 7.5 |
| Character: all tokens, turns | 1,106,584, 11 | **464,217**, 6 | 829,319, 8 | 500,546, 6 | 2,212,603, 21 |
| Valley: looks / detail | 7.5 / 8.5 | 8 / 8.5 | 7.5 / 7.5 | 7 / 7.5 | **8.5 / 8.5** |
| Valley: all tokens, turns | 2,262,773, 22 | **621,478**, 6 | 649,507, 6 | 658,194, 6 | 1,951,162, 21 |
| All three, tokens | 4,300,457 | **1,537,333** (-64%) | 2,208,486 (-49%) | 1,758,576 (-59%) | 5,774,320 (+34%) |

- **Both skills together did not beat this skill alone in any of the three jobs**, and cost 5% to 79% more tokens.
- The character's number holds an accident: one build was stopped from outside and repeated. Without it, about 559,000 tokens, still 20% more than this skill alone.
- Faults the judges named. Scooter: a rack strut that ends in the air, a stepped gap at the shield foot. Character: collar cut through the cape in white shards, a lump on the crown, thick front locks, a flat skirt front; the dress also missed its asked height. Valley: plain cone mountains, blotchy cliff, thatch like boards.
- The older try did better on the scooter and worse on the valley than the new one, so the mix varies a lot from try to try.
- Claude has not been tested with the present looks rules alone. This round cannot tell whether they or the extra pages caused the lower scores.
- Making time of both skills: scooter 12:50, character 12:02, valley 16:26, without a long pause caused by a usage limit.

## The round before: scooter and valley, with changed looks rules

Five entries per job, three new blind judges. "Earlier rules" and "changed rules" are two revisions of this skill; the working steps are the same. Compare scores only inside one round.

| | No skill | Skill, earlier rules | Skill, changed rules | Skill's page + blender-skills | blender-skills |
|---|---:|---:|---:|---:|---:|
| Scooter: looks / detail | 6.5 / 7 | 8 / 8.5 | 7.5 / 7.5 | **8.5 / 8.5** | 7.5 / 7.5 |
| Scooter: all tokens | 931,100 | 472,930 | **451,638** | 599,836 | 1,610,555 |
| Valley: looks / detail | 7.5 / 8.5 | 7 / 8 | 7.5 / 8.5 | 7 / 7.5 | **8.5 / 8.5** |
| Valley: all tokens | 2,262,773 | **570,851** | 621,478 | 658,194 | 1,951,162 |

- **Valley: the changed mountain rules helped.** It now scores the same as no skill with 73% fewer tokens; two of the three judges still ranked no skill just above it. blender-skills stays clearly ahead on looks, with three times the tokens. Left: mountains like smooth cones with drawn crack lines, pines like stacked tubes with bare tips.
- **Scooter: the changed panel rules did not help.** All three judges ranked the scooter made with the earlier rules higher. One try each, so this can be luck, but there was no reason to keep them.
- After this round the scooter rules went back close to the earlier ones, and lines about pines, mountains that are too smooth, and loose ends were added. These last edits were then tested only together with blender-skills, see above.
- Making time: scooter 10:02, valley 17:27.

## Scooter, character and valley, four ways, the round before

The same request without any skill, with this skill, with this skill's page plus the matching craft pages of [blender-skills](https://github.com/arjun988/blender-skills) v1.3.0 (about 30 KB of extra reading, same limits on turns), and with blender-skills alone (read from a folder). The makers could look at pictures.

| | No skill | This skill | This skill's page + blender-skills | blender-skills |
|---|---:|---:|---:|---:|
| Scooter: looks / detail | 7 / 7 | 8 / 8.5 | **8.5 / 8.5** | 7.5 / 7.5 |
| Scooter: all tokens, turns | 931,100, 9 | **472,930**, 6 | 599,836, 6 | 1,610,555, 16 |
| Character: looks / detail | 7.5 / 8 | **8 / 8** | 7 / 7 | 7 / 7.5 |
| Character: all tokens, turns | 1,106,584, 11 | **464,217**, 6 | 500,546, 6 | 2,212,603, 21 |
| Valley: looks / detail | 7.5 / 8.5 | 7 / 8 | 7 / 7.5 | **8.5 / 8.5** |
| Valley: all tokens, turns | 2,262,773, 22 | **570,851**, 6 | 658,194, 6 | 1,951,162, 21 |
| All three, tokens | 4,300,457 | **1,507,998** (-65%) | 1,758,576 (-59%) | 5,774,320 (+34%) |

- Objects and characters: the skill used about half the tokens of no skill or less, and scored higher. All three judges gave it the best looks score for the character.
- The extra craft pages cost 8% to 27% more tokens than the skill alone. They helped the scooter a little (curved leg shield, trim lines, vents) and did not help the character or the valley.
- **Valley: still the weak spot.** Both short ways lost to no skill and to blender-skills. The judges called the mountains lumpy or melted: too much noise pushed into the mesh. The mountain rules were changed after this test, after what the best valley did; see the round above.
- An earlier round with the revision before this one: scooter 495,021 tokens, valley 594,766, so the token saving repeats.
- Making time: scooter 10:33, character 10:15, valley 14:09. Without a skill 11:39, 10:49 and 52:02 (interrupted, so its time and tokens are less certain).
- The looks rules were written from faults seen in earlier tries of the same three jobs. A new job would be a harder test.

# Older results, with an earlier version of the method

No pictures and at most a few builds. Same room text and same size checks for both tools.

## Kitchen, both tools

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

The kitchen's Sculta code was built again later with 0.5.1: all checks passed and the geometry was identical; only the version stamp in the file differs.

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

## What saves the tokens

1. Everything needed is on one page; no other guides are read.
2. All parts written, built and looked at in the same turn.
3. A checker that lists every fault at once.
4. A hard limit of 4 turns and 3 builds, with one picture sheet per build.

## Limits

- One try per room and way of working, so small differences can be luck.
- The judges were three AI judges of the same model family. Tool names were hidden from them.
- The PC was running other work, so times are approximate.
- Token totals are not a price. Cached tokens cost less.
- Two rooms, one valley, one scooter and one character. Animation inside the tools was not tested.
- Judges gave whole numbers for the last three, so do not compare them closely with the rooms.
