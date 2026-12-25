# one-shot-3d-room

An agent skill that makes a detailed 3D asset, character, room or outdoor scene as a GLB file, by writing **Blender** Python code in very few AI turns. **Sculta** works too.

สกิลสำหรับให้ AI สร้างสิ่งของ ตัวละคร ห้อง หรือฉากวิวแบบ 3D เป็นไฟล์ GLB ด้วยโค้ด **Blender** โดยใช้จำนวนรอบน้อยมาก จึงใช้ token น้อยลง ใช้กับ **Sculta** ได้ด้วย

![The same scooter without a skill, with this skill and with blender-skills](images/scooter_compare.jpg)

## Results / ผลทดลอง

Same request, Claude Opus 5.6, Blender 5.3.1. Looks and detail are 0 to 10, the middle score of three AI judges who did not see the names.

โจทย์เดียวกัน คะแนนความสวยและรายละเอียดเต็ม 10 เป็นค่ากลางจากกรรมการ AI สามคนที่ไม่เห็นชื่อวิธี

| | No skill / ไม่ใช้สกิล | This skill / สกิลนี้ | [blender-skills](https://github.com/arjun988/blender-skills) |
|---|---:|---:|---:|
| Scooter, looks / detail | 7 / 7 | 7.5 / 7.5 | 7.5 / 8 |
| Scooter, tokens | 931,100 | **495,021** (-47%) | 1,610,555 |
| Character *, looks / detail | 7.5 / 7 | **7.5 / 8.5** | 6.5 / 6.5 |
| Character *, tokens | 1,106,584 | **450,677** (-59%) | 2,212,603 |
| Valley, looks / detail | 7 / 8 | 6.5 / 7 | **8 / 8** |
| Valley, tokens | 2,262,773 | **594,766** (-74%) | 1,951,162 |

\* Made with the manual that later became this skill. / ทำด้วยคู่มือก่อนแปลงเป็นสกิล

![The same valley made three ways](images/valley_compare.jpg)

**Good for** single objects and characters. **Weaker for** wide scenery: there it is the cheapest, but the other two looked better. The rules for mountains and grass were changed after this test and are not tested yet.

**เหมาะกับ** สิ่งของและตัวละคร **ยังอ่อนกับ** ฉากวิวกว้าง ซึ่งประหยัดที่สุดแต่สวยน้อยกว่าอีกสองวิธี กฎเรื่องภูเขาและหญ้าแก้หลังการทดสอบนี้และยังไม่ได้ทดสอบซ้ำ

One try each, so small differences can be luck. [All numbers and limits](skills/one-shot-3d-room/references/results.md).

ทดลองงานละครั้งเดียว ส่วนต่างเล็ก ๆ จึงอาจเป็นเรื่องบังเอิญ

## Install / ติดตั้ง

Copy the folder `skills/one-shot-3d-room` into the skills folder of your agent. For Claude Code:

คัดลอกโฟลเดอร์ `skills/one-shot-3d-room` ไปไว้ในโฟลเดอร์สกิลของ AI ที่ใช้ เช่น Claude Code:

```bash
git clone https://github.com/Patriciadesu/one-shot-3d-room
mkdir -p ~/.claude/skills
cp -r one-shot-3d-room/skills/one-shot-3d-room ~/.claude/skills/
```

You also need Python 3 with `numpy`, and either [Blender](https://www.blender.org/download/) or Node.js with [`sculta-3d`](https://www.npmjs.com/package/sculta-3d).

ต้องมี Python 3 กับ `numpy` และเลือกอย่างใดอย่างหนึ่งระหว่าง Blender หรือ Node.js กับ `sculta-3d`

## Use / วิธีใช้

> Use one-shot-3d-room to build a cosy old country kitchen as a GLB for my web game.

> ใช้ one-shot-3d-room สร้างห้องครัวบ้านชนบทอบอุ่น ๆ เป็นไฟล์ GLB สำหรับเกมบนเว็บ

## What is inside / มีอะไรบ้าง

| File | Use / ใช้ทำอะไร |
|---|---|
| [`SKILL.md`](skills/one-shot-3d-room/SKILL.md) | The method / ขั้นตอนทั้งหมด |
| `scripts/make_blender.py`, `scripts/sheet.py` | Build, list every fault at once, draw the picture sheet / สร้าง แจ้งจุดผิดทั้งหมดในครั้งเดียว และทำแผ่นภาพ |
| `references/results.md` | Test results / ผลทดสอบ |
| `references/sculta.md`, `sculta-language.md`, `brief-template.md`, `example-kitchen.*`, `scripts/build_sculta.py` | Only for Sculta / ใช้เฉพาะกับ Sculta |
| `scripts/check_glb.py` | Check names and sizes / ตรวจชื่อและขนาด |
| `scripts/count_tokens.py` | Count tokens from Claude Code logs / นับ token |

Sculta and Blender are separate projects by their own authors and are not included here.
