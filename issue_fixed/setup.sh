#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [[ -d .venv ]]; then
  echo "[setup.sh] Removing existing .venv"
  rm -rf .venv
fi

PYTHON_BIN=${PYTHON_BIN:-python3}
$PYTHON_BIN -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "[setup.sh] Done. Activate with: source .venv/bin/activate"
