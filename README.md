# ND01 Mini-Project / Assignment #2 (Week 09) — การเก็บรวบรวมชุดข้อมูล (Data Collection)

| | |
|---|---|
| **ชื่อ** | ยรรยง จันทร์สวย |
| **รหัส / Module** | ND69-1 (ND01 — Embedded & Hardware) |
| **โจทย์** | [kmutt-nd69 › Mini-Project / Assignment #2](https://github.com/drsanti/kmutt-nd69#readme) |
| **อุปกรณ์** | MacBook Air Microphone · บอร์ด WS28P (IMU QMI8658) · ES3C28P (ไมค์บอร์ด, ถ้าใช้) |

ชุดข้อมูลสำหรับ Train / Test โมเดล Edge AI เพื่อใช้ใน On-site Workshop

1. **Voice Commands (KWS)** — 5 คำ × 30 ครั้ง = 150 ไฟล์ WAV
2. **IMU Motion Patterns** — 5 ท่า × 30 ครั้ง = 150 ไฟล์ CSV

สถานะล่าสุด: ดู [DATASET_SUMMARY.md](DATASET_SUMMARY.md) (สร้างอัตโนมัติจาก `scripts/check_dataset.py`)

---

## 1. Voice Commands

| Label (โฟลเดอร์) | คำที่พูด |
|---|---|
| `forward` | เดินหน้า |
| `backward` | ถอยหลัง |
| `left` | เลี้ยวซ้าย |
| `right` | เลี้ยวขวา |
| `stop` | หยุด |

- รูปแบบไฟล์: WAV 16 kHz, mono, 16-bit, ยาว 1.0 s (อัด 1.5 s แล้วตัดช่วงที่มีเสียงพูดดังที่สุด 1.0 s)
- ไฟล์ที่เบาเกินไป (< −40 dBFS) หรือ clip (peak ≥ 32,000) ถูกทิ้งและอัดใหม่อัตโนมัติ
- (เสริม) `_silence_` = เสียงห้องเงียบ, `_unknown_` = คำอื่นที่ไม่ใช่คำสั่ง

## 2. IMU Motion Patterns

| Label (โฟลเดอร์) | ท่าทาง | วิธีทำ |
|---|---|---|
| `idle` | ไม่ขยับ | ถือนิ่ง / วางบนโต๊ะ / หยิบช้าๆ (ให้หลากหลาย) |
| `shake` | สั่น | เขย่าซ้าย–ขวาเร็วๆ |
| `lift` | ยกขึ้นลง | ยกขึ้นแล้ววางลง ตามแนวแรงโน้มถ่วง |
| `walk` | เดิน | ถือบอร์ดแล้วเดินปกติ |
| `run` | วิ่ง | ถือบอร์ดแล้ววิ่งเหยาะ / วิ่งอยู่กับที่ |

- รูปแบบไฟล์: CSV 100 แถว (2.0 s @ 50 Hz) คอลัมน์ `t_s, ax, ay, az` (m/s²), `gx, gy, gz` (rad/s)
- การถือบอร์ด: จอหงายขึ้น สาย USB อยู่ทางขวา (ถือแบบเดียวกันทุกครั้ง)
- take ที่ข้อมูลหาย (lost samples) เกิน 3 จุดจะถูกอัดใหม่อัตโนมัติ

## โครงสร้างไฟล์

```text
data/
├── voice_dataset/<label>/<session>_<speaker>_<pc|board>_<index>.wav
└── imu_dataset/<label>/<session>_<person>_ws28p_<index>.csv
scripts/
├── labels.py          # รายชื่อ label และจำนวนครั้ง (แก้ที่เดียว)
├── record_voice.py    # อัดเสียง (ครอบ robotos-kws collect-pc / collect-board)
├── record_imu.py      # อัด IMU (ครอบ robotos-kws collect-imu)
└── check_dataset.py   # ตรวจรูปแบบ/จำนวน และสร้าง DATASET_SUMMARY.md
```

ชื่อไฟล์บอก session (`s01`, `s02` … = ต่างวัน/ต่างห้อง), ผู้บันทึก และอุปกรณ์ เพื่อแบ่ง train/test ตาม session ได้โดยไม่รั่ว

## วิธีทำซ้ำ (Reproduce)

```bash
./setup.sh                          # สร้าง .venv (Python 3.11) + ติดตั้ง robotos_edge
source .venv/bin/activate

# Voice (MacBook mic)
python scripts/record_voice.py --list-devices
python scripts/record_voice.py --speaker me --session s01 --takes 15
python scripts/record_voice.py --speaker me --session s02 --takes 15     # อีกวัน/อีกห้อง

# IMU (WS28P — ปิดแท็บ browser ของ workshop ก่อน)
python scripts/record_imu.py --check
python scripts/record_imu.py --person me --session s01 --takes 15
python scripts/record_imu.py --person me --session s02 --takes 15

python scripts/check_dataset.py
```

## อ้างอิง

- [Week 08 Lesson 02 — Data Collection & Dataset Hygiene](https://github.com/drsanti/kmutt-nd69/blob/main/nd1/docs/week08/lessons/02-data-collection.md)
- [Week 08 Lesson 07 — IMU Gesture Classifier (ws28p)](https://github.com/drsanti/kmutt-nd69/blob/main/nd1/docs/week08/lessons/07-imu-gesture-alternative.md)
