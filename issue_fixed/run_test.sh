#!/bin/bash

# Run tests script for Linux/macOS

# Activate virtual environment
source .venv/bin/activate

# Run tests
python -m pytest tests/ -v