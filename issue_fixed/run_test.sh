#!/bin/bash
set -e

echo "=== FastData Processor Test Runner ==="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment not found!"
    echo "Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Run tests
echo "Running tests..."
python -m pytest tests/ -v

echo ""
echo "=== All Tests Passed! ==="
