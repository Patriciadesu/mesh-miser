<p align="center">
  <img src="images/hero.jpg" alt="mesh-miser: an anime character, a mountain valley and a mint scooter, all made as Blender code by an AI agent" width="100%">
</p>

<h1 align="center">mesh-miser</h1>

<p align="center">
  <b>An agent skill that builds detailed 3D models as Blender code, for far fewer tokens.</b><br>
  You describe it. Your AI agent writes it. You get a GLB that opens in a game engine, on the web or in Blender.
</p>

<p align="center">
  <img alt="Agent Skill" src="https://img.shields.io/badge/agent-skill-7fd6b0?style=flat-square">
  <img alt="Works with Claude Code and ChatGPT" src="https://img.shields.io/badge/works_with-Claude_Code_%2B_ChatGPT-e8c07a?style=flat-square">
  <img alt="Blender 5" src="https://img.shields.io/badge/Blender-5-f5792a?style=flat-square&logo=blender&logoColor=white">
  <img alt="Output: GLB" src="https://img.shields.io/badge/output-GLB-5b7cfa?style=flat-square">
  <img alt="44.90% fewer tokens across three fully logged briefs in 1.2.0" src="https://img.shields.io/badge/tokens-44.90%25_fewer_on_3_briefs-7fd6b0?style=flat-square">
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#benchmark-120">Benchmark</a> ·
  <a href="#with-chatgpt">Earlier ChatGPT test</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#questions">Questions</a> ·
  <a href="README.th.md">ภาษาไทย</a>
</p>

---

**New in 1.2.0 (v10)** · The skill now asks the agent to check gaps and overlaps where rigid parts meet and report any pairs it could not check. It also gives more precise guidance for straps, cables, recessed details and branching forms.

## Benchmark 1.2.0

**44.90% fewer tokens** across the three briefs with complete logs. Both methods passed the final technical checks on all 12 models.

GPT-6.3 Astra ran each brief three times per method at high effort. Totals include revisions, cached input counted once and output. Evaluation is tracked separately.

| Brief | No skill | 1.2.0 | Fewer tokens |
|---|---:|---:|---:|
| Character | 3,525,017 | 2,012,935 | 42.90% |
| Windmill valley | 3,243,986 | 2,102,001 | 35.20% |
| River village from a reference | 4,948,085 | 2,340,905 | 52.69% |
| **Three complete briefs** | **11,717,088** | **6,455,841** | **44.90%** |
| Scooter | 4,044,025 | ≥1,663,014 | Incomplete log |

The first scooter run with the skill lacks a closing record. Its group total is a lower bound, so both scooter groups are excluded from the percentage. Across the other three briefs, cached input fell from 11,331,245 to 6,132,873 tokens and model requests fell from 193 to 105.

**Visual results varied.** The character gained in median realism (7.6 to 8.1) and brief fit (9.2 to 9.3). The river village saved the most tokens but scored lower on both measures.

**River village, trial 2 of 3**

| No skill | With 1.2.0 |
|:---:|:---:|
| [![River village, trial 2 of 3 · No skill](benchmarks/1.2.0/views/JB2.jpg)](benchmarks/1.2.0/views/JB2.jpg) | [![River village, trial 2 of 3 · With 1.2.0](benchmarks/1.2.0/views/JT2.jpg)](benchmarks/1.2.0/views/JT2.jpg) |

[Compare all 24 models](benchmarks/1.2.0/) · [Method, scores and evaluation tokens](skills/mesh-miser/references/results.md) · [Per run](benchmarks/1.2.0/runs.csv) · [Per round and differences](benchmarks/1.2.0/rounds.csv)

> The examples and the Claude and ChatGPT comparisons below are from earlier versions. They are separate from the 1.2.0 results above.

## What it makes

<table>
  <tr>
    <td width="33%"><img src="images/scooter.jpg" alt="A mint scooter with a tan seat and a leather suitcase"></td>
    <td width="33%"><img src="images/character.jpg" alt="An anime character with long teal hair and a green cape"></td>
    <td width="33%"><img src="images/valley.jpg" alt="A valley with a windmill, a waterfall, a cottage and a lake"></td>
  </tr>
  <tr>
    <td align="center"><b>Objects and vehicles</b><br>452k tokens · 10 min</td>
    <td align="center"><b>Stylised characters</b><br>464k tokens · 10 min</td>
    <td align="center"><b>Outdoor scenes</b><br>621k tokens · 17 min</td>
  </tr>
</table>

Rooms work too. No image-to-3D service, no downloaded models: every shape is code that you can read and change.

