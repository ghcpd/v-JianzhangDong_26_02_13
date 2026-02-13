#!/usr/bin/env python3
"""
Auto Test Runner

This script automatically discovers and runs all tests in the tests/ folder
using the virtual environment, and saves the results to logs/test_run.log.
"""

import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path


def main():
    # Ensure we're in the correct directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Create logs directory if it doesn't exist
    logs_dir = script_dir / "logs"
    logs_dir.mkdir(exist_ok=True)
    
    # Path to virtual environment python
    if sys.platform == "win32":
        python_exe = script_dir / ".venv" / "Scripts" / "python.exe"
    else:
        python_exe = script_dir / ".venv" / "bin" / "python"
    
    # Check if virtual environment exists
    if not python_exe.exists():
        print("Error: Virtual environment not found!")
        print("Please run setup first:")
        if sys.platform == "win32":
            print("  python -m venv .venv")
            print("  .venv\\Scripts\\activate")
        else:
            print("  python3 -m venv .venv")
            print("  source .venv/bin/activate")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    
    # Prepare log file
    log_file = logs_dir / "test_run.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"=== Auto Test Runner ===")
    print(f"Timestamp: {timestamp}")
    print(f"Python: {python_exe}")
    print(f"Log file: {log_file}")
    print()
    
    # Run tests and capture output
    try:
        result = subprocess.run(
            [str(python_exe), "-m", "pytest", "tests/", "-v", "--tb=short"],
            capture_output=True,
            text=True,
            check=False
        )
        
        # Prepare log content
        log_content = f"""
{'=' * 70}
Test Run Report
{'=' * 70}
Timestamp: {timestamp}
Python Executable: {python_exe}
Exit Code: {result.returncode}
{'=' * 70}

STDOUT:
{result.stdout}

STDERR:
{result.stderr}

{'=' * 70}
Summary: {'PASSED' if result.returncode == 0 else 'FAILED'}
{'=' * 70}
"""
        
        # Write to log file
        with open(log_file, "w", encoding="utf-8") as f:
            f.write(log_content)
        
        # Print to console
        print(result.stdout)
        if result.stderr:
            print("STDERR:", file=sys.stderr)
            print(result.stderr, file=sys.stderr)
        
        print()
        print(f"Test results saved to: {log_file}")
        
        if result.returncode == 0:
            print("✓ All tests passed!")
        else:
            print("✗ Some tests failed!")
            sys.exit(1)
            
    except Exception as e:
        error_msg = f"Error running tests: {e}"
        print(error_msg, file=sys.stderr)
        
        # Log the error
        with open(log_file, "w", encoding="utf-8") as f:
            f.write(f"{'=' * 70}\n")
            f.write(f"Test Run Error\n")
            f.write(f"{'=' * 70}\n")
            f.write(f"Timestamp: {timestamp}\n")
            f.write(f"Error: {error_msg}\n")
            f.write(f"{'=' * 70}\n")
        
        sys.exit(1)


if __name__ == "__main__":
    main()
