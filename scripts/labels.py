"""Class labels for Assignment #2 (Week 09) — one place to change them.

Folder names are ASCII (the robotos_edge file-name rules and most ML tools
expect that); the Thai word is what you actually say / do.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE_DIR = ROOT / "data" / "voice_dataset"
IMU_DIR = ROOT / "data" / "imu_dataset"

TAKES_PER_LABEL = 30

# 1) Voice commands (KWS) — 5 words x 30 takes, 16 kHz mono 16-bit, 1.0 s WAV
VOICE_LABELS = {
    "forward": "เดินหน้า",
    "backward": "ถอยหลัง",
    "left": "เลี้ยวซ้าย",
    "right": "เลี้ยวขวา",
    "stop": "หยุด",
}
# Optional extra classes (not required by the assignment, useful for training)
VOICE_EXTRA = ["_silence_", "_unknown_"]

# 2) IMU motion patterns — 5 patterns x 30 takes, 2.0 s @ 50 Hz = 100 rows x 6 cols CSV
IMU_LABELS = {
    "idle": "ไม่ขยับ",
    "shake": "สั่น",
    "lift": "ยกขึ้นลง",
    "walk": "เดิน",
    "run": "วิ่ง",
}
