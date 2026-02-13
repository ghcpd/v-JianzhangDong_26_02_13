#!/usr/bin/env bash
set -euo pipefail

# Create fresh virtualenv at .venv (Linux / macOS)
if [ -d ".venv" ]; then
  echo ".venv exists — deleting to start fresh"
  rm -rf .venv
fi
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Virtual environment created and dependencies installed in .venv/"