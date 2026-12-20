"""Record the 5 IMU motion patterns from the WS28P board.

Wraps the course tool `robotos-kws collect-imu` and only swaps its fixed
gesture list (idle/shake/circle/lift) for the 5 assignment patterns, so lost-
sample checks, 50 Hz resampling and file naming stay the same as in the lab.

Each take = 2.0 s window -> CSV with 100 rows: t_s, ax, ay, az (m/s^2), gx, gy, gz (rad/s)

Examples
    python scripts/record_imu.py --check                                   # 3 s live values
    python scripts/record_imu.py --person me --session s01                # all 5 patterns x 30
    python scripts/record_imu.py --person me --session s01 --labels walk run --takes 10

Tips: start moving right after GO and keep moving for the full 2 s.
For walk/run hold the board the same way every time (e.g. in hand, screen up).
"""
import argparse
import sys

from labels import IMU_DIR, IMU_LABELS, TAKES_PER_LABEL

import robotos_edge.imu.features as f


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--labels", nargs="+", default=list(IMU_LABELS), choices=list(IMU_LABELS))
    ap.add_argument("--takes", type=int, default=TAKES_PER_LABEL)
    args, rest = ap.parse_known_args()

    f.GESTURES[:] = list(IMU_LABELS)

    import robotos_edge.imu.collect as col

    if "--check" in rest:
        return col.main(rest) or 0

    for lab in args.labels:
        print(f"  {lab:6s} -> ท่า \"{IMU_LABELS[lab]}\"")
    argv = ["--out", str(IMU_DIR), "--labels", *args.labels, "--takes", str(args.takes), *rest]
    return col.main(argv) or 0


if __name__ == "__main__":
    sys.exit(main())