mesh-miser can be used with [Sculta](https://github.com/wrong-nebula/sculta) too.

## Why it is cheaper

Each time an AI agent takes a turn, it reads the whole conversation again. Build, look, nudge, build, look, nudge: twenty small turns cost far more than a few big ones, even when the code is the same length.

mesh-miser puts the work into a few full turns, and its build tool lists **every** fault at once instead of stopping at the first.

## With and without

**Earlier versions** · The same three requests, made three ways by Claude. For ChatGPT, see [below](#with-chatgpt). Lower tokens are better, higher scores are better.

<p align="center">
  <img src="images/compare.jpg" alt="Scooter, character and valley, each made with no skill, with mesh-miser and with blender-skills, with tokens and scores" width="100%">
</p>

| Tokens | No skill | mesh-miser | [blender-skills](https://github.com/arjun988/blender-skills) |
|---|---:|---:|---:|
| Scooter | 931,100 | **451,638** (-51%) | 1,610,555 (+73%) |
| Character | 1,106,584 | **464,217** (-58%) | 2,212,603 (+100%) |
| Valley | 2,262,773 | **621,478** (-73%) | 1,951,162 (-14%) |
| **All three** | 4,300,457 | **1,537,333** (-64%) | 5,774,320 (+34%) |

| Looks / detail, out of 10 | No skill | mesh-miser | blender-skills |
|---|---:|---:|---:|
| Scooter | 7 / 7.5 | **7.5 / 8** | **7.5 / 8** |
| Character | 7.5 / 7.5 | **8 / 8** | 7.5 / 7.5 |
| Valley | 7.5 / 8.5 | 8 / 8.5 | **8.5 / 8.5** |

**Where it does not win:** for wide scenery, blender-skills looked best, at about three times the tokens. Using both skills together cost more and mostly did not score higher.

<details>
<summary><b>How this was tested, and what it does not prove</b></summary>

<br>

- Claude Opus 5.6 made every model, in Blender 5.3.1, from the same requests.
- Three AI judges scored the pictures without seeing which method made them. The table shows the middle score. No people scored them.
- **Each job was made once per method**, so a small gap can be luck.
- An earlier valley run, with older looks rules, scored half a point below no skill.
- The looks rules changed a little after these mesh-miser runs. The Claude tests of those revised rules used blender-skills alongside mesh-miser.
- The no-skill valley run was interrupted once and then continued.
- Tokens are the total, including text the AI read again from cache. That is not the same as a price.
- The pictures come from a web viewer that added the light and the character's ink outline. The GLB has the shapes, colours and textures.

All numbers, with the two-skill runs: [results.md](skills/mesh-miser/references/results.md). Side by side pictures with all four methods: [scooter](images/scooter_compare.jpg), [character](images/character_compare.jpg), [valley](images/valley_compare.jpg).

</details>

## With ChatGPT

**Version 1.0.1** · The same three requests again, made by ChatGPT (GPT-6.3 Astra). **The skill used 91% fewer tokens and 37% less time, but only the character looked better. The scooter and the valley looked worse.**

<p align="center">
  <img src="images/chatgpt_compare.jpg" alt="Scooter, character and valley made by ChatGPT, without a skill and with mesh-miser, with tokens and scores" width="90%">
</p>

| | No skill | mesh-miser |
|---|---:|---:|
| Scooter: tokens | 2,856,153 | **308,680** (-89%) |
| Scooter: looks / detail | **8.5 / 8.5** | 7 / 8 |
| Character: tokens | 3,129,092 | **230,338** (-93%) |
| Character: looks / detail | 6 / 7.5 | **8 / 8.5** |
| Valley: tokens | 3,812,753 | **389,948** (-90%) |
| Valley: looks / detail | **8.5 / 8.5** | 7 / 7 |
| **All three: tokens** | 9,797,998 | **928,966** (-91%) |
| **All three: time** | 43 min | **27 min** (-37%) |

- **The price falls less than the tokens.** Most of the no-skill tokens are cached re-reading, which costs less. Without those, the skill used 39% fewer.
- **Probable reason for the looks:** on its own, ChatGPT took about 70 turns per model and kept polishing. With the skill it took 7 to 11.
- **One try each, scored by AI judges**, so which jobs gain or lose looks may change on another try. The token gap was large in all three.
- See the [1.2.0 benchmark](#benchmark-120) for repeated trials and six views of every model.

Details and faults: [results.md](skills/mesh-miser/references/results.md#chatgpt-with-and-without-this-skill).

## Install

**Claude Code, as a plugin**

```text
/plugin marketplace add Patriciadesu/mesh-miser
/plugin install mesh-miser@mesh-miser
```

**ChatGPT (Codex), as a plugin**

```bash
codex plugin marketplace add Patriciadesu/mesh-miser
codex plugin add mesh-miser@mesh-miser
```

Or ask inside ChatGPT's Codex, then start a new chat:

```text
$skill-installer install https://github.com/Patriciadesu/mesh-miser/tree/main/skills/mesh-miser
```

**Any agent that supports skills**

```bash
npx skills add Patriciadesu/mesh-miser
```

**By hand**

```bash
git clone https://github.com/Patriciadesu/mesh-miser
mkdir -p ~/.claude/skills
cp -r mesh-miser/skills/mesh-miser ~/.claude/skills/
```

For ChatGPT, copy it to `~/.agents/skills/`, or to `.agents/skills/` inside one project. For another agent, use that agent's skills folder.

**You also need**

- [Blender 5](https://www.blender.org/download/)
- Python 3 with NumPy: `pip install numpy`. If you have no Python, the agent can use the one inside Blender's folder.

## Use

Ask in your own words. In ChatGPT's Codex you can also type `$` and choose mesh-miser.

> Use mesh-miser to make a classic mint scooter with a tan seat and a small suitcase as a GLB for my game.

> Use mesh-miser to build a cosy old country kitchen with a stone oven, 6 by 5 metres.

> Use mesh-miser to make a wooden treasure chest under 20,000 triangles. The lid must be a separate part.

Sizes, a triangle limit and the parts you want to move later all help. If you give no sizes, the agent chooses realistic ones.

If Blender is not found, add its path to your request. Want more polish? Ask for more rounds. The skill keeps to its small number of turns until you say otherwise.

### What you get

| File | What it is |
|---|---|
| `final.glb` | The model, ready for a game engine or the web |
| `final.blend` | The same model to edit in Blender |
| `parts/*.py` | The code, split into parts |
| `sheet.jpg` | One picture with six views |

You also get a check of part names, sizes and the triangle count, which ends in `RESULT ALL PASS` or names what is still wrong.

## How it works

```mermaid
flowchart LR
    A["Your request"] --> B["Turn 1<br>sizes + all the code"]
    B --> C["Build<br>every fault listed at once<br>six views in one picture"]
    C --> D["Turn 2<br>fix everything together"]
    D --> E["Turn 3<br>improve the weakest places"]
    E --> F["final.glb"]
```

1. **Big first version.** The agent writes the wanted sizes and all the parts in one turn.
2. **One list of faults.** Every part is built, even when another one fails, so one fix round covers all of them.
3. **One picture.** Six views on a single sheet, instead of a new screenshot for every question.
4. **One round for looks.** The weakest places are improved using short rules for objects, rooms, scenery and characters.

The target is four turns. In earlier tests Claude took six, against 9 to 22 without the skill. ChatGPT took 7 to 11, against 67 to 73.

## What is in the repo

```text
skills/mesh-miser/
├── SKILL.md                 the method and the looks rules
├── scripts/
│   ├── make_blender.py      builds, lists all faults, exports the GLB
│   ├── sheet.py             draws the six views
│   ├── check_glb.py         checks names and sizes in a finished GLB
│   └── count_tokens.py      counts tokens from Claude Code or ChatGPT logs
├── agents/openai.yaml       name and example shown in ChatGPT
└── references/              test results, guides, kitchen example
```

## Questions

<details>
<summary><b>Does it work with agents other than Claude Code?</b></summary>
<br>
It is plain text and Python, so any agent that can read a skill, write files and run commands should manage. It was tested with Claude Code and with ChatGPT's Codex command line.
</details>

<details>
<summary><b>Can I animate the character?</b></summary>
<br>
Not straight away. You get a still model without bones. Rigging is a separate step in Blender.
</details>

<details>
<summary><b>Why does my Blender material look different in the GLB?</b></summary>
<br>
GLB cannot store Blender's procedural materials. The skill uses plain values and small images instead, and those do survive.
</details>

<details>
<summary><b>How do I count my own tokens?</b></summary>
<br>
Run <code>python count_tokens.py mine=log.jsonl</code> from the skill's <code>scripts</code> folder, with a Claude Code log from <code>~/.claude/projects/</code> or a ChatGPT log from <code>~/.codex/sessions/</code>. It counts every turn, including the text that was read again.
</details>

<details>
<summary><b>ChatGPT on Windows made a file that I cannot open. Why?</b></summary>
<br>
Versions before 1.1.0 left <code>final.glb</code> with the private access rights of ChatGPT's safety sandbox. Update the skill and build again.
</details>

## Credits

[Blender](https://www.blender.org/) does the building. [blender-skills](https://github.com/arjun988/blender-skills) by arjun988 was the comparison, and it is worth a look for scenery. Both are separate projects and are not included here.

Found a bug or made something nice? [Open an issue](https://github.com/Patriciadesu/mesh-miser/issues).
