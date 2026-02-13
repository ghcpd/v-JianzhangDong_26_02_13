#!/usr/bin/env python3
"""
Automatic test runner script

This script automatically discovers and runs all tests in the tests/ folder
using the .venv environment and saves detailed results to logs/test_run.log
"""

import subprocess
import sys
import os
from pathlib import Path
from datetime import datetime
import json

def get_venv_python():
    """Get the Python executable from .venv"""
    if sys.platform == "win32":
        venv_python = Path(".venv\\Scripts\\python.exe")
    else:
        venv_python = Path(".venv/bin/python")
    
    if not venv_python.exists():
        print(f"Error: Virtual environment not found at {venv_python}")
        print("Please run setup.sh (Unix/Mac) or create .venv manually")
        return None
    
    return str(venv_python)

def create_logs_directory():
    """Create logs directory if it doesn't exist"""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir

def run_tests(venv_python):
    """Run all tests using pytest"""
    print("=" * 60)
    print("Running all tests from tests/ folder")
    print("=" * 60)
    print()
    
    # Build pytest command
    cmd = [
        venv_python,
        "-m",
        "pytest",
        "tests/",
        "-v",
        "--tb=short",
        "--junit-xml=logs/test_results.xml"
    ]
    
    # Run tests
    try:
        result = subprocess.run(cmd, capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running tests: {e}")
        return False

def save_test_log(venv_python):
    """Run tests and save output to log file"""
    logs_dir = create_logs_directory()
    log_file = logs_dir / "test_run.log"
    
    # Run tests and capture output
    cmd = [
        venv_python,
        "-m",
        "pytest",
        "tests/",
        "-v",
        "--tb=short"
    ]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=Path.cwd()
        )
        
        # Write to log file
        with open(log_file, "w") as f:
            f.write(f"Test Run: {datetime.now().isoformat()}\n")
            f.write("=" * 60 + "\n\n")
            f.write("STDOUT:\n")
            f.write(result.stdout)
            f.write("\nSTDERR:\n")
            f.write(result.stderr)
            f.write(f"\n\nReturn Code: {result.returncode}\n")
            f.write("=" * 60 + "\n")
        
        return result.returncode == 0, log_file
    except Exception as e:
        print(f"Error saving test log: {e}")
        return False, log_file

def main():
    """Main function"""
    print()
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     Automatic Test Runner - FastData Processor             ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print()
    
    # Get virtual environment Python
    venv_python = get_venv_python()
    if not venv_python:
        sys.exit(1)
    
    # Create logs directory
    logs_dir = create_logs_directory()
    print(f"✓ Logs directory: {logs_dir.absolute()}")
    print()
    
    # Run tests and save logs
    print("Running tests...")
    success, log_file = save_test_log(venv_python)
    
    print()
    print("=" * 60)
    print(f"Test log saved to: {log_file.absolute()}")
    print("=" * 60)
    print()
    
    if success:
        print("✓ All tests passed!")
        return 0
    else:
        print("❌ Some tests failed. Check logs/test_run.log for details")
        return 1

if __name__ == "__main__":
    sys.exit(main())
