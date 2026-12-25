<p align="center">
  <img src="images/hero.jpg" alt="mesh-miser: an anime character, a mountain valley and a mint scooter, all made as Blender code by an AI agent" width="100%">
</p>

<h1 align="center">mesh-miser</h1>

<p align="center">
  <b>An agent skill that builds detailed 3D models as Blender or Sculta code, for far fewer tokens.</b><br>
  You describe it. Your AI agent writes it. You get a GLB that opens in a game engine, on the web or in Blender.
</p>

<p align="center">
  <img alt="Agent Skill" src="https://img.shields.io/badge/agent-skill-7fd6b0?style=flat-square">
  <img alt="Blender 5" src="https://img.shields.io/badge/Blender-5-f5792a?style=flat-square&logo=blender&logoColor=white">
  <img alt="Works with Sculta 0.5" src="https://img.shields.io/badge/Sculta-0.5-c98b4b?style=flat-square">
  <img alt="Output: GLB" src="https://img.shields.io/badge/output-GLB-5b7cfa?style=flat-square">
  <img alt="64% fewer tokens in the test" src="https://img.shields.io/badge/tokens-64%25_fewer_in_our_test-7fd6b0?style=flat-square">
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#with-and-without">Results</a> ·
  <a href="#sculta">Sculta</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#questions">Questions</a> ·
  <a href="README.th.md">ภาษาไทย</a>
</p>

---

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

Rooms work too, [see the Sculta kitchen](#sculta). No image-to-3D service, no downloaded models: every shape is code that you can read and change.

## Why it is cheaper

Each time an AI agent takes a turn, it reads the whole conversation again. Build, look, nudge, build, look, nudge: twenty small turns cost far more than a few big ones, even when the code is the same length.

mesh-miser puts the work into a few full turns, and its build tool lists **every** fault at once instead of stopping at the first.

## With and without

The same three requests, made three ways. Lower tokens are better, higher scores are better.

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
- The looks rules changed a little after these mesh-miser runs. The present rules have only been tested together with blender-skills.
- The no-skill valley run was interrupted once and then continued.
- Tokens are the total, including text the AI read again from cache. That is not the same as a price.
- The pictures come from a web viewer that added the light and the character's ink outline. The GLB has the shapes, colours and textures.

All numbers, with the two-skill runs: [results.md](skills/mesh-miser/references/results.md). Side by side pictures with all four methods: [scooter](images/scooter_compare.jpg), [character](images/character_compare.jpg), [valley](images/valley_compare.jpg).

</details>

## Sculta

**No Blender? Use [Sculta](https://github.com/wrong-nebula/sculta).** It is a new open-source 3D engine made for AI agents: one small npm package, no desktop program. mesh-miser comes with its own Sculta path, and we would love to see more people try it.

<p align="center">
  <img src="images/sculta_kitchen.jpg" alt="A country kitchen made with Sculta: green cupboards, a glowing stove, a dresser with plates and an island with bread and fruit" width="100%">
</p>

<p align="center"><i>All Sculta code, written by the agent in 9 minutes. It passed every check on the first build. 189k tokens.</i></p>

| Same room, same method | Blender | Sculta |
|---|---:|---:|
| Kitchen, tokens | 320,721 | **189,482** |
| Kitchen, looks / detail | **8 / 8** | 7.3 / 7.6 |
| Study room, tokens | 223,859 | **194,687** |
| Study room, looks / detail | **8.5 / 8.7** | 7.5 / 7.5 |

For the same study room, Sculta's normal way of working took 1,928,366 tokens. This method took 194,687, **90% fewer**. The normal run also looked at pictures and was scored by other judges, so this compares cost, not looks.

**Pick Sculta for** rooms and hard objects, a tiny install, or a computer without Blender. **Pick Blender for** the best looks, and for landscapes and characters, where Sculta took about twice the tokens.

**What the Sculta path adds**

- a [short language page](skills/mesh-miser/references/sculta-language.md), so the agent need not read the full manual
- a [builder](skills/mesh-miser/scripts/build_sculta.py) that lists every faulty statement in one run, with file and line
- a [ready brief](skills/mesh-miser/references/brief-template.md) and the [full kitchen request](skills/mesh-miser/references/example-kitchen.md) to copy from

```bash
npm install sculta-3d@0.5.1 --ignore-scripts
```

> Use mesh-miser with Sculta to build a cosy old country kitchen as a GLB.

Sculta also has [its own official skill](https://github.com/wrong-nebula/sculta/tree/main/skills/sculta), which covers the whole engine. mesh-miser covers one thing: a detailed model in very few turns.

<details>
<summary><b>About these numbers</b></summary>

<br>

One try per room and tool, made with an earlier version of the method, with Sculta 0.5.0. The kitchen's code was built again with 0.5.1 and gave identical geometry. In the kitchen, one naming slip on the Blender side caused a second build and most of the token gap. The Sculta path draws no picture sheet, and Sculta 0.5.0 cannot export bones. [All numbers](skills/mesh-miser/references/results.md).

</details>

## Install

**Claude Code, as a plugin**

```text
/plugin marketplace add Patriciadesu/mesh-miser
/plugin install mesh-miser@mesh-miser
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

For another agent, copy the same folder into that agent's skills folder.

**You also need**

- [Blender 5](https://www.blender.org/download/), or Node.js with [Sculta](#sculta)
- Python 3 with NumPy: `pip install numpy`

## Use

Ask in your own words:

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

The target is four turns. In the test it took six, against 9 to 22 without the skill.

## What is in the repo

```text
skills/mesh-miser/
├── SKILL.md                 the method and the looks rules
├── scripts/
│   ├── make_blender.py      builds, lists all faults, exports the GLB
│   ├── sheet.py             draws the six views
│   ├── check_glb.py         checks names and sizes in a finished GLB
│   ├── count_tokens.py      counts tokens from Claude Code logs
│   └── build_sculta.py      builds Sculta code and lists all faults
└── references/              test results, Sculta guide, kitchen example
```

## Questions

<details>
<summary><b>Does it work with agents other than Claude Code?</b></summary>
<br>
It is plain text and Python, so any agent that can read a skill, write files and run commands should manage. The tests were done with Claude only.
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
<summary><b>Can I use it without Blender?</b></summary>
<br>
Yes, with <a href="#sculta">Sculta</a> and Node.js. Say "use Sculta" in your request.
</details>

<details>
<summary><b>How do I count my own tokens?</b></summary>
<br>
Run <code>python count_tokens.py mine=log.jsonl</code> from the skill's <code>scripts</code> folder, with a Claude Code log from <code>~/.claude/projects/</code>. It counts every turn, including the text that was read again.
</details>

## Credits

[Blender](https://www.blender.org/) and [Sculta](https://github.com/wrong-nebula/sculta) by wrong-nebula do the building. [blender-skills](https://github.com/arjun988/blender-skills) by arjun988 was the comparison, and it is worth a look for scenery. All three are separate projects and are not included here.

Found a bug or made something nice? [Open an issue](https://github.com/Patriciadesu/mesh-miser/issues).
