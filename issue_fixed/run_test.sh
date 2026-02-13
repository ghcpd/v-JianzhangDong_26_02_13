#!/usr/bin/env bash
set -euo pipefail

if [ ! -d ".venv" ]; then
  echo ".venv not found — run setup.sh first"
  exit 1
fi
. .venv/bin/activate
mkdir -p logs
python -m pytest -q 2>&1 | tee logs/test_run.log
exit ${PIPESTATUS[0]}