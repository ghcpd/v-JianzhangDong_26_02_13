#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$ROOT_DIR/.venv"
PY_BIN="${PYTHON_BIN:-python3}"
INSTALL_DATA_DEPS=${INSTALL_DATA_DEPS:-0}

python_version="$($PY_BIN -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')"

if [[ -d "$VENV_DIR" ]]; then
  echo "[setup] Removing existing virtual environment at $VENV_DIR"
  rm -rf "$VENV_DIR"
fi

echo "[setup] Creating virtual environment with $PY_BIN"
"$PY_BIN" -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip setuptools wheel

# Core deps
"$VENV_DIR/bin/python" -m pip install -r "$ROOT_DIR/requirements.txt"

# Optional heavy deps (pandas/numpy). They may not have wheels for bleeding-edge Python versions.
if [[ "$INSTALL_DATA_DEPS" == "1" ]]; then
  echo "[setup] Attempting to install optional data deps (pandas/numpy)."
  "$VENV_DIR/bin/python" -m pip install 'pandas==1.5.3' 'numpy==1.23.5' || \
    echo "[setup][warn] Optional data deps failed (likely due to Python $python_version). Continuing without them."
fi

echo "[setup] Done. Activate with: source $VENV_DIR/bin/activate"
