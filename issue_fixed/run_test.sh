#!/bin/bash
# Test runner script for Linux/macOS

set -e  # Exit on error

echo "================================================="
echo "Running tests on Unix/Linux/macOS"
echo "================================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment not found."
    echo "Run setup first with: ./setup.sh"
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Create logs directory if it doesn't exist
mkdir -p logs

# Run pytest
echo "Running pytest..."
pytest tests/ -v --tb=short | tee logs/test_run.log

# Check test result
if [ $? -eq 0 ]; then
    echo ""
    echo "✓ All tests passed!"
    echo "Results saved to logs/test_run.log"
else
    echo ""
    echo "❌ Tests failed! Check logs/test_run.log for details"
    exit 1
fi
