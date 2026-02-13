#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="$ROOT/.venv/bin/python"
if [[ ! -x "$PY" ]]; then
  echo "[run_test.sh] .venv python not found. Run setup.sh first." >&2
  exit 1
fi
exec "$PY" "$ROOT/auto_test.py" "$@"
