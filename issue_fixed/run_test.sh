#!/usr/bin/env bash
set -e

if [ ! -f ".venv/bin/activate" ]; then
    echo "Virtual environment not found. Run setup.sh first."
    exit 1
fi

. .venv/bin/activate
mkdir -p logs
pytest -q | tee logs/test_run.log
