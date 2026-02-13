#!/usr/bin/env bash
set -e

if [ -d ".venv" ]; then
    echo "Removing existing virtual environment"
    rm -rf .venv
fi

python -m venv .venv
. .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

echo "Environment setup complete. Activate with 'source .venv/bin/activate'"