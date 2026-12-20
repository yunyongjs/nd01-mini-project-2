#!/usr/bin/env bash
# Create .venv (Python 3.11) and install the recording tools.
set -euo pipefail
cd "$(dirname "$0")"
WHEEL_DIR="${WHEEL_DIR:-$HOME/ND69/kmutt-nd69/nd1/docs/week09/labs/dist}"
PY="${PY:-/opt/homebrew/bin/python3.11}"

[ -d .venv ] || "$PY" -m venv .venv
source .venv/bin/activate
python -m pip install -q --upgrade pip
pip install -q -r requirements.txt
pip install -q -U --no-deps --no-index -f "$WHEEL_DIR" robotos_edge
python -c "import robotos_edge, sys; print('OK', sys.version.split()[0], robotos_edge.__name__)"
robotos-kws version
