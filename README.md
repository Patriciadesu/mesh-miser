# one-shot-3d-room

An agent skill that makes a detailed 3D room, outdoor scene, asset or simple character as a GLB file from one brief, in **Sculta** or **Blender**, with very few AI turns.

สกิลสำหรับให้ AI สร้างห้อง ฉากวิว สิ่งของ หรือตัวละครอย่างง่ายแบบ 3D เป็นไฟล์ GLB จากโจทย์ครั้งเดียว ใช้ได้ทั้ง **Sculta** และ **Blender** และใช้ token น้อยลงมาก

![The same kitchen made with Blender and with Sculta, seen from eye level](images/kitchen_eye.jpg)
![The same two kitchens, close to the island](images/kitchen_island.jpg)

## Results / ผลทดลอง

Tokens for the same study room, made by Claude Opus 5.6:

| | Normal way / แบบปกติ | This skill / แบบสกิลนี้ | Saved / ลดลง |
|---|---:|---:|---:|
| Sculta 0.5.0 | 1,928,366 | 194,687 | 90% |
| Blender (5.2.2, then 5.3.1) | 1,665,205 | 223,859 | 87% |

The kitchen in the pictures, both made with this method:

| | Blender 5.3.1 | Sculta 0.5.0 |
|---|---:|---:|
| Looks / ความสวย (0-10) | **8.0** | 7.3 |
| Detail / รายละเอียด (0-10) | **8.0** | 7.6 |
| Tokens | 320,721 | **189,482** |
| Making time / เวลาสร้าง | 10:19 | **8:43** |
| GLB size / ขนาดไฟล์ | **12.4 MB** | 18.8 MB |

Outside rooms / นอกจากห้อง (looks 0-10, tokens):

| | Blender 5.3.1 | Sculta 0.5.0 |
|---|---:|---:|
| Valley scene / ฉากหุบเขา | **8**, 219,254 | 6, 517,652 |
| Scooter / สกูตเตอร์ | **8**, 303,201 | 6, 232,851 |
| Character, still model / ตัวละคร (โมเดลนิ่ง) | **6**, 266,068 | 5, 486,027 |

![Valley, scooter and character made with Blender (left) and Sculta (right)](images/beyond_rooms.jpg)

One try per model, scored by AI judges who did not see the tool names. In the normal way the maker could also look at pictures while working. [All numbers and limits](skills/one-shot-3d-room/references/results.md).

ทดลองงานละครั้งเดียว และให้ AI เป็นกรรมการโดยปิดชื่อเครื่องมือ แบบปกติผู้สร้างได้ดูรูประหว่างทำด้วย ตัวเลขจึงเป็นแนวทาง ไม่ใช่ข้อสรุปตายตัว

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
| `references/brief-template.md` | Brief to fill in / โจทย์แบบเติมช่องว่าง |
| `references/sculta-language.md` | Sculta on one page / ภาษา Sculta ในหน้าเดียว |
| `references/example-kitchen.*` | Kitchen brief and sizes / ตัวอย่างโจทย์ห้องครัวและขนาด |
| `scripts/build_*.py` | Build, and list every fault at once / สร้างและแจ้งจุดผิดทั้งหมดในครั้งเดียว |
| `scripts/check_glb.py` | Check names and sizes / ตรวจชื่อและขนาด |
| `scripts/count_tokens.py` | Count tokens from Claude Code logs / นับ token |

Sculta and Blender are separate projects by their own authors and are not included here.
