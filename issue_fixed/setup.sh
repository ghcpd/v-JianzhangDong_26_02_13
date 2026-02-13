#!/bin/bash

# Setup script for Linux/macOS

echo "Setting up the project..."

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Setup complete. Activate the environment with: source .venv/bin/activate"