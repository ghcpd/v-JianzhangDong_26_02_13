#!/usr/bin/env python3

import subprocess
import sys
import os
from datetime import datetime

def run_tests():
    # Ensure we're in the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    # Log file
    log_file = os.path.join('logs', 'test_run.log')

    # Get current timestamp
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    with open(log_file, 'a') as log:
        log.write(f"\n{'='*50}\n")
        log.write(f"Test Run: {timestamp}\n")
        log.write(f"{'='*50}\n")

        try:
            # Determine python executable (use venv if available)
            python_exe = sys.executable
            if os.name == 'nt':  # Windows
                venv_python = os.path.join(script_dir, '.venv', 'Scripts', 'python.exe')
                if os.path.exists(venv_python):
                    python_exe = venv_python
            else:  # Unix-like
                venv_python = os.path.join(script_dir, '.venv', 'bin', 'python')
                if os.path.exists(venv_python):
                    python_exe = venv_python

            # Run pytest
            env = os.environ.copy()
            if os.name == 'nt':
                env['PATH'] = os.path.join(script_dir, '.venv', 'Scripts') + ';' + env.get('PATH', '')
            else:
                env['PATH'] = os.path.join(script_dir, '.venv', 'bin') + ':' + env.get('PATH', '')
            
            result = subprocess.run([
                python_exe, '-m', 'pytest', 'tests/', '-v', '--tb=short'
            ], capture_output=True, text=True, cwd=script_dir, env=env)

            # Write output to log
            log.write("STDOUT:\n")
            log.write(result.stdout)
            log.write("\nSTDERR:\n")
            log.write(result.stderr)
            log.write(f"\nReturn Code: {result.returncode}\n")

            if result.returncode == 0:
                log.write("TESTS PASSED\n")
                print("All tests passed!")
            else:
                log.write("TESTS FAILED\n")
                print("Some tests failed. Check logs/test_run.log for details.")

        except Exception as e:
            log.write(f"Error running tests: {str(e)}\n")
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    run_tests()