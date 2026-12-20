"""Record the 5 voice commands with the computer (or board) microphone.

Wraps the course tool `robotos-kws collect-pc` / `collect-board` and only swaps
its fixed vocabulary (red/green/blue/off) for the 5 assignment words, so the
quality checks (too quiet / clipped -> retake), 1.0 s trimming and file naming
stay exactly the same as in the Week 08 lab.

Examples
    python scripts/record_voice.py --list-devices
    python scripts/record_voice.py --speaker me --session s01                 # all 5 words x 30
    python scripts/record_voice.py --speaker me --session s01 --labels stop --takes 5
    python scripts/record_voice.py --speaker me --session s01 --labels _silence_ --no-prompt
    python scripts/record_voice.py --board --speaker me --session s02 --gain 80   # ES3C28P mic
"""
import argparse
import sys

from labels import TAKES_PER_LABEL, VOICE_DIR, VOICE_EXTRA, VOICE_LABELS

import robotos_edge.audio.features as af


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--board", action="store_true", help="use the ES3C28P board mic (collect-board)")
    ap.add_argument("--labels", nargs="+", default=list(VOICE_LABELS),
                    help=f"default: {' '.join(VOICE_LABELS)}; extra: {' '.join(VOICE_EXTRA)}")
    ap.add_argument("--takes", type=int, default=TAKES_PER_LABEL)
    args, rest = ap.parse_known_args()

    # Swap the vocabulary in place (the collectors validate against these lists).
    af.KEYWORDS[:] = list(VOICE_LABELS)
    af.LABELS[:] = list(VOICE_LABELS) + VOICE_EXTRA

    for lab in args.labels:
        if lab in VOICE_LABELS:
            print(f"  {lab:9s} -> พูดว่า \"{VOICE_LABELS[lab]}\"")

    if args.board:
        import robotos_edge.audio.collect_board as col
    else:
        import robotos_edge.audio.collect_pc as col

    argv = ["--out", str(VOICE_DIR), "--labels", *args.labels, "--takes", str(args.takes), *rest]
    return col.main(argv) or 0


if __name__ == "__main__":
    sys.exit(main())
